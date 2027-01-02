"""Compose checked labour, one purchase and one shared kit in an editable estimate."""

from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill

from instruments.basis.case import AMBER, MINT, PALE, ROWS, field, headings, numeric_input, page, put
from instruments.basis.effort import choices, number
from instruments.basis.labels import MUTED, NAVY, TEAL, WHITE, nonblank_text
from instruments.cost.labour import ROWS as LABOUR_ROWS
from instruments.work.scope import count_matches, lookup, span


USD = "#,##0.00"
LABOUR_KEYS = "Labour!$B$14:$B$23"


def link_labour(sheet, example):
    """Retain the standalone calculation. The combined case owns its identity."""
    for ref, name in (("B8", "CaseJob"), ("C8", "CaseLabel"), ("F8", "CaseSource"), ("I8", "CaseOwner")):
        cell = put(sheet, ref, "=" + name, PALE, NAVY, bold=True)
        # A reference to an empty identity field otherwise displays a spurious zero.
        cell.number_format = "0;-0;;@"
    sheet["D10"] = f'=IF(CaseState="VALUE",{sheet["D10"].value[1:]},"UNKNOWN")'
    sheet["H2"] = "SELECTED CASE    /    SEE BASIS"
    sheet["B13"] = "Activity key from Scope"
    sheet["F4"] = "Before hire   /   USD"
    sheet["F5"] = "=PreHire"
    sheet["B26"] = "Review the case on Basis. Enter one line per internal activity. Record effort and rate sources with the assumptions."
    sheet["B28"] = "Priced labour covers entered lines. Estimate checks scope, assignments and hours before including labour in the job."
    sheet["B29"] = "Purchases    /    VALUE for one priced order on Estimate, UNKNOWN if unpriced, ABSENT if none is required."
    for rule in sheet.data_validations.dataValidation:
        if "J10" in rule:
            rule.formula1 = '"VALUE,UNKNOWN,ABSENT"'
    if example:
        sheet["C9"] = "P1 · 8 internal hours per activity at 75 USD/h. Tests purchased separately. Excludes hire."
        sheet["C10"], sheet["G10"], sheet["J10"] = "current", "current", "VALUE"
        for row, key in enumerate(("DI", "DO", "II", "IO", "HD"), LABOUR_ROWS.start):
            for col, value in zip("BCDEFG", (key, "activity", 1, 8, 0, 75)):
                sheet[f"{col}{row}"] = value


def totals(sheet):
    # Counting every entered row also catches an orphan rate or an extra obsolete activity.
    entered = ",".join(f"--(COUNTA(Labour!B{r}:G{r})>0)" for r in LABOUR_ROWS)
    required = 'SUMPRODUCT(--EXACT(D10:D19,"Labour"))'
    complete = (f'AND(LabourMatches="VALUE",COUNTIF(Scope!I10:I19,"VALUE")>0,'
                f'SUM({entered})={required},COUNT(G10:G19)={required})')
    cost = f'IF({complete},IF({required}=0,0,PricedLabour),"OPEN")'
    purchase = ('IF(AND(CountPurchases>0,OrderState="VALUE",ScopeState="VALUE",'
                'EXACT(PurchaseState,"VALUE"),ISTEXT(ScopeOrder),EXACT(OrderKey,ScopeOrder),'
                f'{nonblank_text("OrderKey")},{number("OrderAmount")}),'
                'ROUND(OrderAmount,2),IF(AND(CountPurchases=0,ScopeState="VALUE",'
                'COUNTIF(Scope!I10:I19,"VALUE")>0,PurchaseMatches="VALUE",EXACT(PurchaseState,"ABSENT"),'
                'ISBLANK(ScopeOrder),ISBLANK(OrderKey),ISBLANK(OrderAmount)),0,"OPEN"))')
    cards = (
        ("B", "C", "Labour", "LabourCost", cost),
        ("D", "E", "One purchase", "PurchaseCost", purchase),
        ("F", "G", "Before hire", "PreHire",
         'IF(AND(ISNUMBER(LabourCost),ISNUMBER(PurchaseCost),COUNTIF(Scope!I10:I19,"UNKNOWN")=0),'
         'ROUND(LabourCost+PurchaseCost,2),"OPEN")'),
        ("H", "I", "Kit hire", "HireCharge",
         'IF(AND(ISNUMBER(ChargedDays),ISNUMBER(ReturnCharge)),'
         'IF(ChargedDays=0,0,ROUND(ChargedDays*DayRate+ReturnCharge,2)),"OPEN")'),
        ("J", "K", "Total cost", "TotalCost",
         'IF(AND(ISNUMBER(PreHire),ISNUMBER(HireCharge),ISNUMBER(PurchaseCrewHours),PurchaseCrewHours=0),'
         'ROUND(PreHire+HireCharge,2),"OPEN")'),
    )
    for start, end, title, name, expression in cards:
        put(sheet, f"{start}4:{end}4", title + "   /   USD", NAVY, WHITE, bold=True)
        cell = put(sheet, f"{start}5:{end}5", f'=IFERROR({expression},"OPEN")', MINT, TEAL,
                   size=16, bold=True, name=name)
        cell.number_format = USD
    put(sheet, "B6:K6", '=IF(CaseState<>"VALUE","Check the job, case and revision on Basis.",'
        '"Case    /    "&CaseJob&"  ·  "&CaseLabel&"  ·  "&CaseSource&'
        '"        Scope    /    "&ScopeSource&"  ·  "&ScopeState&"        Assignments    /    "&WorkMatches)',
        PALE, MUTED)


