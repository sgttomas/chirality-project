---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-05-03
package_id: PKG-05
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-043]
package_objective_refs: [OBJ-007]
---

# Reconcile incurred and remaining cost

## Purpose and Objective Traceability

For [P12](../../../docs/PRD.md#from-a-change-to-completion) and OBJ-007
the controls lead reconciles costs already incurred with the estimate
to complete at one reporting date. A correct total can conceal an
error in both amounts.

## Deliverable Definition — Ontology

- **OUT-001** — Charge reconciliation in the assessment worksheet (MOD-09), defining IF-16 for incurred and remaining amounts and the limits on their allocation.
- **OUT-002** — Accrual and invoice examples for a two-site purchase with and without a supported split.

DEL-07-01 precedes this edit to the shared worksheet. The reconciliation
works independently of a change notice. The team's accounting records
remain the source of incurred charges.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Use checked IF-07 values and IF-09 matches against IF-12 contributions. Reconcile performance, charges, commitments and remaining quantities at the same date. Count each amount once.
- **REQ-002** — Keep an independently supported total distinct from its allocation. Qualify unmatched charges and unsupported shares.

- **AC-001** — The reconciliation accounts for each priced contribution and each incurred charge in both directions. An outstanding commitment already included in remaining cost adds nothing further.
- **AC-002** — A matching invoice replaces the accrual for the same work, amount and period without moving the split or total. An uncertain match leaves the affected amount unresolved.
- **AC-003** — A valid unsplit order can support a total while site shares and the incurred and remaining split stay unknown. Payment alone gives no credit for physical completion.

## Production and Verification Method — Praxeology

The phase 8 check uses the [day 4 records](../../../docs/ONBOARDING.md#joining-a-project-in-progress),
priced purchases and [hire span](../../../docs/TWO_GAUGES.md). DEL-05-04
repeats the split check through the saved forecast. Q-04 governs reliance
on the calculations.

- **VER-001** — Comparison with a named reference — compare Gauges day 4 labour, specialist and kit against D4, T1 and completed work. Expect 1,800 + 750 + 200 incurred and 1,200 + 750 + 1,100 remaining. Reject a split moving Outlet's 750 into incurred even if the total stays 5,800 USD.
- **VER-002** — Comparison with a named reference — use the onboarding example I1, T1 and D4. Replace the 750 USD Inlet accrual with its matching invoice. Verify one charge, 2,750 incurred, 3,050 remaining and 5,800 total. Keep the T1 line key but vary only the work, only the amount to 700, then only the service period to the following period. Separately remove the match evidence. In each case flag the discrepancy, leave the match unresolved and withhold the unsupported split. Neither replace the accrual nor count the invoice again. Restore the match and check one charge.
- **VER-003** — Comparison with a named reference — in Gauges exercise 6 remove the site prices and Inlet accrual evidence. Check that the 1,500 order and 5,800 total stand while site, incurred and remaining shares show UNKNOWN. Check unaffected labour and hire separately. With only payment evidence leave physical completion open.

## Governing Values and Decisions — Axiology

Explain as much of the total as the evidence permits. Never make a
split balance by assigning unsupported cost to a site or period.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-007, SOW-043 | REQ-001 | AC-001 | VER-001 | Matched charges and remaining portions against performance |
| OUT-002 | OBJ-007, SOW-043 | REQ-001, REQ-002 | AC-002 | VER-002 | Invoice substitution and result with match withheld |
| OUT-001 | OBJ-007, SOW-043 | REQ-002 | AC-003 | VER-003 | Order and total beside unsupported splits and unaffected costs |
