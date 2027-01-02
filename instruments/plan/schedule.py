"""Editable working-day plan. Pricing consumes the named results separately."""

from openpyxl.styles import Alignment

from instruments.basis.case import (
    AMBER, MINT, PALE, ROWS, field, headings, numeric_input, page, put, source_choices, source_support,
)
from instruments.basis.effort import choices
from instruments.basis.labels import MUTED, NAVY, TEAL, WHITE, name_cell, nonblank_text
from instruments.plan.dispatch import add_dispatch
from instruments.plan.network import add_network, whole


# Activity, two finish predecessors, optional site order, days, crews, kits, priority.
P1 = (
    ("DI", None, None, None, 1, 1, 0, 1),
    ("DO", "DI", None, None, 1, 1, 0, 2),
    ("II", "DI", None, None, 1, 1, 1, 3),
    ("IO", "DO", None, "TI", 1, 1, 1, 5),
    ("TI", "II", None, None, 1, 0, 1, 4),
    ("TO", "IO", None, None, 1, 0, 1, 6),
    ("HD", "TI", "TO", None, 1, 1, 0, 7),
)


def _duration_sources(sheet):
    """An empty group inherits the plan. An incomplete source never falls back."""
    put(sheet, "U5:Z5", "Duration in F   /   Leave U to Y empty to use the Plan source on Basis.",
        TEAL, WHITE, bold=True)
    put(sheet, "U6:Z6", "For a separate source fill all five fields. Move them with the activity.", PALE, MUTED)
    put(sheet, "U8:Z8", "Separate duration source   /   Check revision even when days stay the same.",
        NAVY, WHITE, bold=True)
    source_choices(sheet, "X10:X19", "Y10:Y19")
    for row in ROWS:
        for col in "UVWXY":
            field(sheet, f"{col}{row}", None)
        separate = source_support(*(f"{col}{row}" for col in "UVWXY"))
        valid = (f'AND(PlanState="VALUE",{nonblank_text(f"B{row}")},{whole(f"F{row}", 1)},'
                 f'OR(COUNTA(U{row}:Y{row})=0,{separate}))')
        put(sheet, f"Z{row}", f'=IFERROR(IF(COUNTA(B{row}:L{row},U{row}:Y{row})=0,"",'
            f'IF({valid},F{row},"UNKNOWN")),"UNKNOWN")', MINT, TEAL, bold=True, name=f"CheckedDays_{row}")


def _plan(book, example):
    sheet = page(book, "Plan", "When can we finish?",
                 "Blue cells are editable. Match each Scope activity once. Use consecutive eight-hour working days from day 1. "
                 "Follow the keys to Releases for conditions and permission.",
                 (12, 11, 11, 13, 12, 14, 12, 12, 14, 12, 12, 12, 12, 13, 12, 12, 29, 14, 29,
                  23, 15, 15, 16, 16, 15), 28)
    sheet.freeze_panes = "C10"
    sheet.row_dimensions[5].height = 36
    sheet.row_dimensions[9].height = 38
    headings(sheet, 5, ("Crews", "Kits", "Through day", "Logic end", "Booked end", "Bookings",
                        "First kit", "Last kit", "Active days", "Idle days", "Peak kits", "Due day",
                        "Days late", "Coverage"))
    for col in "BC":
        field(sheet, f"{col}6", 1 if example else None, numeric=True)
    field(sheet, "D6", 0, numeric=True)
    put(sheet, "B8:L8", "Plan inputs   /   Lower numbers go first. Use U to Y for a separate duration source.", NAVY, WHITE, bold=True)
    put(sheet, "M8:T8", "Checked dates   /   Forecasts do not grant permission to start.", NAVY, WHITE, bold=True)
    headings(sheet, 9, ("Activity", "After 1", "After 2", "Extra order", "Days", "Crews per day",
                        "Kits per day", "Priority", "Supplied state", "Supplied start", "Actual end",
                        "Release", "Logic start", "Logic end", "Booked start", "Booked end", "Timing / check",
                        "Supplied", "Release finding", "Source / location", "Required rev.", "Revision read",
                        "Basis", "Refresh", "Checked days"))
    _duration_sources(sheet)
    choices(sheet, "J10:J19", "ABSENT,UNKNOWN,VALUE")
    for address in ("B6:C6", "G10:H19"):
        numeric_input(sheet, address, integer=True)
    for address in ("F10:F19", "I10:I19", "K10:K19"):
        numeric_input(sheet, address, integer=True, minimum=1)
    numeric_input(sheet, "D6", integer=True, maximum=31)
    numeric_input(sheet, "L10:L19", integer=True, minimum=1, maximum=31)
    for row in ROWS:
        values = P1[row-10] + ("ABSENT", None, None) if example and row-10 < len(P1) else (None,)*11
        for col, value in zip("BCDEFGHIJKL", values):
            field(sheet, f"{col}{row}", value, numeric=col in "FGHIKL")
        sheet.row_dimensions[row].height = 35
    put(sheet, "P5:T5", '="Plan    /    "&PlanSource&"        Capacity    /    "&CapacitySource&'
        '"        Case    /    "&CaseLabel', TEAL, WHITE, bold=True)
    put(sheet, "P6:T6", '=IF(O6<>"VALUE","Check Scope against Plan in Logic and verify the releases.",'
        'IF(BookingState<>"VALUE","Open plan. Check row findings and daily limits in Dispatch.",'
        'IF(NOT(ISNUMBER(M6)),"Check the due day.",IF(N6>0,"Late against the selected deadline.",'
        '"Within the selected deadline on these assumptions."))))', PALE, MUTED, bold=True)
    return sheet


