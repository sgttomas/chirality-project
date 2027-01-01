"""Recalculate the two-site workbook in LibreOffice against independent observations."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from openpyxl import load_workbook


REFERENCE = json.loads(Path(__file__).with_name("two_sites.json").read_text(encoding="utf-8"))
ROOT = Path(__file__).resolve().parents[2]


def cell(book, key):
    if key not in book.defined_names:
        return book["Check"][key]
    (sheet, address), = book.defined_names[key].destinations
    return book[sheet][address]


def report(usd, finding, per_estimate_key=None, per_order_key=None,
           *, estimate="VALUE", order="VALUE"):
    forward = per_estimate_key if per_estimate_key is not None else ["OPEN", "OPEN"]
    reverse = per_order_key if per_order_key is not None else ["OPEN", "OPEN"]
    return {"B5": usd, "E5": finding, "H5": 1200 if order == "VALUE" else "OPEN",
            "G10": forward[0], "G11": forward[1],
            "G16": reverse[0], "G17": reverse[1], "EstimateState": estimate, "OrderState": order}


def prepare_trials(folder):
    raw = folder / "Gauges.xlsx"
    subprocess.run([sys.executable, "-B", "-m", "instruments.work.orders", raw],
                   cwd=ROOT, check=True)
    expected = {}
    for name, case in REFERENCE["cases"].items():
        path = raw if name == "swapped" else folder / f"{name}.xlsx"
        if path != raw:
            book = load_workbook(raw)
            for row, values in enumerate(case["estimate"], 10):
                for column, value in enumerate(values, 2):
                    book["Check"].cell(row, column).value = value
            cell(book, "OrderSupport").value = case["order_support"]
            book.save(path)
        state = "VALUE" if case["order_support"] == "current" else "UNKNOWN"
        expected[path.name] = report(**case["expect"], order=state)
        both = case["expect"]["finding"]
        findings = {
            "duplicate_inlet": ("matched", "matched", "duplicate", "unmatched"),
            "case": ("unmatched", "matched", "unmatched", "matched"),
            "wildcard": ("unmatched", "matched", "unmatched", "matched"),
            "wrong_unit": ("unit mismatch", "matched", "unit mismatch", "matched"),
        }.get(name, (both,) * 4)
        expected[path.name].update(zip(("H10", "H11", "H16", "H17"), findings))

    def edit(name, changes, result, source="correct"):
        book = load_workbook(folder / f"{source}.xlsx")
        for key, value in changes.items():
            cell(book, key).value = value
        book.save(folder / f"{name}.xlsx")
        expected[f"{name}.xlsx"] = result

    edit("blank", {"F10": None}, {"B5": "OPEN", "E5": "open", "H5": 1200,
                                  "H10": "open", "H16": "open", "H11": "matched"})
    edit("blank_order", {"F16": None}, {"B5": 1200, "E5": "open", "H5": "OPEN",
                                        "H10": "open", "H16": "open", "H17": "matched"})
    edit("zero", {"F10": 0, "F11": 0}, report(0, "amount mismatch", [1, 1], [1, 1]))
    invalid = {"E5": "open", "H10": "open", "H16": "open", "H11": "matched", "H17": "matched"}
    for label, logical, number in (("true", True, 1), ("false", False, 0)):
        edit(label + "_estimate", {"F10": logical}, {**invalid, "B5": "OPEN", "H5": 1200})
        edit(label + "_order", {"F16": logical}, {**invalid, "B5": 1200, "H5": "OPEN"})
        edit(label + "_both", {"F10": logical, "F16": logical},
             {**invalid, "B5": "OPEN", "H5": "OPEN"})
        edit(label + "_hours", {"D10": logical, "D16": logical},
             {**invalid, "B5": 1200, "H5": 1200})
        edit(f"numeric_{number}", {"D10": number, "D16": number, "F10": number, "F16": number},
             {**report(600 + number, "matched", [1, 1], [1, 1]), "H5": 600 + number,
              "H10": "matched", "H16": "matched"})
    edit("logical_formula", {"F11": "=3>1", "F17": "=TRUE()"},
         {"B5": "OPEN", "H5": "OPEN", "E5": "open", "H11": "open", "H17": "open",
          "H10": "matched", "H16": "matched"})
    edit("numeric_formula", {"F11": "=300*2", "D16": "=4+4"}, expected["correct.xlsx"])
    edit("error", {"F10": "=NA()"}, {**invalid, "B5": "OPEN", "H5": 1200})
    edit("numeric_text", {"F16": "600"}, {**invalid, "B5": 1200, "H5": "OPEN"})
    edit("quantity", {"D10": 9, "D11": 7}, report(1200, "quantity mismatch", [1, 1], [1, 1]))
    edit("order_key", {"C16": "W3"}, report(1200, "unmatched", [0, 1], [0, 1]))
    edit("duplicate_order", {"B17": "Inlet", "C17": "W1"}, report(1200, "open"))
    edit("blank_key", {"C11": None}, report(1200, "open"))
    edit("blank_unit", {"E10": " "}, {"H16": "open", "H10": "open", "E5": "open"})
    edit("space_key", {"C10": "\u00a0", "C16": "\u00a0"}, report(1200, "open"))
    edit("space_unit", {"E10": "\u00a0", "E16": "\u00a0"}, invalid)
    for name, field, value in (("site", "B", "\u200b"), ("order", "C", "\u1680\u2028\u205f"),
                               ("unit", "E", "\u2003")):
        edit("format_" + name, {field + "10": value, field + "16": value},
             invalid if field == "E" else report(1200, "open"))
    edit("non_latin", {"B10": "入口", "B16": "入口"}, report(1200, "matched", [1, 1], [1, 1]))
    edit("different_space", {"C10": "W\u00a01", "C16": "W 1"},
         report(1200, "unmatched", [0, 1], [0, 1]))
    edit("blank_revision", {"OrderSourceRevision": None}, report(1200, "open", order="UNKNOWN"))
    edit("old_order", {"OrderSourceRevision": "O1"}, report(1200, "open", order="UNKNOWN"))
    edit("old_estimate", {"EstimateSourceRevision": "P0"},
         report("OPEN", "open", estimate="UNKNOWN"))
    edit("invalid", {"OrderInputState": "INVALID"}, report(1200, "open", order="UNKNOWN"))
    edit("absent", {"OrderInputState": "ABSENT"},
         {**report(1200, "open", order="ABSENT"), "H19": "Orders absent"})
    edit("unknown", {"EstimateInputState": "UNKNOWN"},
         {**report("OPEN", "open", estimate="UNKNOWN"), "H19": "Estimate unknown"})
    edit("restored", {"OrderSourceRevision": REFERENCE["order_revision"]},
         expected["correct.xlsx"], source="old_order")
    for column, result in (("B", report("OPEN", "open", estimate="UNKNOWN")),
                           ("C", report(1200, "open", order="UNKNOWN"))):
        for row in range(14, 26):
            trial = load_workbook(folder / "correct.xlsx")
            trial["Basis"][f"{column}{row}"] = "Different"
            name = f"context-{column}{row}.xlsx"
            trial.save(folder / name)
            expected[name] = result
    return expected


class RecalculateAssignments(unittest.TestCase):
    def test_build_preserves_an_existing_file(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "existing.xlsx"
            path.write_bytes(b"prior revision")
            result = subprocess.run([sys.executable, "-B", "-m", "instruments.work.orders", path],
                                    cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("already exists", result.stderr)
            self.assertEqual(path.read_bytes(), b"prior revision")

    def test_workbook(self):
        with TemporaryDirectory() as directory:
            folder = Path(directory)
            output = folder / "results"
            output.mkdir()
            expected = prepare_trials(folder)
            self.assertEqual(len(REFERENCE["cases"]), 11)
            raw = folder / "Gauges.xlsx"
            with ZipFile(raw) as package:
                self.assertNotIn("xl/vbaProject.bin", package.namelist())
            original = load_workbook(raw)
            check = original["Check"]
            for start, rows in [(10, REFERENCE["cases"]["swapped"]["estimate"]),
                                (16, REFERENCE["orders"])]:
                actual = check.iter_rows(start, start + 1, 2, 6, values_only=True)
                self.assertEqual([list(row) for row in actual], rows)
            self.assertEqual(cell(original, "EstimateSourceRevision").value, REFERENCE["estimate_basis"])
            self.assertEqual(cell(original, "OrderSourceRevision").value, REFERENCE["order_revision"])
            for key in expected[raw.name]:
                self.assertEqual(cell(original, key).data_type, "f", key)

            run = subprocess.run(
                ["libreoffice", f"-env:UserInstallation={(folder / 'profile').as_uri()}",
                 "--headless", "--convert-to", "xlsx", "--outdir", output,
                 *sorted(folder.glob("*.xlsx"))],
                capture_output=True, text=True, check=True, timeout=90)
            self.assertEqual({p.name for p in output.iterdir()}, expected.keys(), run.stdout + run.stderr)
            for name, values in expected.items():
                with self.subTest(workbook=name):
                    formulas = load_workbook(output / name)
                    calculated = load_workbook(output / name, data_only=True)
                    for key, value in values.items():
                        self.assertEqual(cell(formulas, key).data_type, "f", key)
                        result = cell(calculated, key)
                        self.assertEqual(result.data_type, "s" if isinstance(value, str) else "n", key)
                        self.assertEqual(result.value, value, key)


if __name__ == "__main__":
    unittest.main()
