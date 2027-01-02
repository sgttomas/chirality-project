"""Compare the selected scope with actual assignments in both directions."""

from instruments.basis.case import MINT, PALE, ROWS, field, headings, numeric_input, page, put
from instruments.basis.effort import choices, number
from instruments.basis.labels import MUTED, NAVY, TEAL, WHITE, nonblank_text
from instruments.work.orders import count_matches


GAUGES = (
    ("DI", "Inlet", "Labour", "D1", 8, "h", None, "Design Inlet", "Engineer"),
    ("DO", "Outlet", "Labour", "D2", 8, "h", None, "Design Outlet", "Engineer"),
    ("II", "Inlet", "Labour", "W1", 8, "h", None, "Install Inlet", "Installer"),
    ("IO", "Outlet", "Labour", "W2", 8, "h", None, "Install Outlet", "Installer"),
    ("TI", "Inlet", "Purchase", "T1", 1, "test", 750, "Test Inlet", "Specialist"),
    ("TO", "Outlet", "Purchase", "T2", 1, "test", 750, "Test Outlet", "Specialist"),
    ("HD", "Shared", "Labour", "H1", 8, "h", None, "Hand over data", "Engineer"),
)


def lookup(key, keys, values):
    """Look up one populated cell by exact text, without case folding or wildcards."""
    rank = f'SUMPRODUCT(--EXACT({keys},{key}),ROW({keys}))-ROW(INDEX({keys},1))+1'
    value = f'INDEX({values},{rank})'
    return (f'IFERROR(IF(AND({nonblank_text(key)},{count_matches([(keys, key)])}=1,'
            f'NOT(ISBLANK({value})),LEN({value})>0),{value},"UNKNOWN"),"UNKNOWN")')


def span(col, tab=""):
    return f'{tab + "!" if tab else ""}${col}$10:${col}$19'


def valid_entry(row, expected):
    required = ["B", "C", "E", "G"]
    if expected:
        required.extend(("K", "L", "M", "N"))
    terms = [nonblank_text(f"{col}{row}") for col in required]
    if expected:
        terms.append(f'OR(EXACT(D{row},"Purchase"),ISBLANK(H{row}))')
    terms += [f'OR(EXACT(D{row},"Labour"),EXACT(D{row},"Purchase"))', number(f"F{row}"),
              f'{count_matches([(span("B"), f"B{row}")])}=1',
              f'{count_matches([(span("E"), f"E{row}")])}=1', 'ScopeState="VALUE"']
    return "AND(" + ",".join(terms) + ")"


