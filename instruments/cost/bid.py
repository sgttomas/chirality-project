"""Create a new, editable estimate and working-day schedule in one Excel file."""

import argparse
from pathlib import Path

from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from instruments.basis.case import AMBER, MINT, PALE, ROWS, add_case, page, put
from instruments.basis.labels import BLUE, MUTED, NAVY, TEAL, WHITE
from instruments.cost.estimate import add_estimate
from instruments.cost.labour import workbook as labour_book
from instruments.plan.schedule import add_schedule
from instruments.work.release import add_releases
from instruments.work.scope import add_scope, lookup, span


def overview(book, example):
    title = ('=IF(CaseState="VALUE",CaseJob&"    /    "&CaseLabel&"    ·    "&CaseSource,'
             '"Estimate and schedule    /    Check the case on Basis")')
    hint = ('=IF(EXACT(HireRule,"Return"),"Conditional return. Supplier agreement required.   ","")&'
            '"Expected access grants no permission. Recalculate in the spreadsheet and save a copy before trying a change."')
    sheet = page(book, "Overview", title, hint, (13, 26, 13, 13, 13, 24, *([4.4]*31)), 29)
    sheet.freeze_panes = "H10"
    sheet.sheet_view.zoomScale = 75
    sheet.row_dimensions[6].height = 36
    sheet.row_dimensions[4].height = 9
    sheet.row_dimensions[7].height = 8
    sheet.row_dimensions[21].height = 9
    sheet.conditional_formatting.add("B3:AL3", FormulaRule(formula=['EXACT(HireRule,"Return")'],
        fill=PatternFill("solid", fgColor=AMBER), font=Font(color="874611", bold=True)))
    sheet.conditional_formatting.add("Z6:AL6", FormulaRule(
        formula=["AND(COUNT(BookedFinish,Deadline)=2,BookedFinish>Deadline)"],
        fill=PatternFill("solid", fgColor=AMBER), font=Font(color="874611", bold=True)))
    for first, last, title, expression in (
        ("B", "C", "Total cost   /   USD", "TotalCost"),
        ("D", "F", "Before hire   /   USD", "PreHire"),
        ("G", "G", "Hire   /   USD", "HireCharge"),
        ("H", "M", "Logic finish", "LogicFinish"),
        ("N", "S", "Booked finish", "BookedFinish"),
        ("T", "Y", "Due day", "Deadline"),
        ("Z", "AL", "Timing on this basis", 'IF(COUNT(BookedFinish,Deadline)<>2,"OPEN",'
         'IF(BookedFinish<=Deadline,"Within deadline",IF(BookedFinish=Deadline+1,"1 day late",'
         'BookedFinish-Deadline&" days late")))'),
    ):
        for r, text, bg, fg, size in ((5, title, TEAL, WHITE, 11), (6, "="+expression, MINT, TEAL, 17)):
            address = f"{first}{r}" if first == last else f"{first}{r}:{last}{r}"
            cell = put(sheet, address, text, bg, fg, size=size, bold=True)
            cell.alignment = Alignment(horizontal="center", vertical="center")
            if r == 6 and first in ("B", "D", "G"):
                cell.number_format = "#,##0.00"
    put(sheet, "B8:G8", "Work in plan order    /    Consecutive working days", NAVY, WHITE, bold=True)
    put(sheet, "H8:AL8", "A   Actual      B   Forecast booking      K   Kit wait      C   Crew wait      +   Both      S   Sequence",
        NAVY, WHITE, bold=True)
    for col, label in zip("BCDEFG", ("Activity", "Contribution", "Earliest", "Start", "Finish", "Timing / check")):
        put(sheet, f"{col}9", label, PALE, NAVY, size=10, bold=True, align="center" if col in "DEF" else "left")
    for row in ROWS:
        bg = PALE if row % 2 == 0 else WHITE
        sheet.row_dimensions[row].height = 30
        name = lookup(f"B{row}", span("B", "Scope"), span("K", "Scope"))
        for col, term in (("B", f"Plan!B{row}"), ("C", name), ("D", f"Plan!N{row}"),
                          ("E", f"Plan!P{row}"), ("F", f"Plan!Q{row}"), ("G", f"Plan!R{row}")):
            put(sheet, f"{col}{row}", f'=IF(Logic!C{row}="","",{term})', bg,
                TEAL if col in "EF" else NAVY, size=10, bold=col in "BEF", align="center" if col in "DEF" else "left")
    center = Alignment(horizontal="center", vertical="center")
    for day in range(1, 32):
        col = get_column_letter(day+7)
        head = put(sheet, f"{col}9", day, PALE, MUTED, size=10, bold=True)
        head.alignment = center
        for row in ROWS:
            slot = f"Logic!$L{row}"
            event = f"INDEX(Dispatch!$D${day+9}:$M${day+9},1,{slot})"
            marker = (f'=IFERROR(IF(ISNUMBER({slot}),IF({event}="Both","+",'
                      f'IF({event}="Order","S",IF(OR({event}="Actual",{event}="Book",'
                      f'{event}="Kit",{event}="Crew"),LEFT({event},1),""))),""),"")')
            cell = put(sheet, f"{col}{row}", marker, PALE if day % 2 else WHITE, MUTED, size=10)
            cell.alignment = center
    for char, bg, fg in (("A", BLUE, WHITE), ("B", TEAL, WHITE),
                         *((c, AMBER, "874611") for c in "KCS+")):
        sheet.conditional_formatting.add("H10:AL19", CellIsRule(operator="equal", formula=[f'"{char}"'],
            fill=PatternFill("solid", fgColor=bg), font=Font(color=fg, bold=True)))
    sheet.conditional_formatting.add("H9:AL9", FormulaRule(formula=["H9=Deadline"],
        fill=PatternFill("solid", fgColor=NAVY), font=Font(color=WHITE, bold=True)))
    put(sheet, "B20:G20", '=IF(BookingState="VALUE","Booked work follows the selected rules.",'
        '"Incomplete bookings. Use partial dates only to investigate.")', PALE, MUTED)
    put(sheet, "H20:AL20", '=IF(WorkMatches<>"VALUE","Check scope and assignments in both directions.",'
        'IF(AND(CountPurchases>0,SplitState<>"VALUE"),"Purchase split open. Check individual areas on Estimate.",'
        '"Work matches in both directions. Inspect the costs on Estimate."))', PALE, MUTED)
    put(sheet, "B22:G22", "How to read this case", NAVY, WHITE, bold=True)
    put(sheet, "H22:AL22", "Try one change on a copy" if example else "Add the detail you need", NAVY, WHITE, bold=True)
    notes = (
        "Basis holds the sources, revisions, deadline and evidence checks.",
        "Scope and Assignments compare required portions with the team's work.",
        "Releases separates expected access from permission to proceed.",
        "Plan uses the links and resources. Dispatch shows the daily bookings.",
        "Estimate prices the work, one purchase and hire. Check rates on Labour.",
        "Logic explains each date. A missing source can leave part of the job open.",
    )
    trial = (
        "Start with Outlet access on day 4. Only one site may use the kit at a time.",
        "Change Releases C13 to 6, then 7. Can you still meet the deadline?",
        "Try day 14. Switch Estimate F23 to Return. The saving needs agreement.",
        "Clear both test shares on Scope. Check the job and the site totals.",
        "Exchange W1 and W2 on Assignments. Inspect each mismatch.",
        "Reopen the original file to recover the plan assumptions.",
    ) if example else (
        "Start on Basis. Edit the blue cells on the input sheets. Paste values only.",
        "Use up to ten activity keys. Match them exactly across the sheets.",
        "Use one release per activity and two finish predecessors at most.",
        "Use whole working days and resources. Bookings stop after day 31.",
        "Check the rule for any gap in hire. No client price is set here.",
        "Save a separate copy for each alternative. Keep the original evidence.",
    )
    for r, (left, right) in enumerate(zip(notes, trial), 23):
        put(sheet, f"B{r}:G{r}", left, PALE, MUTED)
        put(sheet, f"H{r}:AL{r}", right, PALE, MUTED)


def workbook(example=False):
    book = labour_book()
    book.properties.title = "Estimate and schedule"
    for add in (add_case, add_scope, add_releases, add_schedule, add_estimate, overview):
        add(book, example)
    for title in reversed(("Overview", "Basis", "Scope", "Assignments", "Releases", "Plan",
                           "Dispatch", "Estimate", "Labour", "Logic")):
        book.move_sheet(title, offset=-book.sheetnames.index(title))
    book.active = 0
    return book


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--example", action="store_true", help="Include the fictional P1 working plan.")
    args = parser.parse_args()
    if args.destination.suffix.lower() != ".xlsx":
        parser.error("Choose a new .xlsx path.")
    book = workbook(args.example)
    try:
        with args.destination.open("xb") as stream:
            book.save(stream)
    except OSError as exc:
        parser.error(str(exc))
