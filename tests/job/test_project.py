"""Try the extracted kit from outside the software checkout."""

from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import pack_project


SITE = "execution/PKG-01/DEL-01-01"
PLAN = "execution/PKG-02/DEL-02-01"
REGISTER = "execution/_Decomposition/Deliverables.csv"
BASIS = "execution/_Decomposition/DECOMPOSITION.md"
RECIPIENT = ["--recipient", "Bid team"]


def files(folder):
    return {path.relative_to(folder): path.read_bytes() for path in folder.rglob("*") if path.is_file()}


def apply(preview):
    return ["--apply", preview["confirmation"], "--authorised", "--unwatched"]


class StartProject(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        work = TemporaryDirectory()
        cls.addClassCleanup(work.cleanup)
        cls.base = Path(work.name).resolve()
        cls.kit = cls.base / "Kit"
        archive = cls.base / "Test kit.zip"
        subprocess.run([sys.executable, "-B", "tools/pack_project.py", archive],
                       cwd=ROOT, check=True, timeout=120)
        with ZipFile(archive) as bundle:
            bundle.extractall(cls.kit)

    def setUp(self):
        folder = TemporaryDirectory(dir=self.base)
        self.addCleanup(folder.cleanup)
        self.job = Path(folder.name) / "Working copy"
        shutil.copytree(self.kit / "Two gauges", self.job)

    def command(self, *args, data=b"", refuse=False):
        cmd = [sys.executable, "-IB", self.kit / "Project.pyz", *args]
        result = subprocess.run(cmd, cwd=self.job, input=data, capture_output=True, timeout=15)
        if refuse:
            self.assertNotEqual(result.returncode, 0, args)
            self.assertFalse(result.stdout)
            report = json.loads(result.stderr)
            self.assertEqual(report["created_before_error"], [])
            self.assertEqual(report["edited_before_error"], [])
            return report["error"]
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def requested(self, *args, data=b""):
        preview = self.command(*args, data=data)
        self.assertEqual(preview["created"], [])
        return self.command(*args, *apply(preview), data=data)

    def test_open_without_setup_and_recover_methods(self):
        new = self.kit / "New project"
        self.assertEqual(set(files(new)), {Path("AGENTS.md")})
        self.assertIn("No current register", self.command("status", new)["coverage"])
        for doc in ("Start.md", "Organisation.md", "Initiation.md", "Workflows.md", "README.md"):
            self.assertTrue((self.kit / doc).read_text(encoding="utf8").strip())
        methods = self.command("methods")
        self.assertEqual(methods["edition"]["tag"], "library-v5.4.0")
        self.assertEqual([m["method"].split("/")[1] for m in methods["methods"]],
                         ["prepare-sources-and-dbm", "project-decomp", "project-setup",
                          "scope-of-work", "dependency-extract"])
        self.assertEqual(methods["methods"][1]["roles"], ["WORKING_ITEMS"])
        companion = self.kit / "Library/skills/project-decomp/resources/contract.md"
        original = companion.read_bytes()
        self.addCleanup(companion.write_bytes, original)
        companion.write_text("Changed copy")
        self.assertIn("contract.md", self.command("methods", refuse=True))
        companion.unlink()
        self.assertIn("contract.md", self.command("methods", refuse=True))
        self.assertIn("contract.md", self.command("guide", new, refuse=True))

    def test_first_conversation_profile_reuse_and_selective_copy(self):
        job = self.job.parent / "Depot"
        shutil.copytree(self.kit / "New project", job)
        brief = job / "Enquiry E1.md"
        brief.write_text("Quote the lighting layouts in bays A and B by Friday.")
        before = files(job)
        initial = self.command("guide", job, "--using", brief.name, "--using", "Bay B.md")
        self.assertEqual(initial["missing_inputs"], ["Bay B.md"])
        self.assertNotIn("missing_records", initial)
        self.assertEqual(initial["inputs"], {brief.name: sha256(brief.read_bytes()).hexdigest()})
        self.assertIn("Organisation.md", " ".join(initial["choices"]))
        self.assertEqual([m["method"].split("/")[1] for m in initial["methods"]],
                         ["prepare-sources-and-dbm", "project-decomp"])
        self.assertEqual(files(job), before)
        self.assertFalse((job / "execution").exists())

        office = job.parent / "Practice"
        office.mkdir()
        profile = office / "A1.md"
        practice = b"A1. Check both calendars. QA guide Q4. Internal cost manual E2."
        self.requested("save", office, profile.name, *RECIPIENT, data=practice)
        source = ["--profile", profile]
        with_profile = self.command("guide", job, *source)
        self.assertEqual(with_profile["profile"]["sha256"], sha256(practice).hexdigest())
        self.assertNotIn("Internal cost manual", json.dumps(with_profile))
        copy = ["save", office, "B1.md", *source, "--recipient", "Team B"]
        permitted = b"B1. Check both calendars. Confirm permission to use QA guide Q4."
        plan = apply(self.command(*copy, data=permitted))
        self.command(*copy, *plan, data=practice, refuse=True)
        self.command(*copy, *plan, data=permitted + b" E2.", refuse=True)
        self.assertEqual(files(office), {Path("A1.md"): practice})
        self.command(*copy, *plan, data=permitted)
        self.assertEqual(files(office), {Path("A1.md"): practice, Path("B1.md"): permitted})

        working = b"D1, E1, A1. Check both calendars. Bay A layout only. Bay B plan outstanding."
        draft = ["save", job, "DBM.md", "--using", brief.name, *source, *RECIPIENT]
        plan = apply(self.command(*draft, data=working))
        profile.write_bytes(practice + b" Procedure replaced.")
        self.assertIn("changed", self.command(*draft, *plan, data=working, refuse=True))
        self.assertEqual(files(job), before)
        profile.write_bytes(practice)
        self.command(*draft, *plan, data=working)
        profile.write_bytes(b"A2. Check one calendar.")
        resumed = self.command("guide", job, "--using", "DBM.md", *source)
        self.assertNotEqual(resumed["profile"], with_profile["profile"])
        self.assertEqual((job / "DBM.md").read_bytes(), working)
        link = office / "Other.md"
        link.symlink_to(profile)
        self.command("guide", job, "--profile", link, refuse=True)
        (job / REGISTER).mkdir(parents=True)
        self.assertIn("Expected a file", self.command("guide", job, refuse=True))

    def test_selected_setup_matches_the_published_tools_and_recovers(self):
        job = self.job.parent / "Start"
        shutil.copytree(self.kit / "New project", job)
        for name in ("Brief.md", "DBM.md", BASIS, REGISTER):
            self.requested("save", job, name, *RECIPIENT, data=(self.job / name).read_bytes())
        before = files(job)
        choose = ["guide", job, "--select", "DEL-02-01"]
        guide = self.command(*choose)
        self.assertEqual(files(job), before)
        self.assertEqual(guide["contributions"][0]["missing"],
                         [PLAN + "/ScopeOfWork.md", PLAN + "/deliverable.yaml"])
        self.assertEqual(self.command("guide", job)["registered"], 2)
        self.assertEqual(guide["methods"][1]["roles"], ["WORKING_ITEMS"])
        self.command("scaffold", job, "DEL-02-03", *RECIPIENT, refuse=True)
        scaffold = ["scaffold", job, "DEL-02-01", "--using", "DBM.md", *RECIPIENT]
        proposal = self.command(*scaffold)
        self.assertEqual(files(job), before)
        source = PLAN + "/deliverable.yaml"
        self.assertIn("ScopeOfWork.md", self.command("save", job, source, *RECIPIENT,
                      data=(self.job / source).read_bytes(), refuse=True))
        self.assertEqual(files(job), before)
        self.assertEqual(self.command(*scaffold, *apply(proposal))["created"],
                         ["execution/PKG-02/", PLAN + "/", source])
        self.command(*scaffold, refuse=True)
        self.assertFalse((job / SITE).exists())
        self.assertIn("--select", self.command("status", job, refuse=True))

        library = self.kit / "Library/tools"
        reference = self.job.parent / "Reference"
        reference.mkdir()
        def current(name, *args):
            subprocess.run(["zsh", library / name, "--current", *args], check=True,
                           cwd=reference, env=dict(os.environ, PYTHON=sys.executable), timeout=15)
        current("scaffolding/scaffold_package.sh", reference, "PKG-02", "Bid planning")
        current("scaffolding/scaffold_deliverable.sh", reference / "PKG-02", "DEL-02-01", "Design bid plan")
        blank = (reference / "PKG-02/DEL-02-01/deliverable.yaml").read_bytes()
        self.assertEqual((job / source).read_bytes(), blank)
        current("validation/check_min_viable_fileset.sh", "--prepared", job / PLAN, "DEL-02-01")
        self.assertEqual(self.command(*choose)["contributions"][0]["missing"], [PLAN + "/ScopeOfWork.md"])
        recovery = "Before needs.txt"
        self.requested("save", job, recovery, "--using", source, *RECIPIENT, data=blank)
        edit = ["initial-needs", job, "DEL-02-01", "--recovery", recovery, "--using", "DBM.md", *RECIPIENT]
        needs = (self.job / source).read_bytes().split(b"needs:", 1)[1]
        self.assertIn("ScopeOfWork.md", self.command(*edit, data=b"needs:" + needs, refuse=True))
        scope = PLAN + "/ScopeOfWork.md"
        for old, replacement in [(b"DEL-02-01", b"DEL-01-01"), (b"PKG-02", b"PKG-01")]:
            changed = (self.job / scope).read_bytes().replace(old, replacement)
            self.assertIn("identity", self.command("save", job, scope, *RECIPIENT, data=changed, refuse=True))
        self.requested("save", job, scope, *RECIPIENT, data=(self.job / scope).read_bytes())
        current("validation/check_min_viable_fileset.sh", job / PLAN, "DEL-02-01")
        subprocess.run([sys.executable, "-B", library / "scope_of_work/validate_scope_of_work.py",
                        job / scope, "--require-verification-kind"], cwd=job, check=True, timeout=15)
        self.assertIn("No needs declared", self.command(*choose)["contributions"][0]["next"])
        original = files(job)
        result = self.requested(*edit, data=b"needs:" + needs)
        self.assertEqual(result["edited"], [source])
        self.assertEqual(files(job), {**original, Path(source): (self.job / source).read_bytes()})
        self.command(*edit, data=b"needs:" + needs, refuse=True)
        self.assertEqual((job / recovery).read_bytes(), blank)
        made = self.requested("prepare", job, "--select", "DEL-02-01", *RECIPIENT)
        self.assertEqual(made["created"], ["skills/", "tools/", "workflows/", PLAN + "/Work/"])
        result = self.command(*choose)["contributions"][0]
        self.assertEqual(result["missing_folders"], [])
        status = self.command("status", job, "--select", "DEL-02-01")
        self.assertEqual(result["needs"], status["selection"]["records"][0]["needs"])
        self.assertEqual(sum(n["from"] == "DEL-01-01" for n in result["needs"]), 2)

    def test_new_scope_must_start_with_library_frontmatter_even_with_a_bom_in_the_register(self):
        doc = self.job / PLAN / "ScopeOfWork.md"
        good = doc.read_bytes()
        doc.unlink()
        register = self.job / REGISTER
        marker = b"\xef\xbb\xbf"
        register.write_bytes(marker + register.read_bytes())
        save = ["save", self.job, PLAN + "/ScopeOfWork.md", *RECIPIENT]
        original = files(self.job)
        self.assertIn("byte order mark", self.command(*save, data=marker + good, refuse=True))
        self.assertEqual(files(self.job), original)
        self.requested(*save, data=good)
        self.assertEqual(doc.read_bytes(), good)
        subprocess.run([sys.executable, "-B", self.kit / "Library/tools/scope_of_work/validate_scope_of_work.py",
                        doc, "--require-verification-kind"], cwd=self.job, check=True, timeout=15)

    def test_recovery_save_can_create_work_before_prepare(self):
        # Follow the kit example with a checked scope and a pristine declaration.
        source = PLAN + "/deliverable.yaml"
        recovery = PLAN + "/Work/Initial.txt"
        job = self.job.parent / "Initial setup"
        shutil.copytree(self.kit / "New project", job)
        for name in ("Brief.md", "DBM.md", BASIS, REGISTER):
            self.requested("save", job, name, *RECIPIENT, data=(self.job / name).read_bytes())
        self.requested("scaffold", job, "DEL-02-01", *RECIPIENT)
        scope = PLAN + "/ScopeOfWork.md"
        self.requested("save", job, scope, *RECIPIENT, data=(self.job / scope).read_bytes())
        blank = (job / source).read_bytes()
        save = ["save", job, recovery, "--using", source, *RECIPIENT]
        preview = self.command(*save, data=blank)
        self.assertEqual(preview["preview"]["new_folders"], [PLAN + "/Work"])
        self.assertFalse((job / PLAN / "Work").exists())
        saved = self.command(*save, *apply(preview), data=blank)
        self.assertEqual(saved["created"], [PLAN + "/Work/", recovery])
        self.assertEqual((job / recovery).read_bytes(), blank)
        needs = b"needs:" + (self.job / source).read_bytes().split(b"needs:", 1)[1]
        self.requested("initial-needs", job, "DEL-02-01", "--recovery", recovery, *RECIPIENT, data=needs)
        selected = ["--select", "DEL-02-01"]
        status = self.command("status", job, *selected)
        self.assertEqual(len(status["selection"]["records"][0]["needs"]), 4)
        before = files(job)
        made = self.requested("prepare", job, *selected, *RECIPIENT)
        self.assertEqual(made["created"], ["skills/", "tools/", "workflows/"])
        self.assertEqual(self.requested("prepare", job, *selected, *RECIPIENT)["created"], [])
        self.assertEqual(files(job), before)
        self.assertEqual((job / recovery).read_bytes(), blank)
        self.assertFalse((job / SITE).exists())

    def test_register_coverage_is_advisory_when_reopening_a_scope(self):
        register = self.job / REGISTER
        original = register.read_text()
        selected = ["--select", "DEL-02-01"]
        for hints in ["SOW-0002;SOW-0003", "TBD", '"SOW-0002, SOW-0003"']:
            with self.subTest(hints=hints):
                register.write_text(original.replace("SOW-0002", hints).replace("OBJ-002", "TBD"))
                before = files(self.job)
                result, = self.command("guide", self.job, *selected)["contributions"]
                self.assertEqual(result["project_scope_refs"], ["SOW-0002"])
                self.assertEqual(result["package_objective_refs"], ["OBJ-002"])
                self.command("status", self.job, *selected)
                self.command("save", self.job, PLAN + "/Work/Draft.md", *RECIPIENT, data=b"Draft")
                self.assertEqual(files(self.job), before)

    def test_placeholder_and_interrupted_writes_leave_the_job_recoverable(self):
        place = self.job / PLAN
        scope = place / "ScopeOfWork.md"
        valid = scope.read_bytes()
        blank = b"id: DEL-02-01\nname: Design bid plan\nneeds: []\n"
        (place / "deliverable.yaml").write_bytes(blank)
        (self.job / "Copy.txt").write_bytes(blank)
        edit = ["initial-needs", self.job, "DEL-02-01", "--recovery", "Copy.txt", *RECIPIENT]
        needs = b"needs: [{from: DEL-01-01, condition: Confirm mount before pricing}]"
        approved = apply(self.command(*edit, data=needs))
        scope.write_bytes(valid.split(b"\n---\n", 1)[0] + b"\n---\nTBD\n")
        selected = ["--select", "DEL-02-01"]
        before = files(self.job)
        self.assertIn("headings", self.command(*edit, data=needs, refuse=True))
        self.assertIn("headings", self.command("guide", self.job, *selected, refuse=True))
        self.assertEqual(files(self.job), before)
        scope.write_bytes(valid)
        for prefix in [".needs-", ".deliverable-"]:
            residue = place / (prefix + "ab" * 16)
            residue.write_bytes(needs)
            before = files(self.job)
            for action in (["guide", self.job, *selected], ["status", self.job, *selected],
                           ["prepare", self.job, *selected, *RECIPIENT], [*edit, *approved]):
                self.assertIn(residue.name, self.command(*action, data=needs, refuse=True))
            self.assertEqual(files(self.job), before)
            residue.unlink()
        self.assertEqual(self.command(*edit, *approved, data=needs)["edited"], [PLAN + "/deliverable.yaml"])

    def test_incomplete_handoff_and_bounded_discovery(self):
        (self.job / SITE / "deliverable.yaml").write_text("unreadable: [")
        other = self.command("guide", self.job, "--select", "DEL-02-01")
        self.assertEqual([r["name"] for r in other["contributions"]], ["Design bid plan"])
        self.assertNotIn(SITE + "/deliverable.yaml", other["inputs"])
        self.command("guide", self.job, "--select", "DEL-02-01", "--select", "DEL-01-01", refuse=True)
        (self.job / (PLAN + "_old")).mkdir()
        self.command("guide", self.job, "--select", "DEL-02-01", refuse=True)
        (self.job / REGISTER).unlink()
        before = files(self.job)
        handoff = self.command("guide", self.job)
        self.assertEqual(handoff["missing_records"], [REGISTER])
        self.assertNotIn("contributions", handoff)
        self.assertIn("Recover", handoff["choices"][-1])
        self.command("guide", self.job, "--select", "DEL-02-01", refuse=True)
        self.command("scaffold", self.job, "DEL-02-01", *RECIPIENT, refuse=True)
        self.assertEqual(files(self.job), before)

    def test_initial_needs_respect_boundaries_and_intervening_changes(self):
        scope = self.job / PLAN / "ScopeOfWork.md"
        target = self.job / PLAN / "deliverable.yaml"
        blank = b"id: DEL-02-01\nname: Design bid plan\nneeds: []\n"
        target.write_bytes(blank)
        recovery = self.job / "Prior.txt"
        recovery.write_bytes(blank)
        needs = b"needs:\n  - from: DEL-01-01\n    condition: Check the mounting detail before pricing."
        edit = ["initial-needs", self.job, "DEL-02-01", "--recovery", recovery.name,
                "--using", "Brief.md", *RECIPIENT]
        start = files(self.job)
        ok = apply(self.command(*edit, data=needs))
        cycle = self.command(*edit, data=needs.replace(b"DEL-01-01", b"DEL-02-01"))
        self.assertIn("Self-reference", cycle["preview"]["review"])
        for broken in [b"needs: []", b"needs: []\nneeds: []", needs + b"\nname: Other",
                       b"needs: [&one {from: DEL-01-01, condition: Compare mounts}, *one]",
                       needs + b"\ncode_paths: []", needs.replace(b"DEL-01-01", b"DEL-99-01"),
                       needs + b"\n    evidence_date: 2026-12-22",
                       b"needs: [{from: 'doc:../Elsewhere', condition: Read drawings}]"]:
            self.command(*edit, data=broken, refuse=True)
        for options in [ok[:-1], [*ok[:2], "--unwatched"], ["--apply", "old"]]:
            self.command(*edit, *options, data=needs, refuse=True)
        self.command(*edit, *ok, data=needs + b" New interpretation.", refuse=True)
        self.command(*edit[:-1], "Other", *ok, data=needs, refuse=True)
        self.assertEqual(files(self.job), start)
        for path in (self.job / "Brief.md", self.job / REGISTER, self.job / BASIS, scope, target, recovery):
            with self.subTest(path=path):
                old = path.read_bytes()
                path.write_bytes(old + b"\n# Revised\n")
                changed = files(self.job)
                self.command(*edit, *ok, data=needs, refuse=True)
                self.assertEqual(files(self.job), changed)
                path.write_bytes(old)
        recovery.unlink()
        recovery.symlink_to(target)
        self.command(*edit, *ok, data=needs, refuse=True)
        self.assertEqual(target.read_bytes(), blank)

    def test_packer_checks_the_destination_before_building(self):
        destination = self.job.parent / "Prior.zip"
        destination.write_bytes(b"prior version")
        library = Path(os.environ["CHIRALITY_LIBRARY"]).resolve()
        with patch.object(pack_project, "estimates") as build:
            with self.assertRaisesRegex(FileExistsError, "already exists"):
                pack_project.pack(library, destination)
            with self.assertRaisesRegex(NotADirectoryError, "existing folder"):
                pack_project.pack(library, self.job / "Missing" / "Kit.zip")
            build.assert_not_called()
        self.assertFalse((self.job / "Missing").exists())
        self.assertEqual(destination.read_bytes(), b"prior version")

    def test_two_drafts_one_requested_save(self):
        old = files(self.job)
        blank = load_workbook(self.kit / "Labour.xlsx", data_only=True)["Labour"]
        self.assertEqual(blank["F5"].value, "OPEN")
        inlet = load_workbook(self.job / PLAN / "Work/Inlet.xlsx", data_only=True)["Labour"]
        self.assertEqual([inlet[k].value for k in ["B5", "C5", "F8"]], [8, 600, "Brief.md · G1"])
        target = PLAN + "/Work/Bid/Assumption.md"
        save = ["save", self.job, target, "--using", "Brief.md", *RECIPIENT]
        a, b = b"Inlet only, 8 h at 75 USD/h", b"Allow 8 h at each site, conditional"
        first = self.command(*save, data=a)
        second = self.command(*save, data=b)
        self.assertNotEqual(first["confirmation"], second["confirmation"])
        self.assertEqual(first["created"], [])
        for changed, content in ((save, b), (save[:-1] + ["External"], a),
                                 (["save", self.job, "Elsewhere.md", *RECIPIENT], a)):
            self.command(*changed, *apply(first), data=content, refuse=True)
        self.command(*save, *apply(first)[:-1], data=a, refuse=True)
        self.command(*save, *apply(first)[:2], "--unwatched", data=a, refuse=True)
        self.assertEqual(files(self.job), old)
        made = self.command(*save, *apply(first), data=a)
        self.assertEqual(made["created"], [PLAN + "/Work/Bid/", target])
        self.command(*save, *apply(second), data=b, refuse=True)
        self.assertEqual(files(self.job), {**old, Path(target): a})

    def test_packaged_plan_and_estimate(self):
        guide = (self.kit / "Estimate.md").read_text(encoding="utf8")
        entry = (self.kit / "New project/AGENTS.md").read_text(encoding="utf8")
        for name in ("Estimate.md", "Labour.xlsx", "Estimate and schedule.xlsx"):
            self.assertIn(name, entry)
        for path, total, finish in (("Estimate and schedule.xlsx", "OPEN", "UNKNOWN"),
                                    ("Examples/Two gauges P1.xlsx", 4900, 7)):
            self.assertIn(path, guide)
            workbook = self.kit / path
            calculated = load_workbook(workbook, data_only=True)
            formula = load_workbook(workbook)
            for address, answer in (("B6", total), ("N6", finish)):
                self.assertEqual(calculated["Overview"][address].value, answer)
                self.assertEqual(formula["Overview"][address].data_type, "f")
            self.assertEqual(formula["Plan"]["P13"].data_type, "f")
            self.assertEqual(formula["Estimate"]["H5"].data_type, "f")
            with ZipFile(workbook) as parts:
                self.assertFalse(any(name.startswith("xl/externalLinks/") for name in parts.namelist()))
                self.assertNotIn("xl/vbaProject.bin", parts.namelist())
        self.assertFalse(any(self.job.rglob("*P1.xlsx")))

    def test_changed_source_job_or_destination_refuses_save(self):
        save = ["save", self.job, "Case.md", "--using", "Brief.md", *RECIPIENT]
        data = b"trial"
        args = apply(self.command(*save, data=data))
        brief = self.job / "Brief.md"
        original = brief.read_bytes()
        brief.write_bytes(b"Revised brief")
        self.command(*save, *args, data=data, refuse=True)
        self.assertFalse((self.job / "Case.md").exists())
        brief.write_bytes(original)
        self.job.rename(self.job.with_name("Old job"))
        shutil.copytree(self.kit / "Two gauges", self.job)
        self.command(*save, *args, data=data, refuse=True)
        args = apply(self.command(*save, data=data))
        (self.job / "Case.md").write_bytes(b"another person's case")
        old = files(self.job)
        self.command(*save, *args, data=data, refuse=True)
        for name in ("../escape.md", ".git/config.md", "skills/method.md",
                     "workflows/draft.yaml", "AGENTS.md", "Elsewhere/CLAUDE.md",
                     "GEMINI.md", "Agents.Override.md", "init-prompt.md",
                     "CLAUDE.local.md", "Folder/AGENT.md", "QWEN.md"):
            self.command("save", self.job, name, *RECIPIENT, data=data, refuse=True)
        error = self.command("save", self.job, "Brief 2.md", *RECIPIENT, data=b"\xff", refuse=True)
        self.assertIn("UTF-8", error)
        self.assertEqual(files(self.job), old)

    def test_start_an_empty_job_and_reopen_in_a_fresh_process(self):
        job = self.job.parent / "Initial definition"
        shutil.copytree(self.kit / "New project", job)
        for name in ("Brief.md", "DBM.md", "execution/_Decomposition/DECOMPOSITION.md", REGISTER,
                     SITE + "/ScopeOfWork.md", SITE + "/deliverable.yaml",
                     PLAN + "/ScopeOfWork.md", PLAN + "/deliverable.yaml"):
            contents = (self.job / name).read_bytes()
            save = ["save", job, name, *RECIPIENT]
            self.command(*save, *apply(self.command(*save, data=contents)), data=contents)
            self.assertEqual((job / name).read_bytes(), contents)
        setup = ["prepare", job, *RECIPIENT, "--select", "DEL-02-01"]
        self.command(*setup, *apply(self.command(*setup)))
        self.assertTrue((job / PLAN / "Work").is_dir())
        self.assertFalse((job / SITE / "Work").exists())
        self.assertEqual(self.command("status", job)["missing_folders"], [SITE + "/Work"])
        for invalid in ("execution/PKG-01/DEL-02-01/Work/Case.md",
                        "execution/PKG-02/DEL-02-99/Work/Case.md"):
            self.command("save", job, invalid, *RECIPIENT, data=b"case", refuse=True)

    def test_checkout_restore_and_archive(self):
        note = self.job / PLAN / "Work/Design-plan.md"
        note.write_text("Local edit")
        prepare = ["prepare", self.job, *RECIPIENT]
        status = ["status", self.job, "--using", PLAN + "/Work/Design-plan.md"]
        before = self.command(*status)
        records = before["selection"]["records"]
        self.assertEqual([r["id"] for r in records], ["DEL-01-01", "DEL-02-01"])
        uses = [n for n in records[1]["needs"] if n["from"] == "DEL-01-01"]
        self.assertEqual(len(uses), 2)
        self.assertNotEqual(uses[0]["condition"], uses[1]["condition"])
        for name in ("Old", "Duplicate"):
            archive = note.parent / name
            archive.mkdir()
            key = "DEL-99-01" if name == "Old" else "DEL-01-01"
            (archive / "deliverable.yaml").write_text(f"id: {key}\nname: archive\nneeds: []\n")
            (archive / "ScopeOfWork.md").write_text("Old scope")
            self.assertEqual(before, self.command(*status))
        old = files(self.job)
        plan = self.command(*prepare)
        folders = ["skills", "tools", "workflows", SITE + "/Work"]
        self.assertEqual(plan["preview"]["new_folders"], folders)
        self.assertFalse(any((self.job / name).exists() for name in folders))
        result = self.command(*prepare, *apply(plan))
        self.assertEqual(result["created"], [n + "/" for n in folders])
        self.assertTrue(all((self.job / name).is_dir() for name in folders))
        self.assertEqual(self.command(*prepare, *apply(self.command(*prepare)))["created"], [])
        self.assertEqual(files(self.job), old)
        note.unlink()
        self.assertIn("Design-plan.md", self.command(*status, refuse=True))
        self.assertFalse(note.exists())

    def test_no_partial_selection_or_unsafe_write(self):
        prepare = ["prepare", self.job, *RECIPIENT]
        args = apply(self.command(*prepare))
        target = self.job / PLAN / "ScopeOfWork.md"
        text = target.read_text(encoding="utf8")
        target.write_text(text + "\nRevised scope\n", encoding="utf8")
        self.command(*prepare, *args, refuse=True)
        target.unlink()
        self.assertIn("ScopeOfWork.md", self.command(*prepare, refuse=True))
        first = self.command("status", self.job, "--select", "DEL-01-01")
        self.assertEqual(len(first["selection"]["records"]), 1)
        target.write_text(text.replace("deliverable_id: DEL-02-01", "deliverable_id: DEL-01-01"))
        self.command(*prepare, refuse=True)
        target.write_text(text, encoding="utf8")
        competing = self.job / (SITE + "_other")
        competing.mkdir()
        self.command(*prepare, refuse=True)
        competing.rmdir()
        other = self.job.parent / "Elsewhere"
        other.mkdir()
        (self.job / SITE / "Work").symlink_to(other, target_is_directory=True)
        self.command(*prepare, *args, refuse=True)
        self.assertEqual(list(other.iterdir()), [])
        self.assertFalse((self.job / "skills").exists())

    def test_malformed_register_or_declaration_returns_no_records(self):
        register = self.job / REGISTER
        original = register.read_text(encoding="utf8")
        for broken in (original + original.splitlines()[-1] + "\n",
                       original.replace("DEL-02-01_design", "DEL-01-01_design"),
                       original.replace("DEL-01-01,PKG-01", "DEL-01-01,PKG-02")):
            register.write_text(broken, encoding="utf8")
            self.command("status", self.job, refuse=True)
        register.write_text(original, encoding="utf8")
        path = self.job / PLAN / "deliverable.yaml"
        original = path.read_text(encoding="utf8")
        for broken in (original + "\nneeds: []\n", original.replace("DEL-01-01", "DEL-99-02"),
                       original.replace("Design bid plan", "Wrong"), "id: ["):
            path.write_text(broken, encoding="utf8")
            self.command("status", self.job, refuse=True)


if __name__ == "__main__":
    unittest.main()
