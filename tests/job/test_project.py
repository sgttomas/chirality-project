"""Try the extracted kit from outside the software checkout."""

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
            return report["error"]
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_open_without_setup_and_recover_methods(self):
        new = self.kit / "New project"
        self.assertEqual(set(files(new)), {Path("AGENTS.md")})
        self.assertIn("No current register", self.command("status", new)["coverage"])
        for doc in ("Start.md", "Organisation.md", "README.md"):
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