def add_scope(book, example=False):
    scope = page(book, "Scope", "What work is required?",
                 "Use independent records. One activity and one distinct work portion per row. Clear a purchase share if the split is unsupported.",
                 (13, 15, 16, 14, 11, 10, 14, 14, 13, 23, 18, 23, 26, 22), 24)
    assigned = page(book, "Assignments", "Who has taken which work?",
                    "Enter the team's actual assignments independently. Check both directions even when the total looks right.",
                    (14, 18, 17, 15, 13, 11, 17, 15, 13, 31), 24)
    for sheet, expected, other in ((scope, True, "Assignments"), (assigned, False, "Scope")):
        last = "O" if expected else "K"
        sheet.freeze_panes = "C10"
        put(sheet, f"B5:{last}5", '="Source   /   "&ScopeSource&"     ·     "&ScopeState&'
            '"        Case   /   "&CaseLabel', NAVY, WHITE, bold=True)
        put(sheet, f"B6:{last}6", "Use the same literal keys and units on both lists. Enter zero explicitly. "
            "Unknown is different from no work.", PALE, MUTED)
        labels = ["Activity", "Area", "Type", "Portion", "Qty", "Unit", "Share USD", "Support", "Matches"]
        labels += ["Contribution", "Owner", "Package / result", "Criterion", "Coverage"] if expected else ["Finding"]
        headings(sheet, 9, labels)
        choices(sheet, "D10:D19", "Labour,Purchase")
        numeric_input(sheet, "F10:F19")
        if expected:
            numeric_input(sheet, "H10:H19")
        for row in ROWS:
            item = GAUGES[row-10] if example and row-10 < len(GAUGES) else None
            for i, col in enumerate("BCDEFG"):
                field(sheet, f"{col}{row}", item[i] if item else None, numeric=col == "F")
            if expected:
                field(sheet, f"H{row}", item[6] if item else None, numeric=True)
                details = (item[7], item[8], item[1] + " / " + item[0], "Check " + item[7]) if item else (None,)*4
                for col, value in zip("KLMN", details):
                    field(sheet, f"{col}{row}", value)
            base = [(span(col, other), f"{col}{row}") for col in "BCDE"]
            identity = count_matches(base)
            complete = count_matches(base + [(span(col, other), f"{col}{row}") for col in "FG"])
            used = f'COUNTA(B{row}:G{row}' + (f',H{row},K{row}:N{row}' if expected else "") + ")"
            valid = valid_entry(row, expected)
            if not expected:
                source = lookup(f"B{row}", span("B", "Scope"), span("I", "Scope"))
                valid = f'AND({valid},J{row}=1,{complete}=1,{source}="VALUE")'
                share = lookup(f"B{row}", span("B", "Scope"), span("H", "Scope"))
                put(sheet, f"H{row}", f'=IFERROR(IF(OR({used}=0,EXACT(D{row},"Labour")),"",'
                    f'IF(AND(OrderState="VALUE",I{row}="VALUE",{number(share)}),{share},"UNKNOWN")),"UNKNOWN")',
                    PALE, TEAL)
            put(sheet, f"I{row}", f'=IFERROR(IF({used}=0,"",IF({valid},"VALUE","UNKNOWN")),"UNKNOWN")',
                MINT, TEAL, bold=True)
            put(sheet, f"J{row}", f'=IFERROR(IF({used}=0,"",IF(AND(ScopeState="VALUE",'
                f'{nonblank_text(f"B{row}")}),{identity},"OPEN")),"OPEN")', PALE, NAVY)
            missing = "Unassigned" if expected else "Outside scope"
            supported = count_matches(base + [(span("I", other), '"VALUE"')])
            status = (f'IF(OR(ScopeState<>"VALUE",NOT(ISNUMBER(J{row}))),"Check source",'
                      f'IF(J{row}=0,"{missing}",IF(J{row}>1,"Overlap",IF({complete}<>1,'
                      f'"Quantity or unit",IF(AND(I{row}="VALUE",{supported}=1),"Matched","Check entry")))))')
            put(sheet, f"{last}{row}", f'=IFERROR(IF({used}=0,"",{status}),"Check entry")', PALE, TEAL)
        put(sheet, f"B21:{last}21",
            "For a split order, give each portion a unique key. The share describes allocation only. Never add it to the order price.",
            PALE, MUTED)
        put(sheet, f"B22:{last}22",
            "Check assignment gaps against the team’s records. An unfilled row alone cannot establish that a responsibility was omitted.",
            PALE, MUTED)
    field(scope, "B24", "T" if example else None, name="ScopeOrder")
    put(scope, "C24:O24", "Required order reference for purchased portions. Compare with the priced order on Estimate. "
        "Leave blank if there is no purchase.", PALE, MUTED)
    # All declared prices matter, even for a portion whose assignment failed.
    # An unknown split never invalidates the independently evidenced order price.
    portions = [f'OR(ISBLANK(H{r}),AND(EXACT(D{r},"Purchase"),{number(f"H{r}")}))' for r in ROWS]
    put(scope, "B23", f'=IFERROR(IF(AND(OrderState="VALUE",ScopeState="VALUE",COUNT(H10:H19)>0,{",".join(portions)}),'
        'SUM(H10:H19),"UNKNOWN"),"UNKNOWN")', MINT, TEAL, bold=True, name="StatedShares")
    put(scope, "C23:O23", "Sum of stated purchase shares, including unmatched portions. Leave the share empty on labour rows. "
        "Estimate checks this sum against the independent order.", PALE, MUTED)
    # Both populations must agree. A missing share alone does not invalidate the order.
    for col, kind in (("B", "Labour"), ("E", "Purchase")):
        tests = []
        for tab, finding in (("Scope", "O"), ("Assignments", "K")):
            tests.append(f'SUMPRODUCT(--EXACT({span("D",tab)},"{kind}"),'
                         f'--({span(finding,tab)}<>"Matched"))=0')
            # Excel <> ignores case. Every populated row needs one exact type,
            # including unexpected rows that match no member of the other list.
            kinds = span("D", tab)
            tests.append(f'SUMPRODUCT(--({span("I",tab)}<>""))=SUMPRODUCT(--EXACT({kinds},"Labour"))'
                         f'+SUMPRODUCT(--EXACT({kinds},"Purchase"))')
        end = "D" if kind == "Labour" else "G"
        put(assigned, f"{col}7:{end}7", kind + " matches", TEAL, WHITE, bold=True)
        put(assigned, f"{col}8:{end}8", f'=IFERROR(IF(AND(ScopeState="VALUE",{",".join(tests)}),'
            '"VALUE","UNKNOWN"),"UNKNOWN")', MINT, TEAL, name=kind+"Matches", bold=True)
    put(assigned, "H7:K7", "All assignments", TEAL, WHITE, bold=True)
    put(assigned, "H8:K8", '=IF(AND(LabourMatches="VALUE",PurchaseMatches="VALUE",'
        'COUNTIF(I10:I19,"VALUE")>0),"VALUE","UNKNOWN")', MINT, TEAL, name="WorkMatches", bold=True)
    return scope, assigned
