"""Check job file effects against disposable directories and independent reads."""

import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.job.files import Root


class JobFiles(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        base = Path(scratch.name).resolve()
        self.job = base / "Sample job"
        self.other = base / "Other"
        self.job.mkdir()
        self.other.mkdir()
        (self.other / "record").write_bytes(b"original")

    def refuse(self, root, path):
        for action, args in ((root.kind, ()), (root.names, ()), (root.read, ()),
                             (root.mkdir, ()), (root.create, (b"replacement",))):
            with self.subTest(action=action.__name__, path=path):
                with self.assertRaises((ValueError, OSError)):
                    action(path, *args)

    def test_create_one_level_and_reopen(self):
        with Root(self.job) as root:
            identity = root.identity
            self.assertIsInstance(identity, str)
            self.assertEqual(root.kind("Work/case 1"), "missing")
            for action in (root.read, root.mkdir, root.names):
                with self.assertRaises(FileNotFoundError):
                    action("Work/case 1")
            with self.assertRaises(FileNotFoundError):
                root.create("Work/case 1", b"test")
            self.assertEqual(list(self.job.iterdir()), [])
            root.mkdir("Work")
            self.assertEqual(root.kind("Work"), "directory")
            root.create("Work/case 1", b"\x00\xff")
            root.create("Work/empty", b"")
        with Root(str(self.job)) as root:
            self.assertEqual(root.identity, identity)
            self.assertEqual(root.kind("Work/case 1"), "file")
            self.assertEqual(root.read("Work/case 1"), b"\x00\xff")
            self.assertEqual(root.read("Work/empty"), b"")
        self.assertEqual((self.job / "Work/case 1").read_bytes(), b"\x00\xff")
        with self.assertRaises((ValueError, OSError)):
            root.kind("Work")

    def test_root_is_held_and_replacement_has_another_identity(self):
        (self.job / "note").write_bytes(b"first")
        with Root(self.job) as first:
            self.job.rename(self.job.with_name("Prior"))
            self.job.mkdir()
            with Root(self.job) as second:
                self.assertNotEqual(first.identity, second.identity)
                self.assertEqual(first.read("note"), b"first")
                self.assertEqual(second.kind("note"), "missing")

    def test_setup_only_publishes_complete_files_and_preserves_collisions(self):
        with Root(self.job) as root:
            for name in ("deliverable.yaml", "ScopeOfWork.md"):
                path = self.job / name
                for operation in ("fsync", "link"):
                    with patch.object(os, operation, side_effect=OSError("interrupted")), self.assertRaises(OSError):
                        root.create(name, b"complete")
                    self.assertFalse(path.exists())
                    self.assertFalse(any(p.name.startswith(".deliverable-") for p in self.job.iterdir()))
                root.create(name, b"complete")
                with self.assertRaises(FileExistsError):
                    root.create(name, b"other")
                self.assertEqual(root.read(name), b"complete")

    def test_interrupted_or_stale_initial_fill_preserves_the_declaration(self):
        path = self.job / "deliverable.yaml"
        original = b"prepared"
        path.write_bytes(original)
        with Root(self.job) as root:
            for action in ("fsync", "replace"):
                with patch.object(os, action, side_effect=OSError("interrupted")), self.assertRaises(OSError):
                    root.replace_prepared(path.name, original, b"new")
                self.assertEqual(list(self.job.iterdir()), [path])
                self.assertEqual(path.read_bytes(), original)
            with self.assertRaises(ValueError):
                root.replace_prepared(path.name, b"different", b"new")
            self.assertEqual(path.read_bytes(), original)
            path.chmod(0o400)
            with self.assertRaises(ValueError):
                root.replace_prepared(path.name, original, b"new")
            self.assertEqual(list(self.job.iterdir()), [path])
            self.assertEqual(path.read_bytes(), original)

    def test_collisions_preserve_intervening_work(self):
        with Root(self.job) as root:
            self.assertEqual(root.kind("bid"), "missing")
            (self.job / "bid").write_bytes(b"issued")
            (self.job / "notes").mkdir()
            for name in ("bid", "notes"):
                with self.assertRaises(FileExistsError):
                    root.create(name, b"conflict")
                with self.assertRaises(FileExistsError):
                    root.mkdir(name)
            with self.assertRaises((ValueError, OSError)):
                root.read("notes")
            with self.assertRaises(ValueError):
                root.create("draft", "not bytes")
            self.refuse(root, "bid/child")
        self.assertEqual((self.job / "bid").read_bytes(), b"issued")
        self.assertEqual(list((self.job / "notes").iterdir()), [])
        self.assertFalse((self.job / "draft").exists())

    def test_ambiguous_names_and_escape(self):
        with Root(self.job) as root:
            for name in ("", ".", "..", "./note", "a/../note", "a//b", "a/",
                         "a\\b", "C:/note", " note", "note ", "a\nb", "bad\x00name",
                         "../Other/record", "../Other/new", str(self.other / "new")):
                self.refuse(root, name)
        self.assertEqual(list(self.job.iterdir()), [])
        self.assertEqual(list(self.other.iterdir()), [self.other / "record"])
        self.assertEqual((self.other / "record").read_bytes(), b"original")

    def test_linked_root_or_parent_and_redirected_work(self):
        work = self.job / "Work"
        work.mkdir()
        (self.other / "nested").mkdir()
        with Root(self.job) as root:
            self.assertEqual(root.kind("Work/new"), "missing")
            work.rename(self.job / "Retained")
            work.symlink_to(self.other, target_is_directory=True)
            for name in ("Work", "Work/new", "Work/record", "Work/nested/new"):
                self.refuse(root, name)
        for folder in ("relative", work, work / "nested", self.other / "record"):
            with self.assertRaises((ValueError, OSError)), Root(folder):
                self.fail("Unexpectedly entered an invalid root")
        self.assertTrue(work.is_symlink())
        self.assertEqual(list((self.job / "Retained").iterdir()), [])
        self.assertEqual((self.other / "record").read_bytes(), b"original")
        self.assertEqual(sorted(os.listdir(self.other)), ["nested", "record"])
        self.assertEqual(list((self.other / "nested").iterdir()), [])

    def test_replacement_during_open_is_refused_and_closed(self):
        opened = []
        real_open = os.open

        def swap(name, *args, **kwargs):
            target = self.job / name
            target.rename(self.job / (name + "-original"))
            replacement.rename(target)
            fd = real_open(name, *args, **kwargs)
            opened.append(fd)
            return fd

        with Root(self.job) as root:
            for name in ("file", "directory"):
                (self.job / name).write_bytes(b"agreed")
                replacement = self.job / "next"
                if name == "file":
                    replacement.write_bytes(b"other revision")
                else:
                    replacement.mkdir()
                with patch("os.open", swap), self.assertRaises((OSError, ValueError)):
                    root.read(name)
                with self.assertRaises(OSError):
                    os.fstat(opened.pop())
                self.assertEqual((self.job / (name + "-original")).read_bytes(), b"agreed")

    def test_list_immediate_names_without_opening_entries(self):
        package = self.job / "execution" / "PKG-01"
        (package / "DEL-01-01" / "Work").mkdir(parents=True)
        (package / "DEL-01-01-copy").mkdir()
        (package / "link").symlink_to(self.other / "record")
        (package / "dangling").symlink_to(self.other / "missing")
        (package / "alias").hardlink_to(self.other / "record")
        os.mkfifo(package / "pipe")
        with Root(self.job) as root:
            self.assertEqual(root.names("execution"), ["PKG-01"])
            self.assertEqual(root.names("execution/PKG-01"),
                             ["DEL-01-01", "DEL-01-01-copy", "alias", "dangling", "link", "pipe"])
            for entry in ("alias", "dangling", "link", "pipe"):
                self.refuse(root, "execution/PKG-01/" + entry)
        self.assertEqual((self.other / "record").read_bytes(), b"original")
        self.assertFalse((self.other / "missing").exists())


if __name__ == "__main__":
    unittest.main()
