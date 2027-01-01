---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-02-01
package_id: PKG-02
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-015, SOW-027]
package_objective_refs: [OBJ-003, OBJ-004, OBJ-008]
---

# Match assignments and amounts

## Purpose and Objective Traceability

Can the estimator show which work each amount covers? The scope lead
provides the [first worksheet comparison](../../_Decomposition/DECOMPOSITION.md#first-use)
for [PRD P02 and P06](../../../docs/PRD.md#from-the-offer-to-the-work).
It can run on supplied records before setup, scheduling or pricing.

## Deliverable Definition — Ontology

- **OUT-001** — An editable assignment worksheet and two-site example. This adds the matching rule to MOD-05 and defines IF-09 for coverage, assignment and charge findings.
- **OUT-002** — Allocation checks for priced work, activities, bookings and orders across the team's groupings.

The team judges the grounds for a match. Pricing, scheduling and charge
accounting use the findings. The [first trial](../../../docs/DEVELOPMENT.md#try-the-two-site-workbook)
targets Excel .xlsx with LibreOffice for local recalculation. Native
Excel and portability (Q-01) and qualification of any reused method
(Q-04) remain open.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Resolve both sets of records through the labelled IF-07 ranges before counting. Check support, version, context and freshness for each use. Compare literal keys against independent evidence in both directions.
- **AC-001** — Each finding shows the selected keys, source revisions and counts. Case, wildcard characters and row position cannot cause a false match. Missing, stale or ambiguous evidence leaves the affected answer open.
- **REQ-002** — Reconcile amounts, units and portions both ways, keeping each local identifier and the team's reason for each link. Flag gaps before assigning responsibility, cost or dates.
- **AC-002** — A split or combination exposes omitted, repeated and unfunded work even when totals agree. Without grounds, attribution stays unverified.
- **AC-003** — A charge can match a purchase by literal order reference while site shares and labour remain unknown.

## Production and Verification Method — Praxeology

The scope lead carries the phase 2 first use with DEL-01-01. Compare
hand counts with what the manager actually sees after recalculation.
Supply the checked copies for the integration lead's hosted comparison
after DEL-06-05. Two identically wrong copies should agree in Compare
while the sheet flags both errors. DEL-06-06 checks the quoted findings
and revisions for OBJ-008. The planning and estimating integration lead
checks orders, capacity and totals with DEL-04-03 for OBJ-004. Run the
worksheet as soon as its inputs are ready. Both later trials stay open.

- **VER-001** — Comparison with a named reference — Gauges exercise 1. Swap Inlet W1 and Outlet W2. Expect two zero counts at 1,200 USD, then one match each after correction and reordering. Neither `w1` nor `W*` matches `W1`. List Inlet W1 twice. Forward counts are one each, reverse counts two and zero. Inspect keys and revisions. Try missing, stale and ambiguous evidence separately and check each affected result stays open.
- **VER-002** — Comparison with a named reference — Gauges R1 and P1 design rows. Trace three distinct local keys from 16 hours to eight per site and back. Remove the team's explanation. Both sides still total 16 hours but attribution must be unverified. Compare priced portions with independently listed activities and bookings. Leave a required check unfunded after a split, duplicate another portion, then vary a unit and an amount separately. Inspect both directions for each discrepancy.
- **VER-003** — Comparison with a named reference — Gauges exercise 6. Match a sample invoice to the undivided 1,500 USD order. Inspect the supported total and unknown shares and hours. Change only the invoice key and expect an unmatched charge.

## Governing Values and Decisions — Axiology

Reduce the effort of tracing a charge while preserving independent
grounds for every attribution. Keep one matching rule across uses.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | SOW-027, OBJ-004, OBJ-008 | REQ-001 | AC-001 | VER-001 | Recalculated site and order findings beside independent counts and source revisions. |
| OUT-002 | SOW-015, SOW-027, OBJ-003, OBJ-004 | REQ-002 | AC-002 | VER-002 | Matched portions and gaps against the original quantities, units and explanation. |
| OUT-002 | SOW-027, OBJ-004 | REQ-001, REQ-002 | AC-003 | VER-003 | Original and changed invoice references, order total and limits of allocation. |
