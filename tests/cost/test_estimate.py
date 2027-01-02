"""Recalculate the cost sheets with real scope checks and controlled booking inputs."""

from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from openpyxl import load_workbook

from test_labour import calculate

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from instruments.basis.case import add_case
from instruments.basis.labels import name_cell
from instruments.cost.estimate import add_estimate
from instruments.cost.labour import workbook
from instruments.work.scope import add_scope


def trial_book(example):
    book = workbook(False)
    add_case(book, example)
    add_scope(book, example)
    # Hold dates constant when changing commercial terms. Scheduling is checked separately.
    bookings = book.create_sheet("Bookings")
    for row, (label, value) in enumerate((
        ("BookingState", "VALUE"), ("KitFirst", 3), ("KitLast", 6),
        ("KitDays", 4), ("KitIdle", 0), ("KitPeak", 1), ("PurchaseCrewHours", 0),
    ), 1):
        bookings.cell(row, 1, label)
        name_cell(book, label, bookings.cell(row, 2, value if example else None))
    add_estimate(book, example)
    return book


def cell(book, address):
    tab, sep, ref = address.partition("!")
    return book[tab][ref] if sep else book["Estimate"][address]


def change(source, target, edits):
    book = load_workbook(source)
    for address, value in edits.items():
        cell(book, address).value = value
    book.save(target)


def clear_rows(rows):
    return {f"{tab}!{col}{row}": None for row in rows for tab, cols in (
        ("Scope", "BCDEFGHKLMN"), ("Assignments", "BCDEFG")) for col in cols}


P1 = {"Labour!B5": 40, "Labour!C5": 3000, "Labour!F5": 4500, "B5": 3000, "D5": 1500,
      "F5": 4500, "H5": 400, "J5": 4900, "H14": 750, "H15": 750, "J10": 1950,
      "J11": 1950, "J16": 600, "E25": "VALUE", "G25": 1500, "G28": 4, "H28": 0}
UNALLOCATED = {**P1, "H14": "UNKNOWN", "H15": "UNKNOWN", "J10": "UNKNOWN", "J11": "UNKNOWN",
               "E25": "UNKNOWN", "G25": "UNKNOWN"}
PARTIAL = {**UNALLOCATED, "H14": 750, "J10": 1950, "G25": 750}
NO_ORDER = {**UNALLOCATED, "D5": "OPEN", "F5": "OPEN", "J5": "OPEN", "Labour!F5": "OPEN"}
NO_LABOUR = {"B5": "OPEN", "D5": 1500, "F5": "OPEN", "H5": 400, "J5": "OPEN"}
NO_HIRE = {"B5": 3000, "D5": 1500, "F5": 4500, "H5": "OPEN", "J5": "OPEN"}
DELAY = {"Bookings!B3": 15, "Bookings!B5": 9}
CONTINUOUS = {**P1, "B28": 3, "C28": 15, "D28": 4, "E28": 9, "G28": 13, "H5": 1300, "J5": 5800}
RETURN = {**CONTINUOUS, "G28": 4, "H28": 150, "H5": 550, "J5": 5050, "I28": "Conditional return"}


