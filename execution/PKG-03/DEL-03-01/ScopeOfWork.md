---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-03-01
package_id: PKG-03
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-020, SOW-022]
package_objective_refs: [OBJ-001, OBJ-004]
---

# Price an effort

## Purpose and Objective Traceability

The estimating lead explains the cost of just the work in the brief
under [P02 and P04](../../../docs/PRD.md#from-the-offer-to-the-work).
The design answer in OBJ-001 needs no register, booking or saved file.
The same calculation prices the labour in OBJ-004.

## Deliverable Definition — Ontology

- **OUT-001** — Editable direct labour calculation in MOD-07 defining [IF-12](../../PRODUCT_STRUCTURE.md#interface-register) for line contributions and cost totals.
- **OUT-002** — Known answers and refusal cases for the estimator's chosen rule.

The estimator supplies quantities, effort, allowances and rates. Planning
sets dates and the team sets the client price. DEL-03-02 and DEL-03-03
extend the same cost calculation to purchases and hire.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Explain each contribution from its source, assumptions, quantity, effort, allowances, rate, units, currency, time basis and rounding.
- **AC-001** — Each line shows what was priced and how. Recalculated lines and the subtotal agree with independent arithmetic for the selected work. A rate change alone leaves effort and dates intact.
- **REQ-002** — Reference the checked IF-07 values by label. Carry their basis and relevant IF-09 findings through IF-12. Show partial coverage, gaps and repeats. Count each purchase and duration charge once when included.
- **AC-002** — Only supported values enter arithmetic. A required unknown leaves dependent costs open while supported hours and independent subtotals remain available. Explicit zero and confirmed absence remain distinguishable.
- **REQ-003** — Qualify direct labour pricing and its explanations before adapting or replacing an existing calculation.
- **AC-003** — The comparison accounts for each applicable case and check under identical inputs and policies. Missing evidence or unexplained differences leave the affected use unqualified.

## Production and Verification Method — Praxeology

Use one editable source and recalculate with Project and agents closed.
[Q-01 and Q-04](../../_Decomposition/DECOMPOSITION.md#open-issues) leave
worksheet choice, trial authority and qualification open. The owner decides
method changes and distribution subject to rights.

- **VER-001** — Comparison with a named reference — hand-price [Gauges R1](../../../docs/TWO_GAUGES.md#what-survived-award) from 16 + 16 + 16 + 8 hours at 75 USD per hour. Check each line and its basis, 4,200 USD before hire and 600 USD for eight design hours alone. Vary only the rate and compare costs, hours and any supplied dates. For a separate trial round only the subtotal to cents. Two units at four hours each plus one allowed hour at 75.126 USD per hour give 676.13 USD. Three one-hour lines at that rate give 225.378 before rounding and 225.38 USD after. Reject 225.39 from rounding the lines first.
- **VER-002** — Executable check — remove and restore the design rate. Expect 600 USD, UNKNOWN, then 600 with eight hours throughout. A day rate without conversion, a blank or a stale rate cannot price those hours. A supported zero can. Add an ABSENT purchase, then a required unpriced one. Only the latter leaves the combined total open. Keep the supported design subtotal in both.
- **VER-003** — Judgment by the engineering leads — compare existing behaviour and checks with independent answers or a permitted reference. Examine contributions, allocations, rounding, explanations, refusals, repeatability and maintenance needs. Resolve discrepancies before reliance.

The practice lead checks the returned price at DEL-01-03. DEL-03-02
and DEL-03-03 test IF-12 with actual allocations and shared charges.
The planning and estimating integration lead checks the combined plan
at DEL-04-03. Each comparison runs when its own inputs are ready.

## Governing Values and Decisions — Axiology

Minimise the work needed to explain a partial estimate while preserving
the difference between known effort and supported cost.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | SOW-020, SOW-022, OBJ-001, OBJ-004 | REQ-001 | AC-001 | VER-001 | Hand arithmetic beside recalculated lines, assumptions and rounding. |
| OUT-002 | SOW-020, SOW-022, OBJ-001, OBJ-004 | REQ-002 | AC-002 | VER-002 | Input states, hours, lines and totals before and after each change. |
| OUT-002 | SOW-020, OBJ-001, OBJ-004 | REQ-003 | AC-003 | VER-003 | Matched cases, discrepancies and limits on reuse. |