def _summary(sheet):
    # Both populations must be complete even if an omitted task has no successors.
    total = 'COUNTIF(Logic!H10:H19,"VALUE")'
    coverage = (f'AND({total}>0,{total}=COUNTIF(Logic!M10:M19,"VALUE"),'
                'SUMPRODUCT(--(Logic!H10:H19<>""),--(Logic!H10:H19<>"VALUE"))=0,'
                'SUMPRODUCT(--(Logic!M10:M19<>""),--(Logic!M10:M19<>"VALUE"))=0)')
    state = (f'AND(O6="VALUE",COUNT(Q10:Q19)={total},CapacityState="VALUE",'
             'COUNTIF(Dispatch!R10:R40,"Check actuals")=0,'
             'COUNTIF(Dispatch!R10:R40,"Check capacity")=0)')
    metrics = {
        "O": (None, f'IF({coverage},"VALUE","UNKNOWN")'),
        "E": ("LogicFinish", f'IF(AND(O6="VALUE",COUNT(O10:O19)={total}),MAX(O10:O19),"UNKNOWN")'),
        "G": ("BookingState", f'IF({state},"VALUE","UNKNOWN")'),
        "F": ("BookedFinish", 'IF(BookingState="VALUE",MAX(Q10:Q19),"UNKNOWN")'),
        "M": (None, 'Deadline'),
        "N": (None, 'IF(COUNT(F6,M6)=2,MAX(0,F6-M6),"UNKNOWN")'),
    }
    for col, name, term in (
        ("H", "KitFirst", 'IF(KitDays=0,"ABSENT",MIN(Dispatch!T10:T40))'),
        ("I", "KitLast", 'IF(KitDays=0,"ABSENT",MAX(Dispatch!T10:T40))'),
        ("J", "KitDays", "COUNT(Dispatch!T10:T40)"),
        ("K", "KitIdle", "IF(KitDays=0,0,KitLast-KitFirst+1-KitDays)"),
        ("L", "KitPeak", "MAX(Dispatch!O10:O40)"),
    ):
        metrics[col] = (name, f'IF(BookingState="VALUE",{term},"UNKNOWN")')
    for col, (name, expression) in metrics.items():
        cell = put(sheet, f"{col}6", f'=IFERROR({expression},"UNKNOWN")', MINT, TEAL, bold=True)
        if name:
            name_cell(sheet.parent, name, cell)


