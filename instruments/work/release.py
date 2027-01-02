"""One use per activity, with expected timing separate from permission to proceed."""

from instruments.basis.case import MINT, PALE, ROWS, field, headings, numeric_input, page, put
from instruments.basis.effort import choices, number
from instruments.basis.labels import MUTED, NAVY, TEAL, WHITE, nonblank_text
from instruments.work.scope import GAUGES, count_matches, lookup, span


def add_releases(book, example=False):
    sheet = page(book, "Releases", "What lets the work start?",
                 "An expected day is a planning premise. A supplier’s promise, receipt, adequacy and authority to proceed are separate questions.",
                 (13, 12, 12, 31, 20, 25, 26, 24, 15, 14, 14, 15, 14), 23)
    sheet.freeze_panes = "C10"
    put(sheet, "B5:N5", '="Source   /   "&PlanSource&"     ·     "&PlanState&"        Case   /   "&CaseLabel',
        NAVY, WHITE, bold=True)
    put(sheet, "B6:N6", "Choose Forecast to test a stated assumption or Required to wait for supporting evidence. "
        "Use None only when the team confirms there is no external condition.", PALE, MUTED)
    headings(sheet, 9, ("Activity", "Earliest", "Plan day", "Finding", "Supplier", "Use / recipient", "Condition",
                        "Evidence / revision", "Promised", "Received", "Adequate", "Permitted", "Use as"))
    for col in "JKLM":
        choices(sheet, f"{col}10:{col}19", "Yes,No,Unknown")
    choices(sheet, "N10:N19", "None,Forecast,Required")
    numeric_input(sheet, "C10:C19", integer=True, minimum=1)
    for row in ROWS:
        item = GAUGES[row-10] if example and row-10 < len(GAUGES) else None
        key = item[0] if item else None
        start = {"II": 3, "IO": 4}.get(key, 1)
        field(sheet, f"B{row}", key)
        field(sheet, f"C{row}", start if item else None, numeric=True)
        details = (None,)*9
        if item:
            details = (None, item[7], None, "Work plan P1", None, None, None, None, "None")
            if key in ("II", "IO"):
                details = ("Site operator", item[7], "Written access", "P1 assumption", "Unknown",
                           "No", "Unknown", "No", "Forecast")
        for col, value in zip("FGHIJKLMN", details):
            field(sheet, f"{col}{row}", value)
        scope = lookup(f"B{row}", span("B", "Scope"), span("I", "Scope"))
        one = count_matches([(span("B"), f"B{row}")])
        valid = (f'AND(PlanState="VALUE",{scope}="VALUE",{one}=1,{nonblank_text(f"G{row}")},'
                 f'{nonblank_text(f"I{row}")},{number(f"C{row}")},C{row}>=1,INT(C{row})=C{row})')
        checks = [
            (valid, "Check scope, basis or day"),
            (f'OR(NOT(EXACT(N{row},"None")),COUNTA(F{row},H{row},J{row}:M{row})=0)', "Conflicting condition"),
            (f'NOT(EXACT(N{row},"None"))', "No external condition"),
            (f'AND({nonblank_text(f"F{row}")},{nonblank_text(f"H{row}")})', "Need supplier or condition"),
            (f'OR(EXACT(N{row},"Required"),EXACT(N{row},"Forecast"))', "Select use"),
            *((f'OR(EXACT({col}{row},"Yes"),EXACT({col}{row},"No"),EXACT({col}{row},"Unknown"))',
               f"Check {label} state") for col, label in zip("JKLM", ("promise", "receipt", "adequacy", "permission"))),
            (f'EXACT(K{row},"Yes")', "Await receipt"),
            (f'EXACT(L{row},"Yes")', "Await adequacy"),
            (f'EXACT(M{row},"Yes")', "Await permission"),
        ]
        finding = '"Evidence supplied"'
        for condition, message in reversed(checks):
            prefix = f'IF(EXACT(N{row},"Forecast"),"Forecast · ","")&' if message.startswith("Await") else ""
            finding = f'IF({condition},{finding},{prefix}"{message}")'
        empty = f'COUNTA(B{row}:C{row},F{row}:N{row})=0'
        put(sheet, f"E{row}", f'=IFERROR(IF({empty},"",{finding}),"Check evidence")', PALE, NAVY)
        ready = (f'OR(E{row}="No external condition",E{row}="Evidence supplied",'
                 f'LEFT(E{row},8)="Forecast")')
        put(sheet, f"D{row}", f'=IFERROR(IF({empty},"",IF({ready},C{row},"UNKNOWN")),"UNKNOWN")',
            MINT, TEAL, bold=True)
    put(sheet, "B21:N21", "For external conditions select Yes, No or Unknown in each of J to M. A promise alone gives no permission. "
        "Check the scope and design basis if a use changes.", PALE, MUTED)
    put(sheet, "B22:N22", "For distinct uses of the same input give each activity its own row. Reordering the inputs "
        "must preserve the activity key and its evidence together.", PALE, MUTED)
    return sheet
