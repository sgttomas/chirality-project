"""Exercise the actual labour workbook and inspect Calc's saved results."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unicodedata
import unittest

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[2]
GENERATOR = [sys.executable, "-B", "-m", "instruments.cost.labour"]


def calculate(folder, sources, destination):
    destination.mkdir()
    run = subprocess.run(
        ["libreoffice", f"-env:UserInstallation={(folder / 'profile').as_uri()}",
         "--headless", "--convert-to", "xlsx", "--outdir", destination, *sources],
        capture_output=True, text=True, check=True, timeout=90)
    if {p.name for p in destination.iterdir()} != {p.name for p in sources}:
        raise AssertionError(run.stdout + run.stderr)


def edit(source, destination, changes):
    book = load_workbook(source)
    for address, value in changes.items():
        book["Labour"][address] = value
    book.save(destination)


def line(row, *values):
    return dict(zip((f"{col}{row}" for col in "BCDEFG"), values, strict=True))


class LabourEstimate(unittest.TestCase):
    def test_new_output_only(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "kept.xlsx"
            path.write_bytes(b"original")
            for target in (path, path.with_suffix(".xls")):
                run = subprocess.run([*GENERATOR, target], cwd=ROOT, capture_output=True)
                self.assertNotEqual(run.returncode, 0)
            self.assertEqual(path.read_bytes(), b"original")
            self.assertFalse(path.with_suffix(".xls").exists())

    def check_results(self, path, expected):
        book = load_workbook(path)
        calculated = load_workbook(path, data_only=True)
        for address, answer in expected.items():
            with self.subTest(case=path.name, cell=address):
                self.assertEqual(book["Labour"][address].data_type, "f")
                result = calculated["Labour"][address]
                self.assertEqual(result.data_type, "s" if isinstance(answer, str) else "n")
                self.assertEqual(result.value, answer)

    def test_estimate_and_replay(self):
        with TemporaryDirectory() as directory:
            folder = Path(directory)
            starter, example = folder / "starter.xlsx", folder / "example.xlsx"
            subprocess.run([*GENERATOR, starter], cwd=ROOT, check=True)
            subprocess.run([*GENERATOR, "--example", example], cwd=ROOT, check=True)
            blank = load_workbook(starter)["Labour"]
            for address in ("B8", "C8", "F8", "I8", "C9", "C10", "G10", "J10"):
                self.assertIsNone(blank[address].value)
            for row in blank["B14:G23"]:
                self.assertTrue(all(c.value is None for c in row))
                self.assertTrue(all(c.number_format == "General" for c in row[2:]))

            design = {"B5": 8, "C5": 600, "F5": 600, "H14": 8, "I14": 600, "J14": "Priced"}
            unpriced = {"B5": 8, "C5": "—", "F5": "OPEN", "H14": 8, "I14": "UNKNOWN"}
            missing = {"B5": "—", "C5": "—", "F5": "OPEN", "H14": "UNKNOWN", "I14": "UNKNOWN"}
            cases = {
                starter: {"B5": "—", "C5": "—", "F5": "OPEN", "I5": "No lines entered"},
                example: {**design, "D10": "VALUE", "H10": "VALUE", "H2": "FICTIONAL EXAMPLE"},
            }

            def trial(name, changes, expected, source=example):
                path = folder / f"{name}.xlsx"
                edit(source, path, changes)
                cases[path] = expected

            trial("offer", {
                "B8": "Two gauges", "C8": "R1", "F8": "Offer R1", "I8": "Estimator",
                "C9": "Labour before hire", "C10": "current", "G10": "current", "J10": "ABSENT",
                **line(14, "Design", "site", 2, 8, 0, 75),
                **line(15, "Install", "site", 2, 8, 0, 75),
                **line(16, "Test", "site", 2, 8, 0, 75),
                **line(23, "Demonstrate", "job", 1, 8, 0, 75),
            }, {"B5": 56, "C5": 4200, "F5": 4200, "I14": 1200, "I15": 1200,
                "I16": 1200, "I23": 600}, starter)
            trial("partial", {**line(15, "Review", "job", 1, 3, 1, None), "B16": "Site walk"},
                  {"B5": 12, "C5": 600, "F5": "OPEN", "H15": 4, "I15": "UNKNOWN",
                   "H16": "UNKNOWN", "I5": "1 priced   /   2 open"})
            trial("lost_formula", {**line(15, "Review", "job", 1, 3, 1, 90), "I15": None},
                  {"B5": 12, "C5": 600, "F5": "OPEN", "I5": "1 priced   /   1 open",
                   "J15": "Restore formula"})
            trial("lost_warning", {**line(15, "Review", "job", 1, 8, 0, None), "J15": None},
                  {"B5": 16, "C5": 600, "F5": "OPEN", "I5": "1 priced   /   1 open",
                   "I15": "UNKNOWN"})
            trial("stray_value", {**line(15, "Review", "job", 1, 8, 0, None), "I16": 600},
                  {"B5": 16, "C5": 600, "F5": "OPEN", "I5": "1 priced   /   1 open",
                   "I15": "UNKNOWN"})
            trial("stray_pair", {"H16": 8, "I16": 600}, {**design, "I5": "1 priced   /   0 open"})
            trial("overwritten_hours", {"H14": 10},
                  {"H2": "EDITED EXAMPLE   /   RECHECK BASIS"})
            trial("space_in_job", {"B8": "\u00a0"}, {**missing, "D10": "UNKNOWN", "H10": "UNKNOWN"})
            trial("space_in_source", {"F8": "\u2007\u202f"}, {**missing, "D10": "UNKNOWN"})
            trial("space_in_scope", line(15, "\u00a0", "gauge", 1, 8, 0, 75),
                  {"B5": 8, "C5": 600, "F5": "OPEN", "I5": "1 priced   /   1 open",
                   "H15": "UNKNOWN", "I15": "UNKNOWN", "J15": "Enter scope"})
            trial("space_in_unit", {"C14": " \t\u00a0 "}, {**missing, "J14": "Enter unit"})
            trial("text_with_space", {"B8": "Two\u00a0gauges", "B14": "Inlet\u00a0design"}, design)
            invisible = "".join(c for c in map(chr, range(32, sys.maxunicode + 1))
                                if c.isspace() or unicodedata.category(c) == "Cf")
            for field, value in (("B8", "\u2003"), ("C8", "\ufeff"), ("F8", "\u2060"),
                                 ("I8", "\u00ad"), ("C9", invisible + "\t\n ")):
                trial("format-" + field, {field: value}, {**missing, "D10": "UNKNOWN", "H10": "UNKNOWN"})
            trial("empty_description", line(15, "\u3000", "gauge", 1, 8, 0, 75),
                  {"B5": 8, "C5": 600, "F5": "OPEN", "I15": "UNKNOWN", "J15": "Enter scope"})
            trial("format_unit", {"C14": "\u200b\u2009"}, {**missing, "J14": "Enter unit"})
            trial("local_names", {"B8": "موقع", "B14": "\u200b設計", "C14": "台"}, design)
            trial("other_work", {"B14": "Hand over data", "C14": "job"},
                  {**design, "H2": "EDITED EXAMPLE   /   RECHECK BASIS"})
            trial("purchase", {"J10": "UNKNOWN"}, {**design, "F5": "OPEN"})
            trial("invalid_purchase", {"J10": "missing"}, {**design, "F5": "OPEN"})
            trial("allowance", {"D14": 2, "E14": 4, "F14": 1, "G14": 75.126},
                  {"H14": 9, "I14": 676.134, "C5": 676.13, "F5": 676.13})
            trial("half_cent", {"E14": 1, "G14": 75.125},
                  {"I14": 75.125, "C5": 75.13, "F5": 75.13})
            trial("round_once", {"E14": 1, "G14": 75.126,
                                 **line(15, "Review", "job", 1, 1, 0, 75.126),
                                 **line(16, "Issue", "job", 1, 1, 0, 75.126)},
                  {"I14": 75.126, "I15": 75.126, "I16": 75.126, "C5": 225.38, "F5": 225.38})
            trial("zero", {"G14": 0}, {"B5": 8, "C5": 0, "F5": 0, "I14": 0})
            trial("numeric", {"D14": 0, "F14": 1, "G14": "=40+35"}, {"B5": 1, "F5": 75})
            trial("missing-rate", {"G14": None}, unpriced)
            for index, value in enumerate((True, False, "=3>1", "=FALSE()", "75", "=NA()", -1)):
                trial(f"rate-{index}", {"G14": value}, unpriced)
            for index, (address, value) in enumerate((
                ("D14", True), ("E14", False), ("F14", "=TRUE()"), ("E14", "8"),
                ("D14", "=NA()"), ("F14", -1), ("C14", " "), ("B14", "\t"),
            )):
                trial(f"effort-{index}", {address: value}, missing)
            for address in ("B8", "C8", "F8", "I8", "C9", "D14", "E14", "F14"):
                trial(f"blank-{address}", {address: None}, missing)
            for address, value in (("C10", "stale"), ("I25", "different")):
                trial(f"missing-{address}", {address: value}, missing)
            for address, value in (("G10", "stale"), ("G13", "USD / day")):
                trial(f"invalid-{address}", {address: value}, {**unpriced, "H10": "UNKNOWN"})

            saved = folder / "saved"
            calculate(folder, list(cases), saved)
            for path, expected in cases.items():
                self.check_results(saved / path.name, expected)

            original = saved / example.name
            book = load_workbook(original)
            self.assertEqual(book["Labour"]["F8"].value, "Brief.md · G1")
            self.assertEqual(book["Labour"]["I25"].value, "IF-07 v1")
            for label in ("Job", "Case", "SourceRevision", "EffortState", "RateState",
                          "Quantity_14", "Rate_14", "LineHours_14", "LineCost_14", "ScopeCost"):
                self.assertIn(label, book.defined_names)
            hours, rate, restore = (folder / f"{name}.xlsx" for name in ("hours", "rate", "restore"))
            edit(original, hours, {"E14": 10})
            edit(original, rate, {"G14": 80})
            edit(saved / "missing-rate.xlsx", restore, {"G14": 75})
            blank_job = folder / "blank-job-reopened.xlsx"
            edit(original, blank_job, {"B8": "\u00a0\u2003\u200b\ufeff"})
            filled = folder / "filled.xlsx"
            edit(saved / starter.name, filled, {
                "B8": "Test job", "C8": "Option A", "F8": "Notes · A1", "I8": "Team",
                "C9": "Checking only", "C10": "current", "G10": "current", "J10": "ABSENT",
                **line(14, "Check", "drawing", 3, 1.5, 0.5, 80),
                **line(15, "Review", "set", 1, 1, 0, 120),
            })
            replay = folder / "replay"
            calculate(folder, [hours, rate, restore, original, filled, blank_job], replay)
            self.check_results(replay / blank_job.name, {**missing, "D10": "UNKNOWN"})
            self.check_results(replay / filled.name, {"B5": 6, "I14": 400, "I15": 120, "F5": 520})
            self.check_results(replay / hours.name, {"B5": 10, "F5": 750})
            self.check_results(replay / rate.name, {"B5": 8, "F5": 640})
            self.check_results(replay / restore.name, design)
            self.check_results(replay / original.name, design)
            self.check_results(original, design)


if __name__ == "__main__":
    unittest.main()
