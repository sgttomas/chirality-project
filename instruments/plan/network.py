"""Resolve a ten-activity finish-to-start network in ordinary worksheet cells."""

from openpyxl.utils import get_column_letter

from instruments.basis.case import MINT, PALE, ROWS, headings, page, put
from instruments.basis.effort import number
from instruments.basis.labels import MUTED, NAVY, TEAL, WHITE, nonblank_text
from instruments.work.orders import count_matches
from instruments.work.scope import lookup, span


def whole(ref, minimum=0):
    return f'IFERROR(AND({number(ref)},{ref}>={minimum},INT({ref})={ref}),FALSE())'


def reason(checks):
    """Return the first unmet condition, including when validation was bypassed."""
    answer = '"VALUE"'
    for valid, problem in reversed(checks):
        answer = f'IF({valid},{answer},"{problem}")'
    return f'IFERROR({answer},"Check input")'


def _passes(sheet, top, links, title):
    """Each column may read only the preceding pass. An unresolved chain after
    ten passes must contain a cycle unless it reached an unsupported input.
    Row 11 of each block supplies day zero for an explicitly omitted link.
    """
    put(sheet, f"B{top-2}:M{top-2}", title, NAVY, WHITE, bold=True)
    headings(sheet, top - 1, ["Activity", "Start"] + [f"Pass {i}" for i in range(1, 11)])
    for i, row in enumerate(ROWS):
        r = top + i
        put(sheet, f"B{r}", f"=C{row}", PALE)
        put(sheet, f"C{r}", f'=IF(C{row}="","","Wait")', PALE)
        for col in range(4, 14):
            prev = get_column_letter(col - 1)
            last = f'${prev}${top}:${prev}${top+10}'
            parents = [f'INDEX({last},${link}{row})' for link in links]
            bad = ",".join(f'{p}="Open"' for p in parents)
            pending = ",".join(f'{p}="Wait"' for p in parents)
            latest = ",".join(f"{p}+1" for p in parents)
            formula = (f'=IF(C{row}="","",IFERROR(IF(OR(H{row}<>"VALUE",{bad}),"Open",'
                       f'IF(OR({pending}),"Wait",MAX(Plan!M{row},{latest})+CheckedDays_{row}-1)),"Open"))')
            put(sheet, f"{get_column_letter(col)}{r}", formula, MINT if col == 13 else PALE, TEAL)
    put(sheet, f"B{top+10}", "No link", PALE, MUTED)
    for col in "CDEFGHIJKLM":
        put(sheet, f"{col}{top+10}", 0, PALE, MUTED)


def _check_row(sheet, plan, row):
    key = f"Plan!B{row}"
    used = f'COUNTA(Plan!B{row}:L{row},Plan!U{row}:Y{row})'
    scope = f'Scope!B{row}'
    keys = span("B", "Plan")
    scope_ok = lookup(key, span("B", "Scope"), span("I", "Scope"))
    put(sheet, f"B{row}", row - 9, PALE)
    put(sheet, f"C{row}", f'=IFERROR(IF({used}=0,"",IF({nonblank_text(key)},{key},"Need key")),"Need key")')
    put(sheet, f"D{row}", f'=IF({used}=0,"",{scope_ok})', PALE)
    for source, dest in zip("CDE", "EFG"):
        ref = f"Plan!{source}{row}"
        index = lookup(ref, keys, "$B$10:$B$19")
        put(sheet, f"{dest}{row}", f'=IF({used}=0,"",IF(ISBLANK({ref}),11,{index}))', PALE)

    logic = reason([
        ('AND(CaseState="VALUE",PlanState="VALUE",ScopeState="VALUE")', "Check basis"),
        (nonblank_text(key), "Need key"),
        (f'{count_matches([(keys, key)])}=1', "Duplicate key"),
        (f'D{row}="VALUE"', "Check scope"),
        (whole(f"Plan!F{row}", 1), "Check duration"),
        (f'ISNUMBER(CheckedDays_{row})', "Check duration source"),
        (f'COUNT(E{row}:F{row})=2', "Missing predecessor"),
        (whole(f"Plan!M{row}", 1), "Check release"),
    ])
    put(sheet, f"H{row}", f'=IF({used}=0,"",{logic})', MINT, TEAL)
    result = f"M{row+14}"
    put(sheet, f"I{row}", f'=IF(H{row}<>"VALUE",H{row},IF(ISNUMBER({result}),"VALUE",'
        f'IF({result}="Wait","Cycle in chain","Predecessor open")))', MINT, TEAL)
    order = reason([
        (f'ISNUMBER(G{row})', "Missing sequence"),
        (f'M{row+28}<>"Wait"', "Sequence cycle"),
        (f'ISNUMBER(M{row+28})', "Sequence open"),
    ])
    put(sheet, f"J{row}", f'=IF(I{row}<>"VALUE",I{row},{order})', MINT, TEAL)
    priority = f'Plan!I{row}'
    actual = f'Plan!L{row}'
    demand = reason([
        (f'AND({whole(f"Plan!G{row}")},{whole(f"Plan!H{row}")})', "Check demand"),
        (f'G{row+44}="VALUE"', "Check crew hours"),
        (whole(priority, 1), "Check priority"),
        (f'COUNTIF(Plan!$I$10:$I$19,{priority})=1', "Priority tied"),
        (f'AND({whole("Plan!D6")},Plan!D6<=31)', "Check cut day"),
        (f'OR(ISBLANK({actual}),AND({whole(actual, 1)},{actual}<=Plan!D6,'
         f'{actual}>=CheckedDays_{row}))', "Check actual"),
    ])
    put(sheet, f"K{row}", f'=IF({used}=0,"",{demand})', PALE)
    put(sheet, f"L{row}", f'=IFERROR(IF(K{row}="VALUE",RANK({priority},Plan!$I$10:$I$19,1),""),"")', PALE)
    hits = count_matches([(keys, scope)])
    reverse = (f'=IFERROR(IF(AND(ISBLANK({scope}),Scope!I{row}=""),"",'
               f'IF(AND({nonblank_text(scope)},Scope!I{row}="VALUE",{hits}=1),'
               f'"VALUE","Check "&{scope})),"Check scope")')
    put(sheet, f"M{row}", reverse, MINT, TEAL)

    release = lookup(f"B{row}", span("B", "Releases"), span("D", "Releases"))
    why = lookup(f"B{row}", span("B", "Releases"), span("E", "Releases"))
    put(plan, f"M{row}", f'=IF(Logic!C{row}="","",{release})', PALE)
    put(plan, f"N{row}", f'=IF(Logic!C{row}="","",IF(ISNUMBER(O{row}),O{row}-CheckedDays_{row}+1,"UNKNOWN"))', PALE)
    put(plan, f"O{row}", f'=IF(Logic!C{row}="","",IF(Logic!I{row}="VALUE",Logic!{result},"UNKNOWN"))', PALE)
    supplied = (f'IF(AND(EXACT(J{row},"ABSENT"),ISBLANK(K{row})),"ABSENT",'
                f'IF(AND(EXACT(J{row},"VALUE"),{whole(f"K{row}",1)}),K{row},"UNKNOWN"))')
    put(plan, f"S{row}", f'=IF(Logic!C{row}="","",IFERROR(IF(Logic!H{row}="VALUE",'
        f'{supplied},"UNKNOWN"),"UNKNOWN"))', PALE)
    put(plan, f"T{row}", f'=IF(Logic!C{row}="","",{why})', PALE, MUTED)


