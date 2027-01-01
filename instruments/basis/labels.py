"""Checked worksheet labels and evidence for the installation trial."""

import sys
import unicodedata

from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import absolute_coordinate, quote_sheetname
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation


NAVY, TEAL, MUTED = "112C3C", "006D68", "526B79"
PAPER, WHITE = "FBFAF6", "FFFFFF"
BLUE, INPUT = "145999", "EAF3FF"


def name_cell(wb, name, cell):
    address = f"{quote_sheetname(cell.parent.title)}!{absolute_coordinate(cell.coordinate)}"
    wb.defined_names.add(DefinedName(name, attr_text=address))


def define_blank_characters(book):
    """Share one array of Unicode separators, format characters and controls beyond CLEAN."""
    characters = (chr(code) for code in range(32, sys.maxunicode + 1))
    ignored = (c for c in characters if unicodedata.category(c) in {"Zs", "Zl", "Zp", "Cc", "Cf"})
    array = "{" + ",".join(f'"{c}"' for c in ignored) + "}"
    book.defined_names.add(DefinedName("BlankCharacters", attr_text=array))


def nonblank_text(ref):
    """Count ignored characters by the length each substitution removes. Keep literal keys intact."""
    text = f"CLEAN({ref})"
    removed = f'SUMPRODUCT(LEN({text})-LEN(SUBSTITUTE({text},BlankCharacters,"")))'
    return f"AND(ISTEXT({ref}),LEN({text})>{removed})"


def _dropdown(sheet, cells, choices):
    rule = DataValidation(type="list", formula1=f'"{choices}"', showErrorMessage=True)
    rule.error = "Select a value from the list."
    sheet.add_data_validation(rule)
    rule.add(cells)


def add_basis(wb):
    """Add the evidence sheet and expose the checked states and revisions."""
    define_blank_characters(wb)
    sheet = wb.create_sheet("Basis", 1)
    sheet.sheet_view.showGridLines = False
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.page_setup.orientation = "portrait"
    sheet.page_setup.paperSize = sheet.PAPERSIZE_A4
    sheet.page_setup.fitToWidth = sheet.page_setup.fitToHeight = 1
    sheet.print_options.horizontalCentered = True
    for col, width in zip("ABC", (23, 35, 35)):
        sheet.column_dimensions[col].width = width

    def put(address, text, color=NAVY, fill=PAPER, bold=False, size=11):
        cell = sheet[address]
        cell.value = text
        cell.font = Font(name="Calibri", size=size, color=color, bold=bold)
        cell.fill = PatternFill("solid", fgColor=fill)
        cell.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        return cell

    def band(row, text, color=MUTED, fill=PAPER, size=11):
        sheet.merge_cells(f"A{row}:C{row}")
        put(f"A{row}", text, color, fill, True, size)

    for row in range(1, 29):
        sheet.row_dimensions[row].height = 21
    sheet.row_dimensions[1].height = 36
    band(1, "02   /   Evidence", WHITE, NAVY, 18)
    band(2, "Two gauges    /    Try changing the order list to stale, then return to Check.")
    for row, heading in [(4, "Checked result"), (8, "Trial inputs"), (13, "Source context")]:
        for col, text in zip("ABC", (heading, "Proposed estimate", "Independent orders")):
            put(f"{col}{row}", text, WHITE, TEAL, True)
    for row, label in [(5, "State"), (6, "Revision"), (9, "Support"), (10, "Input state"),
                       (11, "Selected revision"), (12, "Required revision")]:
        put(f"A{row}", label, MUTED, bold=True)
    _dropdown(sheet, "B9:C9", "current,missing,stale,ambiguous")
    _dropdown(sheet, "B10:C10", "VALUE,UNKNOWN,ABSENT")

    context = [
        ("Job", "Two gauges", "Two gauges"),
        ("Case", "Installation trial", "Installation trial"),
        ("Selection", "Proposed lines", "Order list"),
        ("Meaning", "Planned installation", "Assigned installation"),
        ("Units", "h and USD", "h and USD"),
        ("Owner", "Estimator", "Order custodian"),
        ("Origin", "Supplied trial rows", "Supplied reference rows"),
        ("Location", "Check / Estimate", "Check / Orders"),
        ("Convention", "IF-07 v1", "IF-07 v1"),
        ("Method", "Literal site and order", "Literal site and order"),
        ("Refresh", "Fixed trial inputs", "Fixed trial inputs"),
        ("Recalculation", "Recalculate after edits", "Recalculate after edits"),
    ]
    for row, (label, estimate, order) in enumerate(context, 14):
        put(f"A{row}", label, MUTED, bold=True)
        put(f"B{row}", estimate, fill=WHITE)
        put(f"C{row}", order, fill=WHITE)

    for index, (col, prefix, revision) in enumerate(
        [("B", "Estimate", "P1"), ("C", "Order", "O2")], 1
    ):
        for row, suffix, value in [(9, "Support", "current"), (10, "InputState", "VALUE"),
                                   (11, "SourceRevision", revision)]:
            cell = put(f"{col}{row}", value, BLUE, INPUT, True)
            cell.number_format = "@"
            name_cell(wb, prefix + suffix, cell)
        put(f"{col}12", revision, MUTED)

        # Pin the trial context independently of the editable worksheet values.
        checks = [f'EXACT({col}9,"current")', f'EXACT({col}11,{col}12)',
                  f'EXACT({col}12,"{revision}")']
        checks.extend(f'EXACT({col}{row},"{fields[index]}")'
                      for row, fields in enumerate(context, 14))
        state = (f'=IFERROR(IF(AND({",".join(checks)}),'
                 f'IF(EXACT({col}10,"VALUE"),"VALUE",'
                 f'IF(EXACT({col}10,"ABSENT"),"ABSENT","UNKNOWN")),"UNKNOWN"),"UNKNOWN")')
        display = f'=IFERROR(IF(EXACT({col}5,"VALUE"),{col}11,"—"),"—")'
        name_cell(wb, prefix + "State", put(f"{col}5", state, TEAL, "E4F4EF", True, 13))
        name_cell(wb, prefix + "Revision", put(f"{col}6", display, NAVY, WHITE, True))

    sheet.conditional_formatting.add("B5:C5", FormulaRule(
        formula=['B5<>"VALUE"'], fill=PatternFill("solid", fgColor="FFEDC7"),
        font=Font(color="865100", bold=True)))
    band(27, "VALUE supports use. UNKNOWN leaves it open. ABSENT confirms no item.")
    band(28, "Support is a trial input. A saved answer alone cannot establish recalculation.")
    sheet.print_area = "A1:C28"
    return sheet
