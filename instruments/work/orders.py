"""Create the editable two-site installation trial as a new Excel workbook."""

import argparse
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.page import PageMargins

from instruments.basis.labels import add_basis, nonblank_text


NAVY, TEAL, INK = "112C3C", "006D68", "203D4D"
PAPER, PALE, BLUE = "F5F8F9", "EAF3FF", "145999"
GREY, MINT, AMBER = "526B79", "DDF5EE", "FFF0D7"
WHITE = "FFFFFF"


def supplied_number(ref):
    # Calc counts logical values as numbers. Keep the input format General so it can distinguish them.
    return f"AND(ISNUMBER({ref}),NOT(ISLOGICAL({ref})))"


def count_matches(pairs):
    """Literal, case-sensitive matching in both directions, including wildcard characters."""
    tests = ",".join(f"--EXACT({cells},{key})" for cells, key in pairs)
    return f"SUMPRODUCT({tests})"


def complete_row(row):
    quantity, amount = supplied_number(f"D{row}"), supplied_number(f"F{row}")
    unit = nonblank_text(f"E{row}")
    return f"AND({quantity},{amount},{unit})"


def keys_ready():
    conditions = ['EXACT(EstimateState,"VALUE")', 'EXACT(OrderState,"VALUE")']
    for row in (10, 11, 16, 17):
        for col in "BC":
            conditions.append(nonblank_text(f"{col}{row}"))
    conditions.append("NOT(AND(EXACT(B16,B17),EXACT(C16,C17)))")
    return '=IFERROR(IF(AND(' + ",".join(conditions) + '),"READY","OPEN"),"OPEN")'


def comparison(row, first):
    keys = [(f"${c}${first}:${c}${first+1}", f"{c}{row}") for c in "BC"]
    count = f'=IFERROR(IF($E$19="READY",{count_matches(keys)},"OPEN"),"OPEN")'
    first_matches = f"AND(EXACT(B{row},B{first}),EXACT(C{row},C{first}))"

    def compare_with(other):
        return (f'IF(NOT({complete_row(other)}),"open",'
                f'IF(NOT(EXACT(E{row},E{other})),"unit mismatch",'
                f'IF(D{row}<>D{other},"quantity mismatch",'
                f'IF(F{row}<>F{other},"amount mismatch","matched"))))')

    result = (f'IF(G{row}="OPEN","open",IF(G{row}=0,"unmatched",IF(G{row}>1,"duplicate",'
              f'IF(NOT({complete_row(row)}),"open",'
              f'IF({first_matches},{compare_with(first)},{compare_with(first + 1)})))))')
    return count, f'=IFERROR({result},"open")'


def verdict():
    result = '"matched"'
    for issue in ("amount mismatch", "quantity mismatch", "unit mismatch", "unmatched", "open"):
        result = f'IF(COUNTIF(H10:H11,"{issue}")+COUNTIF(H16:H17,"{issue}")>0,"{issue}",{result})'
    for repeated, missing in ((16, 17), (17, 16)):
        result = (f'IF(AND(G{repeated}=2,G{missing}=0),'
                  f'"duplicate "&B{repeated}&", missing "&B{missing},{result})')
    return f'=IFERROR(IF(COUNT(G10:G11,G16:G17)<>4,"open",{result}),"open")'


def fill(color):
    return PatternFill("solid", fgColor=color)


def cell(sheet, address, text, bg=WHITE, fg=INK, size=11, bold=False, align="left"):
    if ":" in address:
        sheet.merge_cells(address)
    target = sheet[address.split(":")[0]]
    target.value = text
    target.fill = fill(bg)
    target.font = Font(name="Calibri", size=size, bold=bold, color=fg)
    target.alignment = Alignment(horizontal=align, vertical="center", indent=int(align != "center"))
    return target


def highlight(sheet, address, formula):
    sheet.conditional_formatting.add(address, FormulaRule(
        formula=[formula], fill=fill(MINT), font=Font(color=TEAL, bold=True)))


def table(sheet, first, title, revision, entries, other):
    cell(sheet, f"B{first-2}:H{first-2}", f'="{title}    /    "&{revision}', TEAL, WHITE, 11, True)
    labels = ("Site", "Order", "Quantity", "Unit", "USD", "Matches", "Finding")
    for col, label in zip("BCDEFGH", labels):
        cell(sheet, f"{col}{first-1}", label, "E3EBEF", INK, 10, True,
             "right" if col in "DF" else "center" if col == "G" else "left")
    for col in "DF":
        rule = DataValidation(type="custom", formula1=supplied_number(f"{col}{first}"),
                              allow_blank=True, showErrorMessage=True)
        rule.error = "Enter a number such as 0 or 600. Leave the cell empty if unknown."
        rule.add(f"{col}{first}:{col}{first+1}")
        sheet.add_data_validation(rule)
    for row, (site, order) in enumerate(entries, first):
        for col, value in zip("BCDEF", (site, order, 8, "h", 600)):
            field = cell(sheet, f"{col}{row}", value, PALE, BLUE, 12, True,
                         "right" if col in "DF" else "left")
            if col in "BC":
                field.number_format = "@"
        count, finding = comparison(row, other)
        cell(sheet, f"G{row}", count, WHITE, INK, 12, True, "center")
        cell(sheet, f"H{row}", finding, AMBER, "874611", 11, True)
        highlight(sheet, f"H{row}", f'H{row}="matched"')