def _effort(sheet):
    """Cross-check the proposed blocks without deriving duration from cost or inventing supplier hours."""
    put(sheet, "B51:F51", "Internal hours per crew per working day", NAVY, WHITE, bold=True)
    put(sheet, "G51", 8, MINT, TEAL, bold=True)
    put(sheet, "H51:M51", "One internal person per crew unit in this trial. A purchase can take days without internal labour.", PALE, MUTED)
    headings(sheet, 53, ("Activity", "Type", "Scope qty", "Unit", "Crew h", "Fit"))
    for row in ROWS:
        r = row + 44
        put(sheet, f"B{r}", f"=C{row}", PALE)
        for col, source in zip("CDE", "DFG"):
            term = lookup(f"Plan!B{row}", span("B", "Scope"), span(source, "Scope"))
            put(sheet, f"{col}{r}", f'=IF(D{row}="VALUE",{term},"")', PALE)
        put(sheet, f"F{r}", f'=IFERROR(IF(AND(H{row}="VALUE",{whole(f"Plan!G{row}")}),'
            f'Plan!G{row}*CheckedDays_{row}*$G$51,""),"")', PALE)
        fit = (f'OR(EXACT(C{r},"Purchase"),AND(EXACT(C{r},"Labour"),EXACT(E{r},"h"),'
               f'ISNUMBER(F{r}),ISNUMBER(D{r}),D{r}<=F{r}))')
        put(sheet, f"G{r}", f'=IF(B{r}="","",IFERROR(IF({fit},"VALUE","Check"),"Check"))', MINT, TEAL)
    put(sheet, "H53:M53", "Internal crew hours reserved for purchased work", NAVY, WHITE, bold=True)
    put(sheet, "H54:I54", '=IFERROR(IF(BookingState="VALUE",'
        'SUMPRODUCT(--EXACT(C54:C63,"Purchase"),F54:F63),"UNKNOWN"),"UNKNOWN")',
        MINT, TEAL, name="PurchaseCrewHours", bold=True)
    put(sheet, "J54:M54", "Only internal crew demand. Supplier hours remain unknown.", PALE, MUTED)


def add_network(book, plan):
    sheet = page(book, "Logic", "What controls the earliest dates?",
                 "Follow each predecessor to its numbered row. 11 means no link. Check the last column against Scope in its own row order.",
                 (10, 15, 15, 10, 10, 12, 23, 23, 23, 19, 10, 20), 63)
    sheet.freeze_panes = "D10"
    for gap in (4, 7, 8, 20, 21):
        sheet.row_dimensions[gap].height = 9
    headings(sheet, 9, ("Row", "Activity", "Scope", "After 1", "After 2", "Sequence", "Inputs",
                        "Network", "With sequence", "Demand / rank", "Slot", "Scope → Plan"))
    for row in ROWS:
        _check_row(sheet, plan, row)
    put(sheet, "B5:M5", "Finish days below use only the previous pass. Open means an input is unsupported. "
        "Wait in the last pass flags a cycle in that chain.", PALE, MUTED)
    put(sheet, "B6:M6", "The second block checks the extra order separately. Dispatch applies the actual limits and priorities.", PALE, MUTED)
    _passes(sheet, 24, "EF", "Earliest finishes   /   Releases and two finish predecessors")
    _passes(sheet, 38, "EFG", "Sequence check   /   Include the optional order before assigning resources")
    _effort(sheet)
    sheet.page_setup.fitToHeight = 2