def _bookings(sheet):
    for row in ROWS:
        slot = f'Logic!L{row}'
        for col, source in (("P", 52), ("Q", 53), ("R", 54)):
            value = f'INDEX(Dispatch!$D${source}:$M${source},1,{slot})'
            if col == "R":
                answer = (f'IF(Logic!J{row}<>"VALUE",Logic!J{row},'
                          f'IF(Logic!K{row}<>"VALUE",Logic!K{row},{value}))')
            else:
                answer = (f'IF(AND(Logic!J{row}="VALUE",Logic!K{row}="VALUE",'
                          f'ISNUMBER({slot})),{value},"UNKNOWN")')
            put(sheet, f"{col}{row}", f'=IFERROR(IF(Logic!C{row}="","",{answer}),"UNKNOWN")',
                MINT, TEAL, bold=col != "R")


def _instructions(sheet, example):
    put(sheet, "B21:K21", "How to plan   /   Ten activities, one calendar, 31 booking days", NAVY, WHITE, bold=True)
    put(sheet, "L21:T21", "Try a separate case   /   Save a copy and change one choice at a time", NAVY, WHITE, bold=True)
    for r, line in enumerate((
        "After 1 and 2 govern logic. The extra order constrains bookings only. Clear unused links.",
        "Give whole days and whole units per day. One crew unit supplies eight internal hours. Use distinct positive priority numbers.",
        "Work can pause between days. Each booked day takes all required crews and kits together. See Dispatch for waits.",
        "J and K describe a separate supplied start. Select VALUE and give the day, ABSENT for none or UNKNOWN if unverified.",
        "Through day 0 means no actuals. For a later cut enter each completed end in L. Past blocks must be consecutive and complete.",
        "A finish outside the booking window stays open. Inspect Logic for cycles and Dispatch for unserved demand.",
        "Use the checked booking result only when G6 reads VALUE. Partial rows can help diagnose an open plan.",
    ), 22):
        sheet.row_dimensions[r].height = 32
        put(sheet, f"B{r}:K{r}", line, PALE, MUTED)
    if example:
        lines = (
            "The two installation rows and two specialist tests need a kit. The tests consume no internal crew.",
            "Increase kits to two. The one-site sequence still applies. Restore one kit.",
            "Clear IO’s extra order. To give Outlet priority on each contested day, change TI’s priority to 8. Inspect days 4 to 6.",
            "Restore the plan. Change IO’s expected day in Releases to 6, then 7. Compare handover with the due day.",
            "For the day 4 return, enter actual ends 1 for DI, 2 for DO, 3 for II and 4 for TI. Set Through day to 4.",
            "Set IO’s expected day to 14. Check the active kit days and the idle gap through the last test. Entry still needs permission.",
        )
    else:
        lines = (
            "Try two unrelated one-day tasks with one crew each and one crew available. Swap priorities and compare their dates.",
            "Restore the original ranks. Add a second crew. Then link the second task to the first. Which change moved the finish?",
            "Check resource demand separately from price. Contracted work can take time without using any internal crew.",
            "Peak kits is simultaneous use. Count distinct active days once. Idle days fall between first and last kit use.",
        )
    for r, line in enumerate(lines, 22):
        put(sheet, f"L{r}:T{r}", line, PALE, MUTED)
    put(sheet, "L28:T28", "Check the case, evidence and rule on Basis before relying on a replay. Keep the original.", AMBER, NAVY)


def _align(sheet, *ranges):
    # Dates and text states share columns. Keep them under the same heading in print.
    centered = Alignment(horizontal="center", vertical="center", wrap_text=True)
    for area in ranges:
        for cells in sheet[area]:
            for cell in cells:
                cell.alignment = centered


def add_schedule(book, example=False):
    """Add the plan after Basis, Scope and Releases have been prepared."""
    plan = _plan(book, example)
    add_network(book, plan)
    add_dispatch(book)
    _bookings(plan)
    _summary(plan)
    _instructions(plan, example)
    _align(plan, "B5:O6", "B9:Q19", "S9:S19")
    _align(book["Logic"], "B9:M19", "B23:M34", "B37:M48", "G51:G51", "B53:G63")
    _align(book["Dispatch"], "D5:M8", "A9:T40", "D45:M54")
    return plan