def contributions(sheet):
    put(sheet, "B8:K8", "01    /    Cost by activity and area before hire     ·     Show each area total on its first line.",
        NAVY, WHITE, bold=True)
    headings(sheet, 9, ("Activity", "Area", "Type", "Portion", "Labour h", "Labour USD", "Share USD", "Finding"))
    put(sheet, "J9:K9", "Area total USD", TEAL, WHITE, size=10, bold=True)
    for r in ROWS:
        stripe = PALE if r % 2 == 0 else WHITE
        for col in "BCDE":
            ref = f"{col}{r}"
            put(sheet, ref, f'=IF(ISBLANK(Scope!{ref}),"",Scope!{ref})', stripe)
        key = f"B{r}"
        hours = lookup(key, LABOUR_KEYS, "Labour!$H$14:$H$23")
        cost = lookup(key, LABOUR_KEYS, "Labour!$I$14:$I$23")
        assigned = lookup(key, span("B", "Assignments"), span("I", "Assignments"))
        share = lookup(key, span("B", "Assignments"), span("H", "Assignments"))
        matches = count_matches([(LABOUR_KEYS, key)])
        checked = f'AND(Scope!I{r}="VALUE",{assigned}="VALUE")'
        valid_hours = f'AND(ISNUMBER(F{r}),EXACT(Scope!G{r},"h"),F{r}=Scope!F{r})'
        put(sheet, f"F{r}", f'=IF(EXACT(D{r},"Labour"),{hours},"")', stripe, name=f"ActivityHours_{r}")
        amount = f'IF(AND({checked},{valid_hours}),{cost},"UNKNOWN")'
        put(sheet, f"G{r}", f'=IFERROR(IF(EXACT(D{r},"Labour"),{amount},""),"UNKNOWN")',
            stripe, TEAL, bold=True, name=f"ActivityLabour_{r}").number_format = "#,##0.00####"
        put(sheet, f"H{r}", f'=IF(EXACT(D{r},"Purchase"),IF(AND(ISNUMBER(AllocatedCost),'
            f'ISNUMBER({share})),{share},"UNKNOWN"),"")',
            stripe, TEAL, bold=True, name=f"ActivityShare_{r}").number_format = "#,##0.00####"
        labour_check = (f'IF({matches}=0,"Missing labour",IF({matches}>1,"Duplicate labour",'
                        f'IF(NOT({valid_hours}),"Check hours / unit",IF(ISNUMBER(G{r}),"Priced","Check rate"))))')
        order_check = (f'IF(NOT(ISNUMBER(PurchaseCost)),"Check order",'
                       f'IF(ISNUMBER(H{r}),"Allocated","Check split"))')
        finding = (f'IF(Scope!I{r}="","",IF(Scope!O{r}<>"Matched",Scope!O{r},'
                   f'IF(NOT({checked}),"Check assignment",IF(EXACT(D{r},"Labour"),{labour_check},{order_check}))))')
        put(sheet, f"I{r}", f'=IFERROR({finding},"Check inputs")', stripe, MUTED,
            size=10, bold=True, name=f"CostFinding_{r}")
        first = count_matches([(f"$C$10:C{r}", f"C{r}")])
        area = f'--EXACT($C$10:$C$19,C{r})'
        supported = (f'SUMPRODUCT({area},--ISNUMBER($G$10:$G$19))+'
                     f'SUMPRODUCT({area},--ISNUMBER($H$10:$H$19))')
        total = f'SUMPRODUCT({area},$G$10:$G$19)+SUMPRODUCT({area},$H$10:$H$19)'
        formula = (f'=IFERROR(IF(OR(C{r}="",{first}<>1),"",IF({supported}=SUMPRODUCT({area}),'
                   f'ROUND({total},2),"UNKNOWN")),"UNKNOWN")')
        put(sheet, f"J{r}:K{r}", formula, stripe, TEAL, bold=True, name=f"AreaCost_{r}").number_format = USD
    put(sheet, "B20:K20", '=IF(AND(ISNUMBER(PurchaseCrewHours),PurchaseCrewHours>0),'
        '"Unpriced internal crew on purchased work. Separate the internal activity and its hours before using a total.",'
        'IF(NOT(ISNUMBER(LabourCost)),'
        '"Check Labour and Assignments. Price each required activity once, match hours and remove any extra lines.",'
        '"Labour matches Scope. See Labour for effort, allowances and rates. Supplier hours remain unknown."))',
        PALE, MUTED)


