---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-03-03
package_id: PKG-03
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-022, SOW-026]
package_objective_refs: [OBJ-004]
---

# Reprice a hire

## Purpose and Objective Traceability

For OBJ-004 the estimating lead explains how a wait or a change of terms
affects cost. Under [P04 and P05](../../../docs/PRD.md#from-the-offer-to-the-work),
planning supplies the dates and bookings. The team chooses the hire rule.

## Deliverable Definition — Ontology

- **OUT-001** — Editable MOD-07 hire calculation defining IF-13, the charge on a checked span.
- **OUT-002** — Span and total checks reconciling that charge to the IF-12 estimate after DEL-03-02.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Use IF-07 labelled terms and checked IF-11 bookings for the same case. Explain the calendar, endpoints, active and idle days, rate, units, currency, rounding and any separate fee under one stated rule.
- **AC-001** — The shared kit incurs one charge across the sites. Only the days and fees covered by the selected terms contribute. A conditional return remains identified as such.
- **AC-002** — A missing rule or unsupported booking leaves the dependent charge and total open. A precedence date alone cannot substitute for a booking. Independent costs remain available.
- **REQ-002** — Carry the IF-13 charge and rule into the same IF-12 calculation once, preserving IF-07 states, relevant IF-09 findings and the basis for each contribution.
- **AC-003** — Changing the span with terms fixed and changing terms on identical bookings each explain the full cost difference. The latter preserves dates. Both preserve unaffected labour, purchases and limits on allocation.

## Production and Verification Method — Praxeology

Recalculate in the chosen worksheet with Project and agents closed.
Check the actual ranges against the [Gauges calendar and terms](../../../docs/TWO_GAUGES.md).

- **VER-001** — Comparison with a named reference — enumerate the kit days by hand through the last test inclusive. P1 days 3–6 cost 400 USD. Day 14 access extends hire through day 15 for 13 days including nine idle, costing 1,300 USD. Hold bookings fixed for exercise 3. Days 3, 4, 14 and 15 at 100 plus one 150 USD remobilisation cost 550 USD, conditional on supplier agreement and immediate return.
- **VER-002** — Executable check — remove the terms, then separately replace the checked span with logic dates alone. Check both dependent amounts lose support while the pre-hire subtotal remains. Restore the inputs and recalculate.
- **VER-003** — Comparison with a named reference — add each hand-counted charge to the independently priced 3,000 USD labour and 1,500 USD purchase. Compare recalculated dates, lines and totals of 4,900, 5,800 and conditional 5,050 USD. Both delayed cases finish on day 16. Restore continuous hire and recover 5,800. Repeat without separate test prices and check the job total survives with site shares open.

The planning and estimating integration lead checks OBJ-004 at DEL-04-03
with DEL-02-01 and these costs. Supply the contributions for the day 7
plan and for access on days 6 and 7. Continuous hire then costs 500
and 600 USD respectively. This comparison and the later offer and
forecast checks remain separate from the local examination.

Q-01 leaves the tool choice open. Q-04 requires engineering leads to
check affected behaviour against independent answers or a permitted
comparison under matched inputs and policies before reuse. Resolve
differences before reliance. The owner decides method changes and
distribution subject to rights.

## Governing Values and Decisions — Axiology

Make each cost difference easy to explain without losing the booking
or the commercial condition that gives it meaning.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | SOW-026, OBJ-004 | REQ-001 | AC-001 | VER-001 | Booked days and fees beside independent counts and charges under each rule. |
| OUT-001 | SOW-022, SOW-026, OBJ-004 | REQ-001 | AC-002 | VER-002 | Supported subtotal, withheld charge and total, and restored calculation. |
| OUT-002 | SOW-022, SOW-026, OBJ-004 | REQ-002 | AC-003 | VER-003 | Recalculated contributions, dates, allocation limits and changes due solely to span or terms. |
