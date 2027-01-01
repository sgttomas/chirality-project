"""Regression examples for the setup checks that complement the Library."""

import tempfile
import unittest
from pathlib import Path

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
