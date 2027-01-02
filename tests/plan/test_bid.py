"""Drive the saved workbooks through their editable fields and daily overrides."""

from hashlib import sha256
from pathlib import Path
import posixpath
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree
from zipfile import ZipFile

from openpyxl import load_workbook
from openpyxl.worksheet.cell_range import MultiCellRange


ROOT = Path(__file__).resolve().parents[2]
GENERATOR = [sys.executable, "-B", "-m", "instruments.cost.bid"]


def calculate(root, folder, files):
    output = root / folder
    output.mkdir()
    result = subprocess.run([
        "libreoffice", f"-env:UserInstallation={(root / 'profile').as_uri()}", "--headless",
        "--convert-to", "xlsx", "--outdir", output, *files,
    ], check=True, capture_output=True, text=True, timeout=150)
    if {p.name for p in output.iterdir()} != {p.name for p in files}:
        raise AssertionError(result.stdout + result.stderr)
    return output


def change(book, edits):
    for position, value in edits.items():
        name, address = position.split("!")
        cell = book[name][address]
        # The blue daily inputs normally inherit the Plan defaults. The
        # override exercise deliberately replaces a link on a separate copy.
        daily = name == "Dispatch" and cell.column in (2, 3) and 10 <= cell.row <= 40
        if cell.data_type == "f" and not daily:
            raise AssertionError(f"Trial would replace a formula in {position}")
        cell.value = value


def depot():
    """One shared lift. Two crews can shorten the concurrent middle tasks by a day."""
    values = {}

    def row(sheet, r, cols, *items):
        values.update({f"{sheet}!{c}{r}": v for c, v in zip(cols, items, strict=True)})

    row("Basis", 6, "BCDEFG", "Depot", "Refit", "Workshop", "Brief A", 3, "current")
    row("Basis", 8, "C", "Two bays. One shared lift. Whole days.")
    for r, title in enumerate(("Brief", "Plan", "Roster", "Inspection", "Lift quote"), 11):
        row("Basis", r, "CDEFG", title, "A", "A", "Supplied", "current")
    row("Scope", 24, "B", "Q42")
    row("Plan", 6, "BC", 1, 1)
    row("Labour", 9, "C", "Crew rate card A. Review included at zero.")
    row("Labour", 10, "CGJ", "current", "current", "VALUE")
    row("Estimate", 23, "BDFHJ", "Q42", 625, "Continuous", 80, 25)
    for i, (key, area, item, first, other, kit) in enumerate((
        ("L*", "Shop", "Mobilise", None, None, 1),
        ("North", "Bay A", "Wire panel", "L*", None, 0),
        ("north", "Bay B", "Wire panel", "L*", None, 0),
        ("R?", "Shop", "Check both panels", "North", "north", 1),
        ("lift", "Shop", "Inspect", None, None, 1),
    )):
        r = 10 + i
        buy = i == 4
        columns = (key, area, "Purchase" if buy else "Labour", f"P{i}", 1 if buy else 8, "lot" if buy else "h")
        row("Scope", r, "BCDEFG", *columns)
        row("Scope", r, "KLMN", item, "Lead", "Refit", "Confirm " + item)
        row("Assignments", 14-i, "BCDEFG", *columns)
        row("Releases", r, "BCGIN", key, 1, item, "Plan A", "None")
        row("Plan", r, "BCDFGHIJ", key, first, other, 1, 0 if buy else 1, kit, i+1, "ABSENT")
        if not buy:
            row("Labour", 14+i, "BCDEFG", key, "item", 1, 8, 0, 0 if i == 3 else 50)
    return values


class CombinedCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        work = TemporaryDirectory()
        cls.addClassCleanup(work.cleanup)
        cls.root = Path(work.name)
        files = [cls.root / "Blank.xlsx", cls.root / "P1.xlsx"]
        for file, args in zip(files, ([], ["--example"])):
            subprocess.run([*GENERATOR, file, *args], cwd=ROOT, check=True)
        cls.saved = calculate(cls.root, "saved", files)

    def compare(self, path, checks):
        book = load_workbook(path, data_only=True)
        self.assertEqual(book.active.title, "Overview")
        for key, expected in checks.items():
            if "!" in key:
                tab, ref = key.split("!")
            else:
                (tab, ref), = book.defined_names[key].destinations
            with self.subTest(case=path.name, label=key):
                self.assertEqual(book[tab][ref].value, expected)
        errors = [(s.title, c.coordinate, c.value) for s in book for row in s for c in row if c.data_type == "e"]
        self.assertEqual(errors, [], path.name)

    def recalculate(self, source, trials):
        original = self.saved / source
        before = sha256(original.read_bytes()).hexdigest()
        files = {}
        for title, (edits, checks) in trials.items():
            path = self.root / f"{title}.xlsx"
            book = load_workbook(original)
            change(book, edits)
            book.save(path)
            files[path] = checks
        output = calculate(self.root, self._testMethodName, list(files))
        for path, checks in files.items():
            self.compare(output / path.name, checks)
        self.assertEqual(sha256(original.read_bytes()).hexdigest(), before)
        return output

    def test_new_files_only(self):
        target = self.saved / "P1.xlsx"
        before = target.read_bytes()
        for path in (target, target.with_suffix(".csv")):
            self.assertNotEqual(subprocess.run([*GENERATOR, path], cwd=ROOT, capture_output=True).returncode, 0)
        self.assertEqual(target.read_bytes(), before)
        self.assertFalse(target.with_suffix(".csv").exists())

    def test_access_bookings_and_hire(self):
        p1 = {"LogicFinish": 6, "BookedFinish": 7, "KitDays": 4, "KitIdle": 0, "HireCharge": 400,
              "LabourCost": 3000, "PurchaseCost": 1500, "TotalCost": 4900, "Overview!B6": 4900,
              "Overview!N6": 7, "Overview!K13": "S", "Overview!K14": "B", "Overview!L13": "B"}
        self.compare(self.saved / "P1.xlsx", p1)
        self.compare(self.saved / "Blank.xlsx", {"TotalCost": "OPEN", "BookingState": "UNKNOWN"})
        cut = {"Plan!D6": 4, "Plan!L10": 1, "Plan!L11": 2, "Plan!L12": 3, "Plan!L14": 4}
        delayed = {**cut, "Releases!C13": 14}
        no_kit = {**{f"Plan!H{r}": 0 for r in range(10, 17)}, "Estimate!F23": "ABSENT",
                  "Estimate!H23": None, "Estimate!J23": None}
        common = {"BookedFinish": 16, "KitDays": 4, "KitIdle": 9, "Plan!Q14": 4, "Overview!K14": "A",
                  "Overview!N6": 16, "Plan!P13": 14, "Releases!M13": "No", "PreHire": 4500}
        output = self.recalculate("P1.xlsx", {
            "extra_kit": ({"Plan!C6": 2}, p1),
            "on_time": ({"Releases!C13": 6}, {"BookedFinish": 8, "KitLast": 7, "HireCharge": 500,
                         "TotalCost": 5000, "Overview!Z6": "Within deadline"}),
            "late": ({"Releases!C13": 7}, {"BookedFinish": 9, "KitLast": 8, "HireCharge": 600,
                      "TotalCost": 5100, "Overview!Z6": "1 day late"}),
            "continuous": (delayed, {**common, "HireCharge": 1300, "TotalCost": 5800}),
            "alternate": ({**delayed, "Estimate!F23": "Return"}, {
                **common, "HireCharge": 550, "TotalCost": 5050, "Estimate!I28": "Conditional return"}),
            "unsplit": ({**delayed, "Scope!H14": None, "Scope!H15": None},
                        {**common, "TotalCost": 5800, "Estimate!J10": "UNKNOWN", "Estimate!J11": "UNKNOWN",
                         "Overview!H20": "Purchase split open. Check individual areas on Estimate."}),
            "revised": ({**cut, "Releases!C13": 15}, {"BookedFinish": 17, "HireCharge": 1400, "TotalCost": 5900}),
            "rate_only": ({"Labour!G14": 80}, {"BookedFinish": 7, "HireCharge": 400, "TotalCost": 4940}),
            "no_capacity": ({"Plan!C6": 0}, {"LogicFinish": 6, "BookingState": "UNKNOWN",
                            "PreHire": 4500, "HireCharge": "OPEN", "TotalCost": "OPEN"}),
            "invalid_override": ({"Dispatch!B15": -1}, {"LogicFinish": 6, "BookingState": "UNKNOWN",
                                "Dispatch!I15": "Unknown", "HireCharge": "OPEN", "TotalCost": "OPEN"}),
            "unused_limit": ({**no_kit, "Plan!C6": None}, {"BookedFinish": 7, "HireCharge": 0,
                              "TotalCost": 4500}),
            "invalid_default": ({**no_kit, "Plan!C6": -1}, {"LogicFinish": 6, "BookedFinish": "UNKNOWN",
                                 "PreHire": 4500, "HireCharge": "OPEN", "TotalCost": "OPEN"}),
            "blank_release": ({"Releases!M13": None}, {"Releases!D13": "UNKNOWN", "BookedFinish": "UNKNOWN",
                             "HireCharge": "OPEN", "TotalCost": "OPEN", "PreHire": 4500}),
            "internal_on_purchase": ({"Plan!G14": 1}, {"PurchaseCrewHours": 8,
                                    "BookingState": "VALUE", "TotalCost": "OPEN"}),
            "swap": ({"Assignments!E12": "W2", "Assignments!E13": "W1"}, {
                "Assignments!J12": 0, "Assignments!J13": 0, "Scope!J12": 0, "Scope!J13": 0,
                "Labour!I16": 600, "Labour!I17": 600, "WorkMatches": "UNKNOWN", "LabourCost": "OPEN"}),
            "stale": ({"Basis!G6": "stale"}, {"BookingState": "UNKNOWN", "TotalCost": "OPEN"}),
        })
        restored = load_workbook(output / "alternate.xlsx")
        self.assertIn("Supplier agreement required", load_workbook(
            output / "alternate.xlsx", data_only=True)["Overview"]["B3"].value)
        change(restored, {"Estimate!F23": "Continuous"})
        path = self.root / "restored.xlsx"
        restored.save(path)
        result = calculate(self.root, "recovery", [path])
        self.compare(result / path.name, {**common, "TotalCost": 5800})
        self.compare(output / "alternate.xlsx", {"TotalCost": 5050})
        self.compare(self.saved / "P1.xlsx", p1)

    def test_optional_source_lists_in_saved_files(self):
        # openpyxl 3.1.2 resets allowBlank on read. Inspect the workbook
        # delivered by Calc before a test edit can rewrite its validation.
        for path in (self.saved / "Blank.xlsx", self.saved / "P1.xlsx"):
            with self.subTest(file=path.name), ZipFile(path) as archive:
                workbook = ElementTree.fromstring(archive.read("xl/workbook.xml"))
                sheet = workbook.find(".//{*}sheet[@name='Plan']")
                rel = sheet.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                links = ElementTree.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
                target = links.find(f"{{*}}Relationship[@Id='{rel}']").get("Target")
                member = posixpath.normpath(posixpath.join("xl", target)).lstrip("/")
                plan = ElementTree.fromstring(archive.read(member))
                rules = plan.findall(".//{*}dataValidation")
                for col, rows, optional in (("F", range(32, 42), True), ("G", range(32, 42), True),
                                            ("J", range(10, 20), False)):
                    for row in rows:
                        cell = f"{col}{row}"
                        found = [r for r in rules if cell in MultiCellRange(r.get("sqref"))]
                        self.assertEqual(len(found), 1, cell)
                        self.assertEqual(found[0].get("type"), "list", cell)
                        self.assertIn(found[0].get("allowBlank", "0"),
                                      ("true", "1") if optional else ("false", "0"), cell)

    def test_same_duration_new_revision_and_recovery(self):
        # The drawings, access assumption and price stay the same throughout.
        source = {"Plan!B32": "IO", "Plan!C32": "Outlet installation note", "Plan!D32": "D2",
                  "Plan!E32": "D1", "Plan!F32": "Supplied", "Plan!G32": "current"}
        unchanged = {"Plan!F13": 1, "Plan!M13": 4, "Plan!O12": 3, "Plan!O14": 4,
                     "Plan!Q12": 3, "Plan!Q14": 4, "PreHire": 4500, "WorkMatches": "VALUE"}
        blocked = {**unchanged, "Plan!R13": "Check duration source", "Plan!O13": "UNKNOWN",
                   "Plan!O15": "UNKNOWN", "Plan!O16": "UNKNOWN", "BookedFinish": "UNKNOWN",
                   "HireCharge": "OPEN", "TotalCost": "OPEN", "Overview!Z6": "OPEN"}
        output = self.recalculate("P1.xlsx", {"old": (source, blocked)})
        book = load_workbook(output / "old.xlsx")
        change(book, {"Plan!E32": "D2"})
        path = self.root / "corrected.xlsx"
        book.save(path)
        saved = calculate(self.root, "checked", [path])
        self.compare(saved / path.name, {**unchanged, "CheckedDays_13": 1, "Plan!O13": 4,
                     "Plan!O15": 5, "LogicFinish": 6, "BookedFinish": 7, "HireCharge": 400, "TotalCost": 4900})
        self.compare(output / "old.xlsx", blocked)

    def test_unrelated_job_from_the_blank_copy(self):
        # With one crew both panels consume a day. With two, both fit on day 2.
        # The independent inspection still waits until the lift is free on day 2.
        inputs = depot()
        common = {"LogicFinish": 3, "LabourCost": 1200, "PurchaseCost": 625, "WorkMatches": "VALUE",
                  "Estimate!G13": 0, "Plan!Q14": 2, "Overview!H14": "K", "Estimate!J10": "UNKNOWN"}
        self.recalculate("Blank.xlsx", {
            "serial": (inputs, {**common, "BookedFinish": 4, "KitDays": 3, "KitIdle": 1,
                       "HireCharge": 320, "TotalCost": 2145, "Plan!P12": 3}),
            "parallel": ({**inputs, "Plan!B6": 2}, {**common, "BookedFinish": 3, "Plan!P12": 2,
                         "KitDays": 3, "KitIdle": 0, "HireCharge": 240, "TotalCost": 2065}),
            "gap": ({**inputs, "Estimate!F23": "Return"}, {**common, "BookedFinish": 4,
                    "HireCharge": 265, "TotalCost": 2090}),
            "unpriced": ({**inputs, "Labour!G15": None}, {"Labour!B5": 32, "Labour!C5": 800,
                         "PurchaseCost": 625, "BookedFinish": 4, "TotalCost": "OPEN"}),
            "wrong_portions": ({**inputs, "Assignments!E12": "P1", "Assignments!E13": "P2"},
                               {"WorkMatches": "UNKNOWN", "Assignments!J12": 0, "Assignments!J13": 0}),
            "loop": ({**inputs, "Plan!C10": "R?"}, {"Plan!R10": "Cycle in chain", "Plan!O14": 1,
                     "BookedFinish": "UNKNOWN", "PreHire": 1825, "HireCharge": "OPEN"}),
        })


if __name__ == "__main__":
    unittest.main()