def terms(sheet, example):
    for start, end, title, name, value in (
        ("B", "C", "Order key", "OrderKey", "T"),
        ("D", "E", "Order total USD", "OrderAmount", 1500),
        ("F", "G", "Hire rule", "HireRule", "Continuous"),
        ("H", "I", "Kit USD / day", "DayRate", 100),
        ("J", "K", "Remobilisation USD", "ReturnFee", 150),
    ):
        put(sheet, f"{start}22:{end}22", title, TEAL, WHITE, size=10, bold=True)
        field(sheet, f"{start}23:{end}23", value if example else None, numeric=start in "DHJ", name=name)
    choices(sheet, "F23", "Continuous,Return,ABSENT")
    for cell in ("D23", "H23", "J23"):
        numeric_input(sheet, cell)
    put(sheet, "B24:K24", '="Order    /    "&OrderSource&"  ·  "&OrderState&"        Scope key    /    "&ScopeOrder&'
        '"        One order covers all purchases. Never add the shares again."',
        PALE, MUTED)
    put(sheet, "B25", "Portions", NAVY, WHITE, size=10, bold=True)
    put(sheet, "C25", '=SUMPRODUCT(--EXACT(D10:D19,"Purchase"))', PALE, name="CountPurchases")
    put(sheet, "D25", "Order split", NAVY, WHITE, size=10, bold=True)
    # A supported portion can stand alone. Never infer another share from the balance.
    count = "COUNT(Assignments!H10:H19)"
    amount = "ROUND(SUM(Assignments!H10:H19),2)"
    # A missing assignment cannot make conflicting source prices disappear.
    supported = ('AND(ISNUMBER(StatedShares),ROUND(StatedShares,2)<=PurchaseCost,'
                 'OR(COUNT(Scope!H10:H19)<CountPurchases,ROUND(StatedShares,2)=PurchaseCost))')
    put(sheet, "E25", '=IFERROR(IF(NOT(ISNUMBER(PurchaseCost)),"UNKNOWN",IF(CountPurchases=0,"ABSENT",'
        f'IF(AND(PurchaseMatches="VALUE",{count}=CountPurchases,AllocatedCost=PurchaseCost),'
        '"VALUE","UNKNOWN"))),"UNKNOWN")',
        MINT, TEAL, size=10, bold=True, name="SplitState")
    put(sheet, "F25", "Split USD", NAVY, WHITE, size=10, bold=True)
    put(sheet, "G25", '=IFERROR(IF(AND(ISNUMBER(PurchaseCost),CountPurchases=0),"ABSENT",'
        f'IF(AND(ISNUMBER(PurchaseCost),{supported},{count}>0,{amount}<=PurchaseCost,'
        f'OR({count}<CountPurchases,AND({count}=CountPurchases,{amount}=PurchaseCost))),'
        f'{amount},"UNKNOWN")),"UNKNOWN")', PALE, TEAL, bold=True, name="AllocatedCost").number_format = USD
    put(sheet, "H25:K25", '=IFERROR(IF(NOT(EXACT(OrderKey,ScopeOrder)),"Order key differs from Scope.",'
        'IF(NOT(ISNUMBER(PurchaseCost)),"Check order details and Labour purchase state.",'
        'IF(PurchaseMatches<>"VALUE","Check missing, repeated or reversed assignments.",'
        'IF(SplitState="ABSENT","No purchase required.",IF(SplitState="VALUE","Shares reconcile to the order.",'
        'IF(ISNUMBER(AllocatedCost),"Partial split. Check other shares on Scope.",'
        '"Check missing or unbalanced shares on Scope.")))))),"Check order keys.")', PALE, MUTED, size=10)