class Estimate(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name)
        self.example = self.folder / "example.xlsx"
        trial_book(True).save(self.example)

    def check(self, cases, output="saved"):
        expectations = {}
        for title, (edits, expected) in cases.items():
            path = self.folder / f"{title}.xlsx"
            change(self.example, path, edits)
            expectations[path] = expected
        saved = self.folder / output
        calculate(self.folder, list(expectations), saved)
        for path, expected in expectations.items():
            source = load_workbook(saved / path.name)
            values = load_workbook(saved / path.name, data_only=True)
            for address, answer in expected.items():
                with self.subTest(case=path.name, cell=address):
                    self.assertEqual(cell(source, address).data_type, "f")
                    result = cell(values, address)
                    self.assertEqual(result.value, answer)
                    self.assertEqual(result.data_type, "s" if isinstance(answer, str) else "n")
        return saved

    def test_basis_and_labour(self):
        blank = trial_book(False)
        for address in ("B23", "D23", "F23", "H23", "J23", "Labour!C9", "Labour!C10",
                        "Labour!G10", "Labour!J10", "Labour!B14", "Labour!G23"):
            self.assertIsNone(cell(blank, address).value)
        for address, name in zip(("B8", "C8", "F8", "I8"), ("CaseJob", "CaseLabel", "CaseSource", "CaseOwner")):
            self.assertEqual(blank["Labour"][address].value, "=" + name)
        for name in ("LabourCost", "PurchaseCost", "PreHire", "HireCharge", "TotalCost"):
            self.assertIn(name, blank.defined_names)
        blank.save(self.example)
        self.check({"blank": ({}, {"B5": "OPEN", "D5": "OPEN", "F5": "OPEN", "H5": "OPEN", "J5": "OPEN"})},
                   "starter")
        trial_book(True).save(self.example)
        self.check({
            "p1": ({}, {**P1, "Labour!B8": "Two gauges", "I16": "Priced", "B16": "HD"}),
            "job": ({"Basis!B6": "New job"}, {**P1, "Labour!B8": "New job"}),
            "stale": ({"Basis!G6": "stale"}, {"Labour!D10": "UNKNOWN", "B5": "OPEN",
                                             "D5": "OPEN", "H5": "OPEN", "J5": "OPEN"}),
            "reorder": ({"Labour!B14": "HD", "Labour!B18": "DI", "Labour!G18": 80},
                        {"G10": 640, "J10": 1990, "J16": 600, "B5": 3040, "J5": 4940}),
            "wildcard": ({"Labour!B14": "D*"}, {**NO_LABOUR, "I10": "Missing labour", "J10": "UNKNOWN"}),
            "literal": ({"Scope!B10": "D*", "Assignments!B10": "D*", "Labour!B14": "D*"}, P1),
            "distinct_areas": ({"Scope!C10": "inlet", "Assignments!C10": "inlet"},
                               {"J10": 600, "J12": 1350, "J11": 1950, "J5": 4900}),
            "wrong_case": ({"Labour!B14": "di"}, {**NO_LABOUR, "I10": "Missing labour"}),
            "duplicate": ({"Labour!B15": "DI"}, {**NO_LABOUR, "I10": "Duplicate labour", "I11": "Missing labour"}),
            "stale_demo": ({"Labour!B18": "Demo"}, {**NO_LABOUR, "Labour!C5": 3000, "I16": "Missing labour"}),
            "extra": ({"Labour!G23": 0}, {**NO_LABOUR, "Labour!C5": 3000}),
            "hours": ({"Labour!E14": 7}, {**NO_LABOUR, "I10": "Check hours / unit", "F10": 7}),
            "unit": ({"Scope!G10": "d", "Assignments!G10": "d"}, {**NO_LABOUR, "I10": "Check hours / unit"}),
            "allowance": ({"Labour!D14": 2, "Labour!E14": 3.5, "Labour!F14": 1}, P1),
            "unpriced": ({"Labour!G14": None}, {**NO_LABOUR, "F10": 8, "I10": "Check rate",
                                                "Labour!C5": 2400, "J10": "UNKNOWN", "J11": 1950}),
            "free": ({"Labour!G14": 0}, {"B5": 2400, "G10": 0, "J10": 1350, "J5": 4300}),
            "wrong_work": ({"Assignments!E12": "W2", "Assignments!E13": "W1"},
                           {**NO_LABOUR, "G12": "UNKNOWN", "G13": "UNKNOWN", "I12": "Unassigned"}),
            "unexpected_type": ({"Assignments!D17": "labour"}, {**NO_LABOUR, "Assignments!H8": "UNKNOWN"}),
            "stray_share": ({"Scope!H10": 500}, {**NO_LABOUR, "Scope!I10": "UNKNOWN"}),
        })

    def test_one_order(self):
        source = load_workbook(self.example)
        reorder = {f"Assignments!{c}{r}": source["Assignments"][f"{c}{29-r}"].value
                   for c in "BCDEFG" for r in (14, 15)}
        purchase_only = {**clear_rows((10, 11, 12, 13, 16)),
                         **{f"Labour!{c}{r}": None for r in range(14, 19) for c in "BCDEFG"}}
        self.check({
            "reorder": (reorder, P1),
            "reversed": ({"Assignments!E14": "T2", "Assignments!E15": "T1"},
                         {**UNALLOCATED, "I14": "Unassigned", "I15": "Unassigned"}),
            "repeated": ({"Assignments!E15": "T1"}, {**UNALLOCATED, "I15": "Unassigned"}),
            "duplicated": ({f"Assignments!{c}15": source["Assignments"][f"{c}14"].value for c in "BCDEFG"},
                           {**UNALLOCATED, "I14": "Overlap", "I15": "Unassigned"}),
            "bad_type": ({f"{tab}!D{r}": "purchase" for tab in ("Scope", "Assignments") for r in (14, 15)},
                         {"D5": "OPEN", "C25": 0, "J5": "OPEN", "Assignments!H8": "UNKNOWN"}),
            "wrong_class": ({"Assignments!D14": "Labour"},
                            {"H14": "UNKNOWN", "J10": "UNKNOWN", "H15": 750, "G25": 750}),
            "unassigned_excess": ({"Scope!H14": 1000, "Scope!H15": 600, "Assignments!E15": "T99"},
                                  {**UNALLOCATED, "Scope!B23": 1600}),
            "unassigned_short": ({"Scope!H15": 200, "Assignments!E15": "T99"}, UNALLOCATED),
            "negative_share": ({"Scope!H15": -25}, UNALLOCATED),
            "bad_share": ({"Scope!H15": "bad price"}, UNALLOCATED),
            "missing": ({f"Assignments!{c}15": None for c in "BCDEFG"}, {**PARTIAL, "I15": "Unassigned"}),
            "unsplit": ({"Scope!H14": None, "Scope!H15": None}, {**UNALLOCATED, "I14": "Check split"}),
            "partial": ({"Scope!H15": None}, PARTIAL),
            "excess": ({"Scope!H14": 1600, "Scope!H15": None}, UNALLOCATED),
            "unbalanced": ({"Scope!H15": 700}, UNALLOCATED),
            "new_split": ({"Scope!H15": 700, "Scope!H14": 800},
                          {**P1, "J10": 2000, "J11": 1900, "H14": 800, "H15": 700}),
            "stale_order": ({"Basis!G14": "stale"}, NO_ORDER),
            "wrong_order": ({"B23": "t"}, {**NO_ORDER, "H25": "Order key differs from Scope."}),
            "wrong_scope_order": ({"Scope!B24": "T*"}, NO_ORDER),
            "new_order": ({"B23": "T*", "Scope!B24": "T*"}, P1),
            "no_key": ({"B23": "\u200b"}, NO_ORDER),
            "no_amount": ({"D23": None}, NO_ORDER),
            "text": ({"D23": "1500"}, NO_ORDER),
            "logical": ({"D23": True}, NO_ORDER),
            "unknown": ({"Labour!J10": "UNKNOWN"}, NO_ORDER),
            "false_absence": ({"Labour!J10": "ABSENT", "B23": None, "D23": None}, NO_ORDER),
            "zero_order": ({"D23": 0, "Scope!H14": 0, "Scope!H15": 0},
                           {"D5": 0, "E25": "VALUE", "H14": 0, "J10": 1200, "J5": 3400}),
            "required_order": ({**clear_rows((14, 15)), "Labour!J10": "ABSENT", "B23": None, "D23": None},
                               {"D5": "OPEN", "F5": "OPEN"}),
            "no_order": ({**clear_rows((14, 15)), "Labour!J10": "ABSENT", "B23": None, "D23": None,
                          "Scope!B24": None},
                         {"D5": 0, "E25": "ABSENT", "G25": "ABSENT", "J10": 1200, "F5": 3000}),
            "only_order": (purchase_only, {"B5": 0, "D5": 1500, "F5": 1500, "J14": 750, "J15": 750}),
        })

    def test_confirmed_no_hire(self):
        none = {"F23": "ABSENT", "H23": None, "J23": None, "Bookings!B2": "ABSENT",
                "Bookings!B3": "ABSENT", "Bookings!B4": 0, "Bookings!B5": 0, "Bookings!B6": 0}
        cases = {"confirmed": (none, {**P1, "G28": 0, "H5": 0, "J5": 4500, "I28": "No hire"}),
                 "used": ({"F23": "ABSENT", "H23": None, "J23": None}, NO_HIRE)}
        for title, address, value in (
            ("rule", "F23", "absent"), ("rate", "H23", 0), ("fee", "J23", 0),
            ("terms", "Basis!G15", "missing"), ("booking", "Bookings!B1", "UNKNOWN"),
            ("first", "Bookings!B2", "absent"), ("last", "Bookings!B3", None),
            ("days", "Bookings!B4", None), ("idle", "Bookings!B5", "0"), ("peak", "Bookings!B6", False),
        ):
            cases[title] = ({**none, address: value}, NO_HIRE)
        self.check(cases)

    def test_booking_and_replay(self):
        saved = self.check({
            "day6": ({"Bookings!B3": 7, "Bookings!B5": 1}, {**P1, "G28": 5, "H5": 500, "J5": 5000}),
            "day7": ({"Bookings!B3": 8, "Bookings!B5": 2}, {**P1, "G28": 6, "H5": 600, "J5": 5100}),
            "day14": (DELAY, CONTINUOUS),
            "day15": ({"Bookings!B3": 16, "Bookings!B5": 10}, {**P1, "G28": 14, "H5": 1400, "J5": 5900}),
            "conditional": ({**DELAY, "F23": "Return"}, RETURN),
            "no_gap": ({"F23": "Return", "J23": None}, P1),
            "invalid_return": ({"F23": "Return", "J23": -50}, NO_HIRE),
            "no_fee": ({**DELAY, "F23": "Return", "J23": None}, NO_HIRE),
            "no_rule": ({"F23": None}, NO_HIRE),
            "no_rate": ({"H23": None}, NO_HIRE),
            "bad_rate": ({"H23": -1}, NO_HIRE),
            "old_terms": ({"Basis!E15": "old"}, NO_HIRE),
            "logic_only": ({"Bookings!B1": "UNKNOWN"}, {**NO_HIRE, "B28": "UNKNOWN", "I28": "Need checked bookings"}),
            "missing_day": ({"Bookings!B2": None}, NO_HIRE),
            "wrong_idle": ({"Bookings!B5": 1}, NO_HIRE),
            "partial_day": ({"Bookings!B4": 3.5, "Bookings!B5": 0.5}, NO_HIRE),
            "two_kits": ({"Bookings!B6": 2}, {**NO_HIRE, "I28": "Check terms for multiple kits"}),
        })
        self.example = saved / "conditional.xlsx"
        self.check({
            "reopened": ({}, RETURN),
            "restored": ({"F23": "Continuous"}, CONTINUOUS),
            "unsplit": ({"F23": "Continuous", "Scope!H14": None, "Scope!H15": None},
                        {**UNALLOCATED, "G28": 13, "H5": 1300, "J5": 5800}),
        }, "replay")


if __name__ == "__main__":
    unittest.main()
