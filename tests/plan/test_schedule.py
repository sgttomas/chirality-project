"""Recalculate plan cases on copies and inspect the saved Excel results and daily bookings."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from openpyxl import Workbook, load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from instruments.basis.case import add_case
from instruments.plan.schedule import add_schedule
from instruments.work.release import add_releases
from instruments.work.scope import add_scope


UNKNOWN = "UNKNOWN"
OPEN = {"BookedFinish": UNKNOWN, "BookingState": UNKNOWN, "KitFirst": UNKNOWN,
        "KitLast": UNKNOWN, "KitDays": UNKNOWN, "KitIdle": UNKNOWN, "KitPeak": UNKNOWN}
P1 = dict(zip(OPEN, (7, "VALUE", 3, 6, 4, 0, 1)))
CUT = {"D6": 4, "L10": 1, "L11": 2, "L12": 3, "L14": 4}


def workbook(example=True):
    book = Workbook()
    book.remove(book.active)
    for add in (add_case, add_scope, add_releases, add_schedule):
        add(book, example)
    return book


def cell(book, address):
    if address in book.defined_names:
        (tab, ref), = book.defined_names[address].destinations
    elif "!" in address:
        tab, ref = address.split("!")
    else:
        tab, ref = "Plan", address
    return book[tab][ref]


def _clear(first, last):
    return {tab + col + str(row): None
            for row in range(first, last + 1)
            for tab, cols in (("", "BCDEFGHIJKL"), ("Scope!", "BCDEFGHKLMN"),
                              ("Releases!", "BCFGHIJKLMN"))
            for col in cols}


def _swap(book, tab, cols, a, b):
    return {f"{tab}!{col}{to}": book[tab][f"{col}{source}"].value
            for col in cols for source, to in ((a, b), (b, a))}


def _full_chain(book):
    """Populate all ten rows in reverse precedence order with unrelated keys."""
    entries = {}
    for r in range(10, 20):
        for tab, cols in (("Scope", "BCDEFGHKLMN"), ("Releases", "BCFGHIJKLMN"), ("Plan", "BCDEFGHIJKL")):
            for col in cols:
                entries[f"{tab}!{col}{r}"] = book[tab][col+"10"].value
            entries[f"{tab}!B{r}"] = f"Task {r}"
        entries[f"Plan!C{r}"] = f"Task {r+1}" if r < 19 else None
        entries[f"Plan!I{r}"] = 2 * r
        entries[f"Scope!E{r}"] = f"Portion {r}"
    return entries


def trials(folder):
    book = workbook()
    expected = {}

    def case(name, edits, checks):
        prior = {key: cell(book, key).value for key in edits}
        for key, value in edits.items():
            cell(book, key).value = value
        book.save(folder / (name + ".xlsx"))
        expected[name] = checks
        for key, value in prior.items():
            cell(book, key).value = value

    case("p1", {}, {**P1, "LogicFinish": 6, "N13": 4, "P13": 5, "Q13": 5,
                    "R13": "Wait · Sequence", "S13": "ABSENT", "Dispatch!R13": "Kit",
                    "Dispatch!Q13": 2, "Dispatch!O13": 1, "Dispatch!H13": "Order",
                    "T13": "Forecast · Await receipt", "N6": 0})
    case("inlet_late", {"Releases!C12": 5}, {"LogicFinish": 7, "N12": 5, "N13": 4})
    for state, start, expected_start in (("UNKNOWN", None, UNKNOWN), ("VALUE", None, UNKNOWN),
                                         ("VALUE", 4, 4), ("VALUE", 5, 5)):
        case(f"reported_{state}_{start}", {"J13": state, "K13": start},
             {**P1, "N13": 4, "P13": 5, "S13": expected_start})

    for name, edits, cause in (
        ("missing_release", {"Releases!C13": None}, "Check release"),
        ("await_entry", {"Releases!N13": "Required"}, "Check release"),
        ("duplicate_release", {"Releases!B17": "IO"}, "Check release"),
        ("bad_duration", {"F13": 1.5}, "Check duration"),
        ("missing_duration", {"F13": None}, "Check duration"),
        ("logical_duration", {"F13": "=TRUE()"}, "Check duration"),
        ("unknown_key", {"C13": "do"}, "Missing predecessor"),
        ("wildcard", {"C13": "D*"}, "Missing predecessor"),
        ("blank_key", {"C13": "\u200b"}, "Missing predecessor"),
        ("cycle", {"D13": "TO"}, "Cycle in chain"),
    ):
        case(name, edits, {**OPEN, "LogicFinish": UNKNOWN, "R13": cause, "N13": UNKNOWN,
                           "O15": UNKNOWN, "O16": UNKNOWN, "O12": 3, "O14": 4})
    case("sequence_cycle", {"E13": "TO"}, {**OPEN, "LogicFinish": 6, "R13": "Sequence cycle"})
    case("missing_order", {"E13": "Q"}, {**OPEN, "LogicFinish": 6, "R13": "Missing sequence"})
    case("stale_network", {"Basis!E12": "old"}, {**OPEN, "LogicFinish": UNKNOWN})
    duration = dict(zip(("B32", "C32", "D32", "E32", "F32", "G32"),
                        ("IO", "Outlet work sheet", "D2", "D2", "Supplied", "current")))
    blocked = {**OPEN, "LogicFinish": UNKNOWN, "F13": 1, "M13": 4, "CheckedDays_13": UNKNOWN,
               "R13": "Check duration source", "N13": UNKNOWN, "O13": UNKNOWN, "O15": UNKNOWN,
               "O16": UNKNOWN, "Q13": UNKNOWN, "Q15": UNKNOWN, "Q16": UNKNOWN,
               "O12": 3, "O14": 4, "Q12": 3, "Q14": 4, "Basis!H12": "VALUE"}
    for tag, field, value in (
        ("source", "C32", "\u200b"), ("required", "D32", None), ("revision", "E32", "d2"),
        ("origin", "F32", "other"), ("stale", "G32", "stale"), ("missing", "G32", "missing"),
        ("ambiguous", "G32", "ambiguous"),
    ):
        case("duration_" + tag, {**duration, field: value}, {**blocked, "H32": "Check source"})
    case("partial_source", {"B32": "IO"}, blocked)
    case("broken_source", {**duration, "C32": "=1/0"}, {**blocked, "H32": "Check source"})
    case("duplicate_source", {**duration, "B33": "IO"}, {**blocked, "H32": "Duplicate source"})
    for label, key in (("blank", None), ("typo", "io"), ("wild", "I*")):
        case("source_key_" + label, {**duration, "B32": key},
             {**OPEN, "H32": "Check activity", "LogicFinish": UNKNOWN, "O13": UNKNOWN})
    # Reorder only the activity inputs. The source stays put and follows IO.
    moved = _swap(book, "Plan", "BCDEFGHIJKL", 12, 13)
    case("moved_duration", {**moved, **duration, "G32": "stale"}, {**OPEN, "B12": "IO", "B13": "II",
         "R12": "Check duration source", "O12": UNKNOWN, "O13": 3, "O14": 4, "O15": UNKNOWN, "O16": UNKNOWN})
    case("moved_source", {**{c[0]+"41": v for c, v in duration.items()}, "E41": "D1"}, blocked)
    case("supplier_source", {**duration, "B32": "TO", "E32": "D1"},
         {**OPEN, "O14": 4, "R15": "Check duration source", "Dispatch!I54": "Check duration source"})
    case("global_stale", {**duration, "Basis!G12": "stale"}, {**OPEN, "O12": UNKNOWN, "O13": UNKNOWN})
    case("duration_restored", duration, {**P1, "CheckedDays_13": 1, "O13": 4, "O15": 5, "O16": 6})
    case("stale_capacity", {"Basis!G13": "stale"}, {**OPEN, "LogicFinish": 6})
    case("missing_terminal", {col+"16": None for col in "BCDEFGHIJKL"},
         {**OPEN, "LogicFinish": UNKNOWN, "O6": UNKNOWN, "Logic!M16": "Check HD"})
    case("extra_work", {"B17": "Other", "F17": 1, "G17": 0, "H17": 1, "I17": 8},
         {**OPEN, "LogicFinish": UNKNOWN, "R17": "Check scope"})
    case("duplicate_key", {"B16": "II"}, {**OPEN, "R12": "Duplicate key", "R16": "Duplicate key"})
    case("row_order", {**_swap(book, "Plan", "BCDEFGHIJKL", 10, 13),
                       **_swap(book, "Releases", "BCFGHIJKLMN", 12, 13),
                       **_swap(book, "Scope", "BCDEFGHKLMN", 13, 16)},
         {**P1, "M10": 4, "P10": 5, "M12": 3, "P12": 3, "P13": 1, "LogicFinish": 6})
    case("full", _full_chain(book), {"LogicFinish": 10, "BookedFinish": 10, "P10": 10, "P19": 1})
    case("short_hours", {"Scope!F12": 9}, {**OPEN, "R12": "Check crew hours"})
    case("enough_hours", {"Scope!F12": 16, "G12": 2, "B6": 2}, {**P1, "Dispatch!N12": 2})
    case("wrong_unit", {"Scope!G12": "days"}, {**OPEN, "R12": "Check crew hours"})

    case("no_kit", {"C6": 0}, {**OPEN, "LogicFinish": 6, "R12": "Unserved by 31 · Kit",
                               "Dispatch!F12": "Kit", "Q11": 2, "Q16": UNKNOWN})
    case("unknown_kit", {"C6": None}, {**OPEN, "LogicFinish": 6, "R12": "Capacity unknown", "Q11": 2})
    case("no_people", {"B6": 0}, {**OPEN, "LogicFinish": 6, "R10": "Unserved by 31 · Crew"})
    case("missing_limit", {"Dispatch!C14": None}, {**OPEN, "Q14": 4, "R13": "Capacity unknown"})
    case("timed_limit", {"Dispatch!C14": 0}, {**P1, "KitIdle": 1, "KitLast": 7, "P13": 6,
                                               "BookedFinish": 8, "Dispatch!H14": "Kit"})
    case("wrong_limit", {"C6": True}, {**OPEN, "R12": "Capacity unknown"})
    for name, addr, value in (("crew", "B15", -1), ("kit", "C10", -5),
                              ("after", "C16", -1), ("text", "B17", "bad"), ("fraction", "B15", 1.5)):
        day = addr[1:]
        case("override_" + name, {"Dispatch!" + addr: value},
             {**OPEN, "LogicFinish": 6, "Dispatch!S" + day: UNKNOWN, "Dispatch!R" + day: "Check capacity"})
    case("unused_blank", {"Dispatch!B15": None, "Dispatch!C10": None}, P1)
    case("bad_link", {"I10": 0}, {**OPEN, "R10": "Check priority", "R11": "Check predecessor"})
    case("cut_reason", CUT, {**P1, "R13": "Wait · Sequence"})
    case("missing_demand", {"H13": None}, {**OPEN, "R13": "Check demand"})
    case("tie", {"I13": 4}, {**OPEN, "LogicFinish": 6, "R13": "Priority tied"})
    case("both", {"E13": None, "G14": 1}, {**P1, "Dispatch!H13": "Both", "Dispatch!R13": "Crew and kit"})
    case("interleaved", {"E13": None}, {**P1, "P13": 5, "P14": 4, "Dispatch!H13": "Kit"})
    case("outlet_first", {"E13": None, "I14": 8}, {**P1, "P12": 3, "P13": 4, "P15": 5, "P14": 6,
                                                   "R14": "Wait · Kit"})
    case("two_kits", {"C6": 2}, {**P1, "P13": 5, "R13": "Wait · Sequence", "Dispatch!R13": None})
    case("two_in_use", {"C6": 2, "E13": None}, {**P1, "KitPeak": 2, "KitDays": 3, "KitLast": 5,
                                               "BookedFinish": 6, "P13": 4, "P14": 4, "Dispatch!O13": 2})
    case("cut_conflict", {**CUT, "L12": 4}, {**OPEN, "Dispatch!R13": "Check actuals"})
    case("frozen", {**CUT, "E13": None, "I14": 8}, {**P1, "P14": 4, "P13": 5,
                                                    "Dispatch!J13": "Actual"})
    for access, start, test, finish, idle, late in (
        (5, 5, 6, 7, 0, 0), (6, 6, 7, 8, 1, 0), (7, 7, 8, 9, 2, 1),
        (14, 14, 15, 16, 9, 8), (15, 15, 16, 17, 10, 9), (29, 29, 30, 31, 24, 23),
    ):
        case(f"day_{access}", {**CUT, "Releases!C13": access},
             {**P1, "P13": start, "P15": test, "BookedFinish": finish, "N6": late, "KitIdle": idle,
              "KitLast": test, "P12": 3, "P14": 4, "Dispatch!G13": "Actual", "Q16": finish})
    case("outside", {"Releases!C13": 30}, {**OPEN, "LogicFinish": 32, "Q15": 31, "Q16": UNKNOWN})
    case("duration", {"F13": 2, "Dispatch!C15": 0},
         {**P1, "LogicFinish": 7, "KitDays": 5, "KitIdle": 1, "KitLast": 8, "BookedFinish": 9,
          "P13": 5, "Q13": 7, "Dispatch!H15": "Kit", "R13": "Wait · Kit"})
    case("pause", {"F12": 2, "Dispatch!C13": 0},
         {"LogicFinish": 6, "P12": 3, "Q12": 5, "R12": "Wait · Kit", "KitIdle": 1})

    independent = {**_clear(12, 19), "C11": None}
    supplier_only = {**_clear(10, 13), **_clear(15, 19), "C14": None}
    for resource, col, inputs, finish in (("kit", "C", independent, 2), ("crew", "B", supplier_only, 1)):
        for tag, limit in (("blank", None), ("unknown", "UNKNOWN"), ("zero", 0)):
            case(f"unused_{resource}_{tag}", {**inputs, col+"6": limit},
                 {"BookingState": "VALUE", "BookedFinish": finish, "Dispatch!S10": "VALUE"})
        for tag, limit in (("negative", -1), ("text", "bad"), ("fraction", 1.5), ("logical", True)):
            case(f"bad_{resource}_{tag}", {**inputs, col+"6": limit},
                 {**OPEN, "LogicFinish": 1, "Dispatch!"+col+"10": "Check limit",
                  "Dispatch!S10": UNKNOWN, "Dispatch!R10": "Check capacity"})
    for name, changes, days in (("one_crew", {}, (1, 2)), ("reverse", {"I11": 1, "I10": 2}, (2, 1)),
                                ("two_crews", {"B6": 2}, (1, 1)),
                                ("ordered", {"B6": 2, "E11": "DI"}, (1, 2))):
        case(name, {**independent, **changes},
             {"P10": days[0], "P11": days[1], "BookedFinish": max(days), "LogicFinish": 1,
              "BookingState": "VALUE", "KitDays": 0, "KitFirst": "ABSENT", "KitPeak": 0})
    case("restored", {}, {**P1, "LogicFinish": 6})
    workbook(False).save(folder / "blank.xlsx")
    expected["blank"] = {**OPEN, "LogicFinish": UNKNOWN}
    return expected


class TestSchedule(unittest.TestCase):
    def test_recalculate(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            output = root / "out"
            output.mkdir()
            expected = trials(root)
            run = subprocess.run([
                "libreoffice", f"-env:UserInstallation={(root / 'profile').as_uri()}",
                "--headless", "--convert-to", "xlsx", "--outdir", output,
                *sorted(root.glob("*.xlsx")),
            ], capture_output=True, text=True, check=True, timeout=120)
            self.assertEqual({p.stem for p in output.glob("*.xlsx")}, expected.keys(), run.stdout + run.stderr)
            for name, checks in expected.items():
                with self.subTest(name=name):
                    path = output / (name + ".xlsx")
                    book = load_workbook(path, data_only=True)
                    for address, want in checks.items():
                        self.assertEqual(cell(book, address).value, want, address)
                    for sheet in ("Plan", "Logic", "Dispatch"):
                        errors = [(c.coordinate, c.value) for r in book[sheet] for c in r if c.data_type == "e"]
                        injected = [("C32", "#DIV/0!")] if name == "broken_source" and sheet == "Plan" else []
                        self.assertEqual(errors, injected, sheet)
                    if name in ("p1", "interleaved", "outlet_first", "two_kits"):
                        self.assertEqual([book["Dispatch"][f"O{r}"].value for r in range(12, 16)], [1]*4)
                    if name == "p1":
                        formulas = load_workbook(path)
                        for key in (*P1, "LogicFinish", "N13", "Dispatch!H13"):
                            self.assertEqual(cell(formulas, key).data_type, "f", key)


if __name__ == "__main__":
    unittest.main()