def hire(sheet):
    put(sheet, "B26:K26", '="02    /    Shared kit     ·     Booking    /    "&PlanSource&"  ·  "&BookingState&'
        '"        Terms    /    "&HireSource&"  ·  "&HireState', NAVY, WHITE, bold=True)
    headings(sheet, 27, ("First day", "Last day", "Active days", "Idle days", "Peak kits", "Billed days", "Fee USD"))
    put(sheet, "I27:K27", "Hire check", TEAL, WHITE, size=10, bold=True)
    metrics = ("KitFirst", "KitLast", "KitDays", "KitIdle", "KitPeak")
    for col, name in zip("BCDEF", metrics):
        put(sheet, f"{col}28", f'=IFERROR(IF(OR(BookingState<>"VALUE",ISBLANK({name})),'
            f'"UNKNOWN",{name}),"UNKNOWN")', PALE)
    integer_days = ",".join(f"{number(n)},INT({n})={n}" for n in metrics)
    span_ok = (f'AND(BookingState="VALUE",{integer_days},KitFirst>=1,KitDays>=1,KitPeak=1,'
               'KitLast-KitFirst+1=KitDays+KitIdle)')
    rates_ok = f'AND(HireState="VALUE",{number("DayRate")})'
    zero_use = ",".join(f"{number(n)},{n}=0" for n in ("KitDays", "KitIdle", "KitPeak"))
    no_hire = ('AND(EXACT(BookingState,"VALUE"),EXACT(HireState,"VALUE"),'
               f'EXACT(KitFirst,"ABSENT"),EXACT(KitLast,"ABSENT"),{zero_use},'
               'ISBLANK(DayRate),ISBLANK(ReturnFee))')
    put(sheet, "G28", f'=IFERROR(IF(EXACT(HireRule,"ABSENT"),IF({no_hire},0,"UNKNOWN"),'
        f'IF(AND({span_ok},{rates_ok}),IF(EXACT(HireRule,"Continuous"),'
        'KitDays+KitIdle,IF(EXACT(HireRule,"Return"),KitDays,"UNKNOWN")),"UNKNOWN")),"UNKNOWN")',
        MINT, TEAL, bold=True, name="ChargedDays")
    put(sheet, "H28", '=IFERROR(IF(ISNUMBER(ChargedDays),IF(EXACT(HireRule,"Return"),'
        f'IF({number("ReturnFee")},IF(KitIdle>0,ReturnFee,0),'
        'IF(AND(KitIdle=0,ISBLANK(ReturnFee)),0,"UNKNOWN")),0),"UNKNOWN"),"UNKNOWN")',
        MINT, TEAL, bold=True, name="ReturnCharge").number_format = USD
    put(sheet, "I28:K28", '=IFERROR(IF(BookingState<>"VALUE","Need checked bookings",'
        'IF(EXACT(HireRule,"ABSENT"),IF(ISNUMBER(ChargedDays),"No hire","Check kit absence, terms and blank charges"),'
        'IF(AND(ISNUMBER(KitPeak),KitPeak>1),'
        f'"Check terms for multiple kits",IF(NOT({span_ok}),"Check kit days and peak",'
        'IF(NOT(ISNUMBER(ChargedDays)),"Check terms, rule and day rate",'
        'IF(NOT(ISNUMBER(ReturnCharge)),"Check remobilisation fee",IF(EXACT(HireRule,"Return"),'
        '"Conditional return","Continuous · includes idle days"))))))),"Check kit inputs")',
        PALE, MUTED, size=10, bold=True)
    for row, text in enumerate((
        "Continuous charges every working day from the first booking through the last, inclusive. Count one shared kit across all areas.",
        "Return assumes supplier agreement and immediate return. Charge active days plus one remobilisation fee if there is a gap.",
        "For confirmed no hire choose ABSENT and clear both charges. Basis and the checked plan must confirm there is no kit use.",
        "Use consecutive eight-hour days. ROUND applies to each USD subtotal. Area totals round independently and may differ by cents.",
    ), 29):
        put(sheet, f"B{row}:K{row}", text, PALE, MUTED, size=10)


def add_estimate(book, example=False):
    """Add IF-12 costs and the IF-13 charge to a case with scope and booking checks."""
    link_labour(book["Labour"], example)
    sheet = page(book, "Estimate", "Cost of the selected work",
                 "Edit the blue order and hire terms below. Check Basis, Scope, Assignments and Labour before relying on a total.",
                 (15, 17, 16, 14, 14, 17, 17, 25, 14, 13), 32)
    sheet.freeze_panes = "D10"
    for row in (7, 21):
        sheet.row_dimensions[row].height = 7
    sheet.row_dimensions[5].height = 32
    totals(sheet)
    contributions(sheet)
    terms(sheet, example)
    hire(sheet)
    for address in ("C25", "F23", "H25", "I28", *(f"I{r}" for r in ROWS)):
        sheet[address].alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    for cells in ("B5:K5", "F10:K19", "E25", "G25", "G28:H28"):
        ref = cells.split(":")[0]
        sheet.conditional_formatting.add(cells, FormulaRule(
            formula=[f'OR({ref}="UNKNOWN",{ref}="OPEN")'], fill=PatternFill("solid", fgColor=AMBER),
            font=Font(color="874611", bold=True)))
    return sheet
