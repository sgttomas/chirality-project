"""Check the scope and release rows before adding cost or scheduling."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from openpyxl import Workbook, load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from instruments.basis.case import add_case
from instruments.work.release import add_releases
from instruments.work.scope import add_scope


def sources():
    book = Workbook()
    book.remove(book.active)
    for add in (add_case, add_scope, add_releases):
        add(book, True)
    return book


class WorkEvidence(unittest.TestCase):
    def test_contributions_and_use(self):
        current = {"Scope!O12": "Matched", "Assignments!J12": 1, "Assignments!H14": 750,
                   "Assignments!H8": "VALUE", "Releases!D13": 4, "Releases!E13": "Forecast · Await receipt"}
        assigned = sources()["Assignments"]
        duplicate = {f"Assignments!{c}13": assigned[c+"12"].value for c in "BCDEFG"}
        # Layout and issue use different readings from the same supplier. The
        # second still needs certified dimensions when the preliminary one arrives.
        uses = {"Releases!F12": "Survey", "Releases!F13": "Survey",
                "Releases!G12": "Layout", "Releases!G13": "Issue",
                "Releases!H12": "Preliminary", "Releases!H13": "Certified",
                "Releases!I12": "Sketch A", "Releases!I13": "Request B",
                "Releases!N12": "Required", "Releases!N13": "Required",
                "Releases!J12": "No", "Releases!J13": "Yes",
                "Releases!K12": "Yes", "Releases!L12": "Yes", "Releases!M12": "Yes"}
        received = {**uses, "Releases!K13": "Yes", "Releases!I13": "Reading B"}
        suitable = {**received, "Releases!L13": "Yes"}
        released = {**suitable, "Releases!M13": "Yes"}
        cases = {
            "supported": ({}, current),
            "without_owner": ({"Scope!L12": "\u200b"}, {"Scope!I12": "UNKNOWN", "Releases!D12": "UNKNOWN",
                              "Releases!D13": 4, "Assignments!K12": "Check entry"}),
            "repeat": (duplicate, {"Scope!J12": 2, "Scope!O12": "Overlap", "Scope!O13": "Unassigned",
                                  "Assignments!H8": "UNKNOWN", "Assignments!E8": "VALUE"}),
            "different_unit": ({"Assignments!G13": "day"}, {"Scope!O13": "Quantity or unit",
                               "Assignments!K13": "Quantity or unit", "Assignments!B8": "UNKNOWN"}),
            "quantity": ({"Assignments!F13": 0}, {"Scope!O13": "Quantity or unit"}),
            "unagreed": ({"Assignments!B13": "Other"}, {"Scope!O13": "Unassigned",
                         "Assignments!K13": "Outside scope"}),
            "lowercase": ({"Assignments!B17": "Other", "Assignments!C17": "Shop",
                           "Assignments!D17": "labour", "Assignments!E17": "X9",
                           "Assignments!F17": 8, "Assignments!G17": "h"},
                          {"Assignments!H8": "UNKNOWN", "Assignments!B8": "UNKNOWN",
                           "Assignments!I17": "UNKNOWN", "Assignments!K17": "Outside scope"}),
            "orphan": ({"Assignments!D17": "purchase"}, {"Assignments!H8": "UNKNOWN"}),
            "revision": ({"Basis!E11": "P2"}, {"Scope!I12": "UNKNOWN", "Assignments!H8": "UNKNOWN",
                          "Releases!D12": "UNKNOWN", "Basis!H12": "VALUE"}),
            "stale_order": ({"Basis!G14": "stale"}, {"Assignments!H14": "UNKNOWN", "Releases!D13": 4}),
            "unsupported": ({"Basis!F12": "other"}, {"Releases!D12": "UNKNOWN", "Scope!I12": "VALUE"}),
            "observed": ({"Basis!F12": "Observed"}, current),
            "missing_version": ({"Basis!G8": None}, {"Basis!H6": "UNKNOWN", "Assignments!H8": "UNKNOWN"}),
            "conflicting": ({"Releases!N13": "None"}, {"Releases!D13": "UNKNOWN",
                             "Releases!E13": "Conflicting condition"}),
            "without_supplier": ({"Releases!F13": None}, {"Releases!D13": "UNKNOWN"}),
            "without_evidence": ({"Releases!I13": " "}, {"Releases!D13": "UNKNOWN"}),
            "promised": (uses, {"Releases!D12": 3, "Releases!D13": "UNKNOWN", "Releases!E13": "Await receipt"}),
            "received": (received, {"Releases!D12": 3, "Releases!E13": "Await adequacy", "Releases!D13": "UNKNOWN"}),
            "suitable": (suitable, {"Releases!E13": "Await permission", "Releases!D13": "UNKNOWN"}),
            "released": (released, {"Releases!D13": 4, "Releases!E13": "Evidence supplied"}),
            "unknown_promise": ({**released, "Releases!J13": "Unknown"}, {"Releases!D13": 4}),
            "withdrawn": ({**released, "Releases!L13": "No"}, {"Releases!D12": 3, "Releases!D13": "UNKNOWN"}),
            "restored": ({}, current),
        }
        for col, label in zip("JKLM", ("promise", "receipt", "adequacy", "permission")):
            for mode, base, value in (("Required", released, None), ("Forecast", {}, "yes")):
                cases[mode+col] = ({**base, f"Releases!{col}13": value}, {
                    "Releases!D13": "UNKNOWN", "Releases!D12": 3, "Releases!E13": f"Check {label} state"})
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for title, (edits, _) in cases.items():
                book = sources()
                for position, value in edits.items():
                    sheet, cell = position.split("!")
                    book[sheet][cell] = value
                book.save(root / f"{title}.xlsx")
            output = root / "out"
            subprocess.run(["libreoffice", f"-env:UserInstallation={(root / 'profile').as_uri()}",
                            "--headless", "--convert-to", "xlsx", "--outdir", output,
                            *sorted(root.glob("*.xlsx"))], capture_output=True, check=True, timeout=90)
            for title, (_, checks) in cases.items():
                result = load_workbook(output / f"{title}.xlsx", data_only=True)
                for position, answer in checks.items():
                    sheet, cell = position.split("!")
                    with self.subTest(case=title, cell=position):
                        self.assertEqual(result[sheet][cell].value, answer)


if __name__ == "__main__":
    unittest.main()
