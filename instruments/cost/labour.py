"""Create a new, editable Excel workbook for a first direct labour estimate."""

import argparse
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.page import PageMargins

from instruments.basis.effort import bind_basis, inputs, number
from instruments.basis.labels import BLUE, INPUT, MUTED, NAVY, TEAL, WHITE, name_cell


ROWS = range(14, 24)
PALE, MINT, AMBER = "F5F8F9", "DDF5EE", "FFF0D7"
EDGE = Side(style="thin", color="D1E1EF")


def put(sheet, address, value, bg=WHITE, fg=NAVY, size=11, bold=False, align="left"):
    start, _, end = address.partition(":")
    if end and start != end:
        sheet.merge_cells(address)
    cell = sheet[start]
    cell.value = value
    cell.fill = PatternFill("solid", fgColor=bg)
    cell.font = Font(name="Calibri", size=size, bold=bold, color=fg)
    cell.alignment = Alignment(horizontal=align, vertical="center", indent=int(align != "center"),
                               wrap_text=cell.column_letter == "B" and cell.row in ROWS)
    return cell


def field(sheet, address, value=None, numeric=False):
    cell = put(sheet, address, value, INPUT, BLUE, 11, True, "right" if numeric else "left")
    cell.border = Border(bottom=EDGE, right=EDGE)
    if not numeric:
        cell.number_format = "@"


def basis(sheet, example):
    for address, title in (("B7", "Job"), ("C7:E7", "Case"), ("F7:H7", "Source and revision"),
                           ("I7:J7", "Prepared by")):
        put(sheet, address, title, TEAL, WHITE, 10, True)
    for address, title in (("B9", "Basis and exclusions"), ("B10", "Effort source"),
                           ("F10", "Rate source"), ("I10", "Purchases")):
        put(sheet, address, title, PALE, MUTED, 10, True)
    for address, sample in (
        ("B8", "Two gauges"), ("C8:E8", "Inlet design only"), ("F8:H8", "Brief.md · G1"),
        ("I8:J8", "Proposal team"),
        ("C9:J9", "Assume the standard detail fits. Excludes Outlet, installation, tests and demonstration."),
        ("C10", "current"), ("G10", "current"), ("J10", "ABSENT"),
    ):
        field(sheet, address, sample if example else None)
    for address in ("D10:E10", "H10"):
        put(sheet, address, None, PALE, MUTED, 10, True, "center")
    bind_basis(sheet, ROWS)


def lines(sheet, example):
    put(sheet, "B12:G12", "01    /    Work and assumptions", TEAL, WHITE, 11, True)
    put(sheet, "H12:J12", "02    /    Calculated labour", NAVY, WHITE, 11, True)
    headers = ("Scope description", "Unit", "Quantity", "h / unit", "Extra h", "USD / h",
               "Hours", "Cost · USD", "Line check")
    for col, title in zip("BCDEFGHIJ", headers):
        put(sheet, f"{col}13", title, "E3EBEF", NAVY, 10, True, "right" if col in "DEFGHI" else "left")
    for row in ROWS:
        values = (None,) * 6
        if example and row == ROWS.start:
            values = ("Design the Inlet gauge", "gauge", 1, 8, 0, 75)
        for col, value in zip("BCDEFG", values):
            field(sheet, f"{col}{row}", value, col in "DEFG")
        check, quantity, hours, allowance, rate = inputs(sheet, row)
        empty = f"COUNTA(B{row}:G{row})=0"
        effort = (f'=IF({empty},"",IFERROR(IF({check}="VALUE",'
                  f'{quantity}*{hours}+{allowance},"UNKNOWN"),"UNKNOWN"))')
        cost = (f'=IF({empty},"",IFERROR(IF(AND(ISNUMBER(LineHours_{row}),'
                f'RateState="VALUE",{number(rate)}),LineHours_{row}*{rate},"UNKNOWN"),"UNKNOWN"))')
        finding = (f'=IF({empty},"",IF(OR(ISBLANK(H{row}),ISBLANK(I{row})),"Restore formula",'
                   f'IF(ISNUMBER(I{row}),"Priced",IF(ISNUMBER(H{row}),'
                   f'IF(RateState="VALUE","Check rate","Check rate source"),{check}))))')
        stripe = PALE if row % 2 == 0 else WHITE
        for col, label, formula, fmt in (("H", "LineHours", effort, "#,##0.00##"),
                                         ("I", "LineCost", cost, "#,##0.00####")):
            cell = put(sheet, f"{col}{row}", formula, stripe, NAVY, 11, True, "right")
            cell.number_format = fmt
            name_cell(sheet.parent, f"{label}_{row}", cell)
        put(sheet, f"J{row}", finding, WHITE, TEAL, 10, True)
    sheet.conditional_formatting.add("J14:J23", FormulaRule(
        formula=['AND(J14<>"",J14<>"Priced")'], fill=PatternFill("solid", fgColor=AMBER),
        font=Font(color="874611", bold=True)))


