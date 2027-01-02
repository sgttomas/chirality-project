"""A forward pass in daily priority order, with visible reasons and working."""

from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import PatternFill

from instruments.basis.case import AMBER, MINT, PALE, headings, numeric_input, page, put
from instruments.basis.labels import INPUT, BLUE, MUTED, NAVY, TEAL, WHITE
from instruments.plan.network import whole


SLOTS = "DEFGHIJKLM"
DAYS = range(10, 41)
# Starting rows of the daily working blocks below the trace.
READY, CREWS, KITS, WORKED, DONE = 61, 96, 131, 166, 201


def _ordered(sheet):
    """Slot numbers follow priority, regardless of the order of the input rows."""
    headers = ("Plan row", "Network", "After 1", "After 2", "Order", "Actual end",
               "Release", "Start", "Finish", "Reason")
    for row, label in enumerate(headers, 45):
        put(sheet, f"B{row}:C{row}", label, PALE, MUTED, bold=True)
    for pos, col in enumerate(SLOTS, 1):
        # A position of zero is unused. Slot 11 is the completed no-link entry.
        ix = f"{col}$45"
        sheet[f"{col}45"] = f'=IFERROR(MATCH({pos},Logic!$L$10:$L$19,0),0)'

        def source(tab, field):
            return f'INDEX({tab}!${field}$10:${field}$19,{ix})'

        def show(row, term):
            formula = f'=IFERROR(IF({ix}=0,"",{term}),"Check")'
            put(sheet, f"{col}{row}", formula, TEAL if row == 9 else PALE,
                WHITE if row == 9 else NAVY, size=10, bold=row == 9)

        for row, field in ((5, "I"), (6, "G"), (7, "H"), (8, "U"), (9, "B"), (50, "L"), (51, "M")):
            show(row, source("Plan", field))
        show(46, source("Logic", "J"))
        for row, field in enumerate("EFG", 47):
            link = source("Logic", field)
            show(row, f'IF({link}=11,11,INDEX(Logic!$L$10:$L$19,{link}))')
        counts = f'{col}{WORKED}:{col}{WORKED+30}'
        for row, target in ((52, "1"), (53, f"{col}8")):
            show(row, f'IFERROR(MATCH({target},{counts},0),"UNKNOWN")')
        states = f'{col}10:{col}40'
        causes = (("Unknown", "Capacity unknown"), ("Both", "Crew and kit"),
                  ("Kit", "Kit"), ("Crew", "Crew"), ("Order", "Sequence"),
                  ("After", "Predecessor"), ("Release", "Release"))
        eligibility = f"{col}{READY}:{col}{READY+30}"
        why = f'IF(COUNTIF({eligibility},"Order")>0,"Sequence",IF(Plan!D6>0,"Cut day","Check links"))'
        for state, label in reversed(causes):
            why = f'IF(COUNTIF({states},"{state}")>0,"{label}",{why})'
        # If no day has supported limits, even an activity waiting on an
        # earlier booking cannot be diagnosed as a precedence delay alone.
        unknown = f'OR(COUNTIF({states},"Unknown")>0,COUNTIF($S$10:$S$40,"VALUE")=0)'
        show(54, f'IF(COUNTIF({states},"Conflict")>0,"Check actual",'
             f'IF({col}46<>"VALUE",{col}46,IF(COUNTIF({eligibility},"Open")>0,"Check predecessor",IF({col}50>0,"Actual",'
             f'IF(ISNUMBER({col}53),IF({col}53={source("Plan","O")},"On logic date","Wait · "&{why}),'
             f'IF({unknown},"Capacity unknown","Unserved by 31 · "&{why}))))))')


def _working(sheet):
    put(sheet, "B43:M43", "Dispatch working   /   Columns follow the priority order above. Link numbers refer to slots from left to right.",
        NAVY, WHITE, bold=True)
    blocks = ((READY, "Before resource limits"), (CREWS, "Crews used through this slot"),
              (KITS, "Kits used through this slot"), (WORKED, "Working days booked so far"),
              (DONE, "Complete by close of day"))
    for top, label in blocks:
        put(sheet, f"B{top-3}:M{top-3}", label, NAVY, WHITE, bold=True)
        for col in SLOTS:
            put(sheet, f"{col}{top-2}", f"={col}9", TEAL, WHITE, bold=True)
        for day in DAYS:
            sheet[f"B{top+day-10}"] = day - 9
    for col in SLOTS:
        sheet[f"{col}{WORKED-1}"] = 0
        sheet[f"{col}{DONE-1}"] = 0
    sheet[f"N{DONE-1}"] = 1


