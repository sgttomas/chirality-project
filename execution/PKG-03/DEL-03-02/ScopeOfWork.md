---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-03-02
package_id: PKG-03
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-021, SOW-022]
package_objective_refs: [OBJ-004]
---

# Count a purchase once

## Purpose and Objective Traceability

For OBJ-004 the estimating lead must be able to explain how one purchase
funds two tests, even if the supplier gives only a total. [P04 and
P06](../../../docs/PRD.md#from-the-offer-to-the-work) allow a supported
purchase to stand without a labour estimate or site breakdown.

## Deliverable Definition — Ontology

- **OUT-001** — Editable purchase calculation extending the MOD-07 cost totals from DEL-03-01 through IF-12.
- **OUT-002** — Order reconciliation cases with separate prices, missing evidence and an undivided quotation.

MOD-05 checks correspondence. Pricing uses its findings. DEL-05-03
separately determines which amounts are incurred and which remain.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Trace the amount to the selected quotation or order and work covered. Carry IF-07 labels, units, currency, time basis, assumptions, rounding and relevant IF-09 findings into IF-12.
- **AC-001** — An order contributes once across all uses. Its supported parts explain the amount without adding to it. Replaced internal effort drops out of the estimate.
- **REQ-002** — Reconcile the priced portions against checked assignments both ways. Identify any omission, repetition, reversal or unsupported share even when the money balances.
- **AC-002** — Only supported assignments receive costs. A gap qualifies the affected allocation. An independent order total survives an unknown split. A missing required price leaves the dependent estimate open.
- **AC-003** — An undivided price covering both tests supports the job total while site shares, site totals and supplier labour remain unknown without separate evidence.

## Production and Verification Method — Praxeology

After the DEL-03-01 edit, use its calculation and DEL-02-04 findings.
Recalculate the [Gauges cases](../../../docs/TWO_GAUGES.md) in the
worksheet without Project, agents or a schedule.

- **VER-001** — Comparison with a named reference — from P1 hand-price each site at 600 + 600 + 750 = 1,950 USD. Check 40 internal hours and 4,500 USD before hire against the lines. Trace one 1,500 USD order replacing internal tests and one 600 USD handover distinct from the equally priced R1 demonstration.
- **VER-002** — Executable check — reverse the test references against the independent order, then repeat one portion and omit the other. In each case check IF-12 carries the IF-09 discrepancies, withholds unsupported allocations and counts the independent 1,500 USD total once. Reorder correct rows and recover both shares. Withdraw all purchase price evidence and check the dependent total stays open.
- **VER-003** — Comparison with a named reference — repeat Gauges exercise 6 with only the 1,500 USD lump sum and no Inlet charge evidence. Check both tests remain covered, the pre-hire total stays 4,500 USD and site shares, full site totals and specialist hours stay unknown.

Q-01 leaves the instrument choice with practitioners and the owner.
Under Q-04, compare affected calculations and checks on identical inputs
and policies against independent answers or a permitted reference before
reuse. Resolve differences before reliance. The owner decides method
changes and distribution subject to rights.

## Governing Values and Decisions — Axiology

Make as much of the estimate usable as the evidence supports without
inventing an allocation to balance a site account.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | SOW-021, SOW-022, OBJ-004 | REQ-001 | AC-001 | VER-001 | Order, priced lines and labour reconciled to the independent P1 subtotal. |
| OUT-002 | SOW-022, OBJ-004 | REQ-002 | AC-002 | VER-002 | Source assignments and findings beside supported and withheld amounts for each variation. |
| OUT-002 | SOW-021, SOW-022, OBJ-004 | REQ-001, REQ-002 | AC-003 | VER-003 | Same order total and test coverage with unknown site totals and supplier labour. |
