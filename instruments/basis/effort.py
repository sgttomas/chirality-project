"""Checked inputs for a single, manually sourced labour estimate."""

from openpyxl.worksheet.datavalidation import DataValidation

from instruments.basis.labels import define_blank_characters, name_cell, nonblank_text


def number(ref):
    # Calc can count logical values as numbers. Use General format on numeric inputs.
    return f"AND(ISNUMBER({ref}),NOT(ISLOGICAL({ref})),{ref}>=0)"


def choices(sheet, address, items, *, optional=False):
    rule = DataValidation(type="list", formula1=f'"{items}"', showErrorMessage=True, allow_blank=optional)
    rule.error = "Choose a value from the list."
    rule.add(address)
    sheet.add_data_validation(rule)


def bind_basis(sheet, rows):
    """Expose the checked state and the original fields together by name."""
    define_blank_characters(sheet.parent)
    labels = {
        "B8": "Job", "C8": "Case", "F8": "SourceRevision", "I8": "Estimator",
        "C9": "Basis", "C10": "EffortSupport", "D10": "EffortState",
        "G10": "RateSupport", "H10": "RateState", "J10": "PurchaseState",
        "G13": "RateUnit", "I25": "BasisVersion",
    }
    for address, label in labels.items():
        name_cell(sheet.parent, label, sheet[address])
    for address in ("C10", "G10"):
        choices(sheet, address, "current,missing,stale,ambiguous")
    choices(sheet, "J10", "ABSENT,UNKNOWN")

    context = ",".join(nonblank_text(field) for field in ("Job", "Case", "SourceRevision", "Estimator", "Basis"))
    sheet["D10"] = (f'=IFERROR(IF(AND({context},EXACT(BasisVersion,"IF-07 v1"),'
                    'EXACT(EffortSupport,"current")),"VALUE","UNKNOWN"),"UNKNOWN")')
    sheet["H10"] = ('=IFERROR(IF(AND(EffortState="VALUE",EXACT(RateSupport,"current"),'
                    'EXACT(RateUnit,"USD / h")),"VALUE","UNKNOWN"),"UNKNOWN")')

    for col in "DEFG":
        rule = DataValidation(type="custom", formula1=number(f"{col}{rows.start}"),
                              allow_blank=True, showErrorMessage=True)
        rule.error = "Use a number of zero or more. Clear the cell if unknown."
        rule.add(f"{col}{rows.start}:{col}{rows.stop-1}")
        sheet.add_data_validation(rule)


def inputs(sheet, row):
    """Name the editable fields and return the first gap, if any, for each line."""
    labels = ("Work", "Unit", "Quantity", "HoursPerUnit", "Allowance", "Rate")
    names = [f"{label}_{row}" for label in labels]
    for col, name in zip("BCDEFG", names):
        name_cell(sheet.parent, name, sheet[f"{col}{row}"])
    work, unit, quantity, hours, allowance, rate = names
    checks = [
        ('EffortState="VALUE"', "Check basis"),
        (nonblank_text(work), "Enter scope"),
        (nonblank_text(unit), "Enter unit"),
        (number(quantity), "Check quantity"),
        (number(hours), "Check hours / unit"),
        (number(allowance), "Check extra hours"),
    ]
    state = '"VALUE"'
    for check, hint in reversed(checks):
        state = f'IF({check},{state},"{hint}")'
    return (f'IFERROR({state},"Check effort")', quantity, hours, allowance, rate)
