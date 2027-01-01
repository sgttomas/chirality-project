---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-05-01
package_id: PKG-05
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-028, SOW-029, SOW-030]
package_objective_refs: [OBJ-005]
---

# Reconcile offer and award

## Purpose and Objective Traceability

The commercial lead carries OBJ-005 under
[P04 and P07](../../../docs/PRD.md#from-the-offer-to-the-work).
Help the manager recover what the team offered, what the client accepted
and which execution choices and approvals came separately.

## Deliverable Definition — Ontology

- **OUT-001** — Editable offer and award comparison in the positions worksheet (MOD-08). Define IF-14 as a versioned record that keeps earlier issues readable.
- **OUT-002** — Issue and approval examples showing the grounds for each position.

The team sets the selling price and judges the correspondence. Its
authorised people issue the offer and approve baselines in their own
systems. An editable trial leaves those acts intact.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Use the same checked IF-07 labels for supplied records, IF-11 dates and bookings, and IF-12 costs. Preserve each offer issue and its basis.
- **REQ-002** — Keep IF-09 findings and the team's reasons for retaining, changing, removing, adding or leaving work unresolved in either direction across splits, combinations and changes in performer or method.
- **REQ-003** — Identify the budget and schedule baselines from the evidence and effective date of each approval.

- **AC-001** — A colleague can recover the issued scope, exclusions, execution assumptions, plan, resources, dates, dependencies, premises still needing commitments, cost and client price separately from later trials.
- **AC-002** — A referenced cost follows loss and restoration of support without re-entry. Unsupported amounts leave dependent totals open.
- **AC-003** — Both positions account for every obligation or show a gap. Equal hours cannot hide a substitution. The comparison separates the award from the team's subsequent purchasing decision and identifies the order terms used.
- **AC-004** — Each baseline stands only to the extent supported. An award or a plan alone establishes neither approval.
- **AC-005** — A new case in the same sheet follows recalculated bookings and full costs without re-entry or changes to the issued offer or original approvals.

## Production and Verification Method — Praxeology

Use [supplied gauge records](../../../docs/TWO_GAUGES.md) for phase 4.
For the [combined comparison](../../_Decomposition/DECOMPOSITION.md#who-checks-the-combined-result)
the integration lead assembles the [workbook](../../PKG-06/DEL-06-06/deliverable.yaml)
from identified revisions. The commercial lead checks the same offer
sheet first with actual IF-11 bookings and dates, then with full IF-12
costs including IF-13 hire. A phase 4 result leaves those checks open.
Tool choice and calculation qualification remain open under Q-01 and Q-04.

- **VER-001** — Comparison with a named reference — for OBJ-005 recover Gauges R1 after the trials. Check the entire offer against its sources, including unsettled access, 4,600 USD cost, 6,000 price and day 8 finish commitment.
- **VER-002** — Executable check — in a separate offer trial reference the eight-hour design line from DEL-03-01. Remove and restore the 75 USD rate. Verify the line goes from 600 to UNKNOWN and back without re-entry, the dependent total loses and regains support and R1 stays unchanged.
- **VER-003** — Comparison with a named reference — follow Gauges R1, A1 and P1 both ways. Check the team's reasons for splitting 16 design hours by site, retaining both installations and tests, replacing eight hours of demonstration with eight of handover and later buying two tests for 750 each. A1 sets 6,200 and retains day 8. Withhold a clause and flag the unverified work.
- **VER-004** — Comparison with a named reference — check B1 for approval of the 4,900 budget and day 7 schedule. Trace each effective date to supplied evidence and leave missing dates open. Withhold each approval in turn, then both. A1 cannot fill either gap.
- **VER-005** — Comparison with a named reference — the commercial lead repeats OBJ-005 with P1 as a new case, first referencing DEL-04-02 bookings, then DEL-03-03 costs. Check Outlet on day 5, finish on day 7 and 4,900 including 400 hire. Change only access to day 6. Verify day 8 and 5,000 through the same references, with R1 and B1 intact.

## Governing Values and Decisions — Axiology

Reduce re-entry while retaining the evidence for each promise, price
and approval. Agreement on a total cannot settle scope.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-005, SOW-028 | REQ-001 | AC-001 | VER-001 | Recovered issue and comparison with offer sources |
| OUT-001 | OBJ-005, SOW-028 | REQ-001 | AC-002 | VER-002 | Labelled line and dependent totals across both edits |
| OUT-001 | OBJ-005, SOW-029 | REQ-002 | AC-003 | VER-003 | Two-way findings, reasons, order and unresolved item |
| OUT-002 | OBJ-005, SOW-030 | REQ-003 | AC-004 | VER-004 | Dated approvals and outcomes with evidence withheld |
| OUT-001 | OBJ-005, SOW-028, SOW-030 | REQ-001, REQ-003 | AC-005 | VER-005 | Recalculated plan and access trial beside retained issues |
