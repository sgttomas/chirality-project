"""A named case and checked source selections for the editable planning trial."""

from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.page import PageMargins

from instruments.basis.effort import choices, number
from instruments.basis.labels import (
    BLUE, INPUT, MUTED, NAVY, TEAL, WHITE, define_blank_characters, name_cell, nonblank_text,
)


ROWS = range(10, 20)
PALE, MINT, AMBER = "F3F7F8", "DEF4EE", "FFF0D7"


def put(sheet, ref, value, bg=WHITE, fg=NAVY, *, size=11, bold=False, name=None, align="left"):
    if ":" in ref:
        sheet.merge_cells(ref)
    cell = sheet[ref.split(":")[0]]
    cell.value = value
    cell.fill = PatternFill("solid", fgColor=bg)
    cell.font = Font(name="Calibri", size=size, color=fg, bold=bold)
    cell.alignment = Alignment(horizontal=align, vertical="center", wrap_text=True, indent=int(align != "center"))
    if name:
        name_cell(sheet.parent, name, cell)
    return cell


def field(sheet, ref, value, *, numeric=False, name=None):
    cell = put(sheet, ref, value, INPUT, BLUE, bold=True, name=name, align="center" if numeric else "left")
    if not numeric:
        cell.number_format = "@"
    return cell


def numeric_input(sheet, cells, *, integer=False, minimum=0, maximum=None):
    """Prompt at entry. Formulas still check values after paste or import."""
    rule = DataValidation(type="whole" if integer else "decimal", allow_blank=True,
                          operator="between" if maximum is not None else "greaterThanOrEqual",
                          formula1=str(minimum), formula2=None if maximum is None else str(maximum),
                          showErrorMessage=True)
    kind = "whole number" if integer else "number"
    limits = f"from {minimum} to {maximum}" if maximum is not None else f"of {minimum} or more"
    rule.error = f"Use a {kind} {limits}. Leave an unknown input blank."
    sheet.add_data_validation(rule)
    rule.add(cells)


def page(book, title, heading, hint, widths, last_row):
    sheet = book.create_sheet(title)
    sheet.sheet_view.showGridLines = False
    sheet.sheet_view.zoomScale = 85
    sheet.sheet_properties.tabColor = TEAL
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.paperSize = sheet.PAPERSIZE_A4
    sheet.page_setup.fitToWidth = sheet.page_setup.fitToHeight = 1
    sheet.page_margins = PageMargins(left=.25, right=.25, top=.3, bottom=.3, header=.1, footer=.1)
    sheet.print_options.horizontalCentered = True
    sheet.column_dimensions["A"].width = 2
    for col, width in enumerate(widths, 2):
        sheet.column_dimensions[get_column_letter(col)].width = width
    last = get_column_letter(len(widths) + 1)
    for row in range(1, last_row + 1):
        sheet.row_dimensions[row].height = 26
    sheet.row_dimensions[1].height = 7
    sheet.row_dimensions[2].height = 36
    sheet.print_area = f"A1:{last}{last_row}"
    put(sheet, f"B2:{last}2", heading, NAVY, WHITE, size=18, bold=True)
    put(sheet, f"B3:{last}3", hint, PALE, MUTED)
    return sheet


def headings(sheet, row, labels):
    for col, label in enumerate(labels, 2):
        put(sheet, f"{get_column_letter(col)}{row}", label, TEAL, WHITE, size=10, bold=True, align="center")


def source_support(source, required, read, origin, refresh):
    """Use the same evidence checks for the case and an individual duration."""
    return (f'AND(CaseState="VALUE",{nonblank_text(source)},{nonblank_text(required)},'
            f'ISTEXT({read}),EXACT({required},{read}),EXACT({refresh},"current"),'
            f'OR(EXACT({origin},"Supplied"),EXACT({origin},"Observed"),'
            f'EXACT({origin},"Assumed"),EXACT({origin},"Calculated")))')


def source_choices(sheet, origin, refresh, *, optional=False):
    choices(sheet, origin, "Supplied,Observed,Assumed,Calculated", optional=optional)
    choices(sheet, refresh, "current,stale,missing,ambiguous", optional=optional)