def summary(sheet):
    entered = ",".join(f"--(COUNTA(B{row}:G{row})>0)" for row in ROWS)
    # A number pasted into an unused row cannot complete a different, unpriced line.
    hours = "--ISTEXT(B14:B23),--ISNUMBER(H14:H23)"
    costs = f"{hours},--ISNUMBER(I14:I23)"
    priced = f"SUMPRODUCT({costs})"
    open_lines = f"(SUM({entered})-{priced})"
    cards = (
        ("B", "Supported hours", "SupportedHours",
         f'=IF(SUMPRODUCT({hours}),SUMPRODUCT({hours},H14:H23),"—")'),
        ("C:E", "Priced labour   /   USD", "PricedLabour",
         f'=IF({priced},ROUND(SUMPRODUCT({costs},I14:I23),2),"—")'),
        ("F:H", "Listed scope   /   USD", "ScopeCost",
         f'=IFERROR(IF(AND(ISNUMBER(PricedLabour),{open_lines}=0,'
         'EXACT(PurchaseState,"ABSENT")),PricedLabour,"OPEN"),"OPEN")'),
        ("I:J", "Labour lines", "Coverage",
         f'=IF(COUNTA(B14:G23)=0,"No lines entered",{priced}&" priced   /   "&'
         f'{open_lines}&" open")'),
    )
    for cols, title, label, formula in cards:
        start, end = cols[0], cols[-1]
        put(sheet, f"{start}4:{end}4", title, NAVY, WHITE, 10, True)
        cell = put(sheet, f"{start}5:{end}5", formula, MINT, TEAL,
                   13 if label == "Coverage" else 16, True)
        cell.number_format = "#,##0.00##" if label == "SupportedHours" else "#,##0.00"
        name_cell(sheet.parent, label, cell)
    sheet.conditional_formatting.add("F5:H5", FormulaRule(
        formula=['$F$5="OPEN"'], fill=PatternFill("solid", fgColor=AMBER), font=Font(color="874611")))


def sample_title(sheet):
    """Flag a changed selection even when its hours and cost still agree."""
    original = ("B8", "C8", "F8", "I8", "C9", "C10", "G10", "J10", "B14", "C14")
    checks = [f'EXACT({ref},"{sheet[ref].value}")' for ref in original]
    checks += [f'{ref}={sheet[ref].value}' for ref in ("D14", "E14", "F14", "G14")]
    return (f'=IF(IFERROR(AND({",".join(checks)},COUNTA(D14:G23)=4,COUNTA(B15:C23)=0,'
            'SupportedHours=8,ScopeCost=600),FALSE()),"FICTIONAL EXAMPLE","EDITED EXAMPLE   /   RECHECK BASIS")')


def workbook(example=False):
    """Return the blank starter or a fictional case, ready for spreadsheet recalculation."""
    book = Workbook()
    book.properties.creator = "Chirality Project"
    book.properties.title = "Direct labour estimate"
    sheet = book.active
    sheet.title = "Labour"
    sheet.sheet_view.showGridLines = False
    sheet.sheet_view.zoomScale = 85
    sheet.sheet_properties.tabColor = TEAL
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.paperSize = sheet.PAPERSIZE_A4
    sheet.page_setup.fitToWidth = sheet.page_setup.fitToHeight = 1
    sheet.page_margins = PageMargins(left=.25, right=.25, top=.3, bottom=.3, header=.1, footer=.1)
    sheet.print_options.horizontalCentered = True
    sheet.print_area = "A1:K31"
    for col, width in zip("ABCDEFGHIJK", (2, 32, 14, 12, 12, 15, 14, 15, 18, 24, 2)):
        sheet.column_dimensions[col].width = width
    for row in range(1, 32):
        sheet.row_dimensions[row].height = 28 if row in ROWS else 21
    for row, height in ((1, 7), (2, 36), (5, 33), (6, 7), (8, 25), (11, 7), (24, 7), (31, 7)):
        sheet.row_dimensions[row].height = height

    put(sheet, "B2:G2", "Direct labour estimate", NAVY, WHITE, 18, True)
    put(sheet, "B3:J3", "Edit blue cells. Paste values only. Enter 0 for no allowance. Leave unknown numbers blank.",
        PALE, MUTED)
    basis(sheet, example)
    lines(sheet, example)
    summary(sheet)
    title = sample_title(sheet) if example else "EARLY PROPOSAL"
    put(sheet, "H2:J2", title, NAVY, "91E1D1", 11, True, "right")
    put(sheet, "B25:H25", "Calculation and reuse    /    Direct labour v1", NAVY, WHITE, 10, True)
    put(sheet, "I25:J25", "IF-07 v1", NAVY, WHITE, 10, True, "right")
    notes = (
        "Complete the job details. Select current for each source you have checked. A missing or stale rate leaves hours available.",
        "Hours = quantity × hours per unit + extra hours for the line. ROUND applies once to the USD subtotal. Half cents round up.",
        "Priced labour covers valid lines only. Listed scope stays open if any line is incomplete or a purchase still needs pricing.",
        "Choose ABSENT for no purchase in this scope or UNKNOWN for an unpriced purchase. This sheet excludes hire and selling price.",
        "Save a copy for each case. Recheck the source and revision, then recalculate before reuse. This sheet cannot refresh outside records.",
    )
    for row, note in enumerate(notes, 26):
        put(sheet, f"B{row}:J{row}", note, PALE, MUTED, 10)
    return book


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--example", action="store_true", help="Include a fictional design estimate.")
    args = parser.parse_args()
    if args.destination.suffix.lower() != ".xlsx":
        parser.error("Choose a new .xlsx file.")
    book = workbook(args.example)
    try:
        with args.destination.open("xb") as output:
            book.save(output)
    except FileExistsError:
        parser.error("Destination already exists. Choose a new file.")
    except OSError as exc:
        parser.error(str(exc))