def workbook():
    book = Workbook()
    book.properties.creator = "Chirality Project"
    book.properties.title = "Two gauges | Installation orders"
    sheet = book.active
    sheet.title = "Check"
    add_basis(book)
    sheet.sheet_view.showGridLines = False
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.sheet_properties.tabColor = TEAL
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.paperSize = sheet.PAPERSIZE_A4
    sheet.page_setup.fitToWidth = sheet.page_setup.fitToHeight = 1
    sheet.page_margins = PageMargins(left=.25, right=.25, top=.3, bottom=.3, header=.1, footer=.1)
    sheet.print_area = "A1:I25"
    for col, width in enumerate((3, 18, 16, 14, 12, 18, 15, 30, 3), 1):
        sheet.column_dimensions[get_column_letter(col)].width = width
    for r, height in enumerate((8, 34, 22, 20, 32, 6, 5, 23, 19, 24, 24, 5, 6, 23, 19,
                                24, 24, 8, 23, 26, 8, 21, 21, 21, 8), 1):
        sheet.row_dimensions[r].height = height
    cell(sheet, "B2:G2", "Two gauges   /   Installation orders", NAVY, WHITE, 18, True)
    cell(sheet, "H2", "01    /    CHECK", NAVY, "91E1D1", 11, True, "right")
    cell(sheet, "B3:H3", "Synthetic trial     ·     One installation per site. Edit blue cells. Paste values only to keep the input formats.",
         PAPER, GREY, 11)
    for section, label in (("B4:D4", "ESTIMATE   /   USD"), ("E4:G4", "ASSIGNMENTS"), ("H4", "ORDERS   /   USD")):
        cell(sheet, section, label, NAVY, WHITE, 10, True)
    for address, state, start in (("B5:D5", "EstimateState", 10), ("H5", "OrderState", 16)):
        amounts = f"F{start}:F{start+1}"
        valid = f'{supplied_number(f"F{start}")},{supplied_number(f"F{start+1}")}'
        formula = (f'=IFERROR(IF(AND(EXACT({state},"VALUE"),{valid}),'
                   f'SUM({amounts}),"OPEN"),"OPEN")')
        cell(sheet, address, formula, WHITE, INK, 16, True).number_format = '#,##0.00'
    cell(sheet, "E5:G5", verdict(), AMBER, "874611", 12, True)
    highlight(sheet, "E5:G5", 'E5="matched"')
    table(sheet, 10, "Estimate to orders", "EstimateRevision", (("Inlet", "W2"), ("Outlet", "W1")), 16)
    table(sheet, 16, "Orders to estimate", "OrderRevision", (("Inlet", "W1"), ("Outlet", "W2")), 10)
    cell(sheet, "B19:D19", "BOTH SETS OF KEYS", PAPER, GREY, 10, True)
    cell(sheet, "E19:G19", keys_ready(), AMBER, "874611", 11, True)
    highlight(sheet, "E19:G19", 'E19="READY"')
    cell(sheet, "H19",
         '=IF(EstimateState="ABSENT","Estimate absent",IF(OrderState="ABSENT","Orders absent",'
         'IF(EstimateState="UNKNOWN","Estimate unknown",IF(OrderState="UNKNOWN","Orders unknown",'
         '"See the Basis tab"))))', PAPER, GREY, 10)
    cell(sheet, "B20:H20",
         '=IF(E19="OPEN","Check the two sources on Basis and supply distinct order keys.",'
         'IF(E5="matched","Each site and order matches once in both directions. Quantities, units and amounts agree.",'
         'IF(E5="open","Enter numbers for quantities and amounts, and supply the units.",'
         '"Read both lists. A total can agree even when an order is missing or used twice.")))', PAPER, INK, 11)
    cell(sheet, "B22:H22", "TRY IT   /   Edit the estimate above", NAVY, WHITE, 10, True)
    cell(sheet, "B23:H23", "1     Change Inlet to W1 and Outlet to W2. Check that all four counts become 1.", PAPER)
    cell(sheet, "B24:H24", "2     Copy B10:F10 into B11:F11. Look for reverse counts of 2 and 0, then undo the copy.", PAPER)
    return book


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    path = parser.parse_args().destination
    if path.suffix.lower() != ".xlsx":
        parser.error("Choose a new .xlsx file")
    book = workbook()
    try:
        with path.open("xb") as output:
            book.save(output)
    except FileExistsError:
        parser.error("Destination already exists. Choose a new file.")