def add_case(book, example=False):
    """An explicit source comparison. Only the practitioner can confirm external freshness."""
    if "BlankCharacters" not in book.defined_names:
        define_blank_characters(book)
    sheet = page(book, "Basis", "Case and evidence",
                 "Save a separate copy for each trial. Paste values in blue cells. Recheck the sources and recalculate before use.",
                 (20, 30, 22, 21, 20, 21, 19), 25)
    headings(sheet, 5, ("Job", "Selection / case", "Owner", "Basis / revision", "Due day", "Recalculation", "Case check"))
    for col, label, value in (
        ("B", "CaseJob", "Two gauges"), ("C", "CaseLabel", "P1 · plan"),
        ("D", "CaseOwner", "Project team"), ("E", "CaseSource", "Basis P1"),
        ("F", "DueInput", 8), ("G", "Recheck", "current"),
    ):
        field(sheet, f"{col}6", value if example else None, name=label, numeric=col == "F")
    choices(sheet, "G6", "current,stale,missing")
    numeric_input(sheet, "F6", integer=True, minimum=1)
    put(sheet, "B8", "Practices", PALE, MUTED, bold=True)
    field(sheet, "C8:F8", "P1 · consecutive eight-hour days, cost in USD, no entitlement assumed."
          if example else None, name="CasePractice")
    put(sheet, "G8:H8", "IF-07 v1 / IF-08 v1", NAVY, WHITE, name="CaseFormat")
    required = ",".join(nonblank_text(name) for name in
                        ("CaseJob", "CaseLabel", "CaseOwner", "CaseSource", "CasePractice"))
    put(sheet, "H6", f'=IFERROR(IF(AND({required},EXACT(Recheck,"current"),'
        'EXACT(CaseFormat,"IF-07 v1 / IF-08 v1")),"VALUE","UNKNOWN"),"UNKNOWN")',
        MINT, TEAL, bold=True, name="CaseState")
    headings(sheet, 10, ("Use", "Source / location", "Required rev.", "Revision read", "Basis", "Refresh", "Support"))
    for row, (key, source, revision, origin) in enumerate((
        ("Scope", "Work breakdown", "P1", "Supplied"),
        ("Plan", "Sequence and access", "P1", "Assumed"),
        ("Capacity", "Resource plan", "P1", "Assumed"),
        ("Order", "Test purchase", "T", "Supplied"),
        ("Hire", "Kit terms", "P1", "Assumed"),
    ), 11):
        put(sheet, f"B{row}", key, PALE, NAVY, bold=True)
        for col, value in zip("CDEFG", (source, revision, revision, origin, "current")):
            field(sheet, f"{col}{row}", value if example else None,
                  name=f"{key}Source" if col == "C" else None)
        test = source_support(*(f"{col}{row}" for col in "CDEFG"))
        put(sheet, f"H{row}", f'=IFERROR(IF({test},"VALUE","UNKNOWN"),"UNKNOWN")',
            MINT, TEAL, bold=True, name=f"{key}State")
    source_choices(sheet, "F11:F15", "G11:G15")
    put(sheet, "B17:C17", "Checked deadline · day", NAVY, WHITE, bold=True)
    put(sheet, "D17", f'=IFERROR(IF(AND(CaseState="VALUE",{number("DueInput")},'
        'DueInput>=1,INT(DueInput)=DueInput),DueInput,"UNKNOWN"),"UNKNOWN")',
        MINT, TEAL, name="Deadline", bold=True)
    put(sheet, "E17:H17", "Working days / 8 hours   ·   USD   ·   Calculation v2", NAVY, WHITE, bold=True)
    for row, text in enumerate((
        "Keep the source records with each copy. Identify the exact practice or profile revision and any job exceptions above.",
        "Record the revision required for this use, then the one you actually read. Change only one premise when comparing cases.",
        "Current means you checked applicability. A changed job, rule, source or meaning needs a new check even if the numbers agree.",
        "This workbook cannot refresh outside records or detect a stale saved preview. Recalculate in the spreadsheet application.",
        "Examine the dates and amounts alongside their conditions. Expected access gives a forecast only. It cannot authorise entry.",
        "To recover, reopen the untouched copy and its sources. A saved value is evidence of a previous calculation only.",
    ), 19):
        put(sheet, f"B{row}:H{row}", text, PALE, MUTED)
    return sheet
