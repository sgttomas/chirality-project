"""Regression examples for the setup checks that complement the Library."""

import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import check_setup as setup


class SetupChecks(unittest.TestCase):
    def test_missing_contribution_with_valid_survivor(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            rows = [{"DeliverableID": f"DEL-02-0{i}", "PackageID": "PKG-02"} for i in (1, 2)]
            for row in rows:
                folder = root / row["PackageID"] / row["DeliverableID"]
                folder.mkdir(parents=True)
                for name in ("ScopeOfWork.md", "deliverable.yaml"):
                    (folder / name).touch()
            self.assertEqual(len(setup.inventory(rows, root)), 2)
            (folder / "ScopeOfWork.md").unlink()
            (folder / "deliverable.yaml").unlink()
            self.assertEqual(len(setup.inventory(rows[:1], root)), 1)
            with self.assertRaisesRegex(ValueError, "DEL-02-02"):
                setup.inventory(rows, root)

    def test_mismatched_handoff(self):
        section = "## Product Structure\nOne shared source\n"
        design = section + "## Examination and Integrated Path\n"
        setup.structure_check(design, section)
        with self.assertRaisesRegex(ValueError, "differs"):
            setup.structure_check(design, section.replace("One", "Two"))

    def test_missing_or_indirect_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            path = Path("docs/guide.md")
            (root / "guides").mkdir()
            (root / "guides/guide.md").touch()
            with self.assertRaisesRegex(ValueError, "guide.md"):
                setup.check_files([path], root)
            (root / "docs").symlink_to("guides", target_is_directory=True)
            with self.assertRaisesRegex(ValueError, "guide.md"):
                setup.check_files([path], root)
            setup.check_files([Path("guides/guide.md")], root)

    def test_development_tools_and_product_roots(self):
        roots = {Path("tools/verify"): "verification"}
        setup.check_paths([Path("tools/check_setup.py")], roots)
        with self.assertRaisesRegex(ValueError, "unallocated"):
            setup.check_paths([Path("tools/new.py")], roots)
        with self.assertRaisesRegex(ValueError, "native product checks"):
            setup.check_paths([Path("tools/verify/new.py")], roots)

    def test_basis_cannot_depend_on_its_assignment_consumer(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(setup, "ROOT", Path(tmp)):
            basis = Path("instruments/basis/labels.py")
            caller = Path("instruments/work/orders.py")
            modules = {basis: "MOD-04", caller: "MOD-05"}
            edges = {"MOD-04": set(), "MOD-05": {"MOD-04"}}
            for path in modules:
                (setup.ROOT / path.parent).mkdir(parents=True)
            (setup.ROOT / caller).write_text("from instruments.basis.labels import add_basis")
            (setup.ROOT / basis).write_text("import openpyxl")
            setup.check_instrument_imports(modules, edges)
            (setup.ROOT / basis).write_text("import instruments.work.orders")
            with self.assertRaisesRegex(ValueError, "Unallocated import"):
                setup.check_instrument_imports(modules, edges)

    def test_booking_cannot_depend_on_what_it_costs(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(setup, "ROOT", Path(tmp)):
            plan = Path("instruments/plan/schedule.py")
            cost = Path("instruments/cost/estimate.py")
            modules = {plan: "MOD-06", cost: "MOD-07"}
            for path in modules:
                (setup.ROOT / path.parent).mkdir(parents=True)
            (setup.ROOT / plan).write_text("import openpyxl")
            (setup.ROOT / cost).write_text("from instruments.plan.schedule import add_schedule")
            deps = {"MOD-06": {"MOD-04", "MOD-05"}, "MOD-07": {"MOD-04", "MOD-05", "MOD-06"}}
            setup.check_instrument_imports(modules, deps)
            (setup.ROOT / plan).write_text("import instruments.cost.estimate")
            with self.assertRaisesRegex(ValueError, "Unallocated import"):
                setup.check_instrument_imports(modules, deps)

    def test_job_reads_the_selected_parser_and_cannot_load_the_estimator(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(setup, "ROOT", Path(tmp)):
            reader = Path("tools/job/current.py")
            cost = Path("instruments/cost/labour.py")
            modules = {reader: "MOD-10", cost: "MOD-07"}
            for path in modules:
                (setup.ROOT / path.parent).mkdir(parents=True)
            (setup.ROOT / cost).write_text("import openpyxl")
            (setup.ROOT / reader).write_text("from tools.deliverables.cli import parse")
            setup.check_instrument_imports(modules, {"MOD-10": {"MOD-01"}})
            (setup.ROOT / reader).write_text("from instruments.cost.labour import workbook")
            with self.assertRaisesRegex(ValueError, "Unallocated import"):
                setup.check_instrument_imports(modules, {"MOD-10": {"MOD-01"}})
            with self.assertRaisesRegex(ValueError, "delivery guide"):
                setup.check_instrument_imports({Path("methods/delivery/tool.py"): "MOD-11"}, {})

    def test_product_source_needs_an_allocated_consumer_and_a_real_check(self):
        key = "DEL-06-01"
        source = Path("edition/compose.mjs")
        test = Path("tests/edition/test.mjs")
        paths = [source, test]
        product = setup.check_paths(paths, {Path("edition"): "MOD-12"})
        doc = {"code_paths": [str(source)], "checks": [str(test)]}
        allocation = {key: {"MOD-12"}}
        setup.check_bindings(paths, product, {key: doc}, allocation)
        with self.assertRaisesRegex(ValueError, "not allocated"):
            setup.check_bindings(paths, product, {key: doc}, {key: {"MOD-04"}})
        with self.assertRaisesRegex(ValueError, "missing checks reference"):
            setup.check_bindings([source], product, {key: doc}, allocation)
        with self.assertRaisesRegex(ValueError, "No checks"):
            setup.check_bindings(paths, product, {key: dict(doc, checks=[])}, allocation)
        with self.assertRaisesRegex(ValueError, "missing from a declaration"):
            setup.check_bindings(paths, product, {}, allocation)

    def test_edition_cannot_import_an_unrelated_module(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            entry = root / "edition/trial.mjs"
            entry.parent.mkdir()
            selection = root / "edition/selection.json"
            selection.write_text('{"app": "' + 'a' * 40 + '"}')
            (root / "unrelated.mjs").write_text("export default 1")
            command = ["node", "--experimental-vm-modules", setup.ROOT / "tools/check_edition.mjs",
                       entry, selection]
            env = {**os.environ, "APP_SOURCE": ""}
            entry.write_text('import "node:fs"')
            subprocess.run(command, cwd=root, env=env, capture_output=True, check=True)
            entry.write_text('import "../unrelated.mjs"')
            result = subprocess.run(command, cwd=root, env=env, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Import outside the edition", result.stderr)

    def test_assembly_cannot_stand_in_for_the_person_using_the_result(self):
        offer, booking, assembly = "DEL-05-01", "DEL-04-02", "DEL-06-06"
        phases = {offer: 4, booking: 6, assembly: 10}
        later = {(offer, booking): "OBJ-005"}
        scopes = {offer: "- **VER-005** — Compare OBJ-005 with DEL-04-02"}
        use = {"consumer": offer, "from": booking, "source": "execution/offer#needs[0]",
               "gating": False, "when": "Combined OBJ-005 once booked."}
        assembled = dict(use, consumer=assembly, source="execution/assembly#needs[0]")
        local = {(assembly, booking)}
        checked = setup.check_examinations([use, assembled], phases, local, later, scopes)
        self.assertEqual(checked, {"offer#needs[0]": "OBJ-005"})
        with self.assertRaisesRegex(ValueError, "Missing combined"):
            setup.check_examinations([assembled], phases, local, later, scopes)
        with self.assertRaisesRegex(ValueError, "Missing direct"):
            setup.check_examinations([use], phases, local, later, scopes)
        with self.assertRaisesRegex(ValueError, "verification"):
            setup.check_examinations([use, assembled], phases, local, later, {offer: ""})
        for changed in (dict(use, gating=True), dict(use, when="At first use"),
                        dict(use, when="Combined OBJ-006 after transfer.")):
            with self.subTest(changed=changed), self.assertRaisesRegex(ValueError, "later input"):
                setup.check_examinations([changed, assembled], phases, local, later, scopes)
        with self.assertRaisesRegex(ValueError, "later input"):
            setup.check_examinations([use], phases, set(), {}, scopes)

    def test_findings_require_the_same_check_and_exact_input(self):
        staged = {"offer#needs[0]": "OBJ-005"}
        for code, path in (("XSU-004", "offer#needs[1]"), ("XSU-005", "offer#needs[0]")):
            report = {"skipped": [], "findings": [{"code": code, "path": path}]}
            with self.subTest(code=code), self.assertRaisesRegex(ValueError, code):
                setup.check_findings(report, staged)
        with self.assertRaisesRegex(ValueError, "Skipped"):
            setup.check_findings({"skipped": ["orders"], "findings": []}, staged)

    def test_merge_authorship_is_independent_of_committer(self):
        author = "sgttomas\t15331132+sgttomas@users.noreply.github.com"
        merge = f"abc\t{author}\tGitHub\tnoreply@github.com"
        setup.check_identities(merge)
        with self.assertRaisesRegex(ValueError, "abc"):
            setup.check_identities(merge.replace(author, "Unknown\tunexpected@example.invalid"))
        with self.assertRaisesRegex(ValueError, "abc"):
            setup.check_identities(merge.replace("noreply@github.com", "unexpected@example.invalid"))


if __name__ == "__main__":
    unittest.main()