def _daily_slot(sheet, day, col, left):
    """Only prior days can complete predecessors. Earlier slots spend today's capacity."""
    t = day - 10
    previous = f"$D{DONE+t-1}:$N{DONE+t-1}"
    ready = f"{col}{READY+t}"
    sheet[ready] = (
        f'=IFERROR(IF(OR({col}$45=0,{col}{DONE+t-1}=1),"",'
        f'IF(OR({col}$46<>"VALUE",COUNT({col}$47:{col}$49)<>3),"Open",'
        f'IF($A{day}<{col}$51,"Release",'
        f'IF(OR(INDEX({previous},1,{col}$47)<>1,INDEX({previous},1,{col}$48)<>1),"After",'
        f'IF(INDEX({previous},1,{col}$49)<>1,"Order","Ready"))))),"Open")')
    crew_short = f'AND({col}$6>0,{left}{CREWS+t}+{col}$6>$B{day})'
    kit_short = f'AND({col}$7>0,{left}{KITS+t}+{col}$7>$C{day})'
    decision = (f'IF({crew_short},IF({kit_short},"Both","Crew"),'
                f'IF({kit_short},"Kit","Book"))')
    # Completed entries are fixed observations. A conflict with the reconstructed
    # sequence or demand requires attention and may never become a future booking.
    past = (f'IF(AND($A{day}<={col}$50,$A{day}>{col}$50-{col}$8),'
            f'IF({ready}="Ready","Actual","Conflict"),"")')
    formula = (f'=IFERROR(IF({col}$45=0,"",IF($A{day}<=Plan!$D$6,{past},'
               f'IF({col}$50>0,"",IF({ready}<>"Ready",{ready},'
               f'IF($S{day}<>"VALUE","Unknown",{decision}))))),"Open")')
    put(sheet, f"{col}{day}", formula, PALE if day % 2 else WHITE, NAVY, size=10)
    served = f'OR({col}{day}="Book",{col}{day}="Actual")'
    for top, index in ((CREWS, 6), (KITS, 7)):
        sheet[f"{col}{top+t}"] = f'={left}{top+t}+IF({served},{col}${index},0)'
    sheet[f"{col}{WORKED+t}"] = f'={col}{WORKED+t-1}+IF({served},1,0)'
    sheet[f"{col}{DONE+t}"] = f'=IF(AND({col}$45>0,{col}{WORKED+t}={col}$8),1,0)'


def _unspecified(ref):
    return f'OR(ISBLANK({ref}),EXACT({ref},"UNKNOWN"))'


def _daily_limits(sheet, day):
    t = day - 10
    put(sheet, f"A{day}", t+1, PALE, MUTED, bold=True)
    sheet[f"N{DONE+t}"] = 1
    ready = f"D{READY+t}:M{READY+t}"
    for col, demand, used, top, qty in (("B", "P", "N", CREWS, 6), ("C", "Q", "O", KITS, 7)):
        default = f"Plan!${col}$6"
        # An unused resource can have an unknown limit. Carry malformed
        # defaults through to the same check as malformed daily overrides.
        put(sheet, f"{col}{day}", f'=IFERROR(IF({whole(default)},{default},'
            f'IF({_unspecified(default)},"UNKNOWN","Check limit")),"Check limit")', INPUT, BLUE)
        sheet[f"C{top+t}"] = 0
        put(sheet, f"{used}{day}", f'=M{top+t}', MINT, TEAL, bold=True)
        put(sheet, f"{demand}{day}", f'=SUMPRODUCT(({ready}="Ready")+({ready}="Order"),D${qty}:M${qty})', PALE)
    prior = '' if day == 10 else f'S{day-1}="VALUE",'

    def capacity(limit, demand):
        ref = f"{limit}{day}"
        return f'OR({whole(ref)},AND({demand}{day}=0,{_unspecified(ref)}))'

    check = f'AND({prior}CapacityState="VALUE",{capacity("B","P")},{capacity("C","Q")})'
    put(sheet, f"S{day}", f'=IFERROR(IF({check},"VALUE","UNKNOWN"),"UNKNOWN")', PALE, MUTED)

    def exceeds(demand, limit):
        return f'IF({demand}{day}>0,{demand}{day}>{limit}{day},FALSE())'

    finding = (f'IF(S{day}<>"VALUE","Check capacity",IF(OR(COUNTIF(D{day}:M{day},"Conflict")>0,'
               f'{exceeds("N","B")},{exceeds("O","C")}),"Check actuals",'
               f'IF({exceeds("P","B")},IF({exceeds("Q","C")},"Crew and kit","Crew"),'
               f'IF({exceeds("Q","C")},"Kit",""))))')
    put(sheet, f"R{day}", f'=IFERROR({finding},"Check capacity")', PALE)
    sheet[f"T{day}"] = f'=IF(O{day}>0,A{day},"")'


def add_dispatch(book):
    sheet = page(book, "Dispatch", "Who gets the next working day?",
                 "Left to right in priority order. B and C follow Plan. Replace a daily limit here for an exception. "
                 "Demand includes activities waiting only on the extra order.",
                 (13, 13, *([13]*10), 12, 12, 12, 12, 19, 14, 11), 40)
    sheet.freeze_panes = "D10"
    sheet.column_dimensions["A"].width = 8
    sheet.row_dimensions[9].height = 36
    sheet.row_dimensions[54].height = 56
    numeric_input(sheet, "B10:C40", integer=True)
    headings(sheet, 9, ["Crews", "Kits"] + [""] * 10 +
             ["Crew used", "Kit used", "Crew need", "Kit need", "Conflict", "Support", "Kit day"])
    put(sheet, "A9", "Day", TEAL, WHITE, bold=True)
    for row, text in enumerate((
        "Book and Actual use capacity.",
        "After waits for a predecessor. Order waits for the extra link.",
        "Crew, Kit or Both show which units ran short.",
        "Open needs a check in Logic. Unknown needs capacity evidence.",
    ), 5):
        put(sheet, f"N{row}:T{row}", text, PALE, MUTED, size=10)
    for r, label in enumerate(("Priority", "Crew demand", "Kit demand", "Days of work"), 5):
        put(sheet, f"B{r}:C{r}", label, PALE, MUTED, bold=True)
    _ordered(sheet)
    _working(sheet)
    for day in DAYS:
        _daily_limits(sheet, day)
        for col, left in zip(SLOTS, "C"+SLOTS):
            _daily_slot(sheet, day, col, left)
    for state, color in (("Book", MINT), ("Actual", "C8E0F4"), ("Crew", AMBER),
                         ("Kit", AMBER), ("Both", AMBER), ("Order", AMBER), ("Unknown", AMBER)):
        sheet.conditional_formatting.add("D10:M40", CellIsRule(
            operator="equal", formula=[f'"{state}"'], fill=PatternFill("solid", fgColor=color)))
