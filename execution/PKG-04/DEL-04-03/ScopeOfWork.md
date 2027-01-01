---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-04-03
package_id: PKG-04
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-025]
package_objective_refs: [OBJ-004]
---

# Compare staffing choices

## Purpose and Objective Traceability

The Planning lead helps the team tell whether changing the order of
work or adding capacity would improve the finish. This comparison serves
SOW-025 and [P05](../../../docs/PRD.md#from-the-offer-to-the-work).
The [planning and estimating integration lead](../../_Decomposition/DECOMPOSITION.md#who-checks-the-combined-result)
carries OBJ-004 here across the contributing packages.

## Deliverable Definition — Ontology

- **OUT-001** — Alternative comparison added to MOD-06 after DEL-04-02, using the team's specified staffing, equipment, sequence and priority cases on the same scope.
- **OUT-002** — Known booking checks for the alternatives and the combined gauge example.

Use the [IF-08 cases and IF-11 booking trace](../../PRODUCT_STRUCTURE.md#interface-register).
Each case has a fixed crew arrangement. Simulation and roster optimisation
are outside the first scope.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Vary one choice at a time. Retain the original case, IF-07 basis, IF-10 releases, calculation version and replay limits. Explain the result from each activity's bookings and limiting conditions.
- **AC-001** — With the site sequence fixed, a second kit alone leaves the gauge finish on day 7. The comparison shows which conflict disappears and which rule still prevents overlap.
- **AC-002** — For two independent one-day tasks ready together, a second crew can reduce two days to one. A priority change alone can swap bookings at the same finish. Enforcing a sequence can prevent the gain even with both crews.
- **REQ-002** — Carry the combined OBJ-004 examination through the actual matching, booking and costing calculations.
- **AC-003** — The gauge comparison exposes reversed work orders despite equal totals, accounts for the kit once and explains P1's day 7 finish and 4,900 USD cost.
- **AC-004** — Changing only Outlet access from day 6 to day 7 moves handover from on time to late. One additional day of continuous hire accounts for the entire cost change.

## Production and Verification Method — Praxeology

Run the [phase 7 local checks](../../_Decomposition/DECOMPOSITION.md#inputs-and-checks)
as soon as the cases and bookings are ready. The combined check below
needs independent orders and recalculated costs. It remains open after
the local checks.

- **VER-001** — Comparison with a named reference. Replay [P1](../../../docs/TWO_GAUGES.md#can-the-team-finish-on-time) with one kit, then two. Check that the day 4 kit conflict clears while the Inlet-first rule holds Outlet until day 5 and handover until day 7. Restore the first case and compare its labelled inputs, releases, rules, versions, replay limits, bookings and finish.
- **VER-002** — Executable check. Give each task one crew for a day. With one crew, reverse only priority and check the exchange of days 1 and 2. Restore priority and add a crew. Both tasks finish on day 1. Then require the first to finish before the second starts and expect days 1 and 2. Check the changed premise and actual bookings on each replay.
- **VER-003** — Comparison with a named reference. For OBJ-004 the planning and estimating integration lead compares [Gauges, exercise 1](../../../docs/TWO_GAUGES.md#try-to-break-the-answer) with DEL-02-01 findings, DEL-04-03 capacity cases and DEL-03-03 totals. Swap Inlet W1 and Outlet W2 and expect two mismatches despite 1,200 USD. Restore both and check both match. Verify P1's kit on days 3–6, handover on day 7 and 4,900 USD from 3,000 labour, 1,500 testing and 400 hire. Confirm that the second kit alone saves no time.
- **VER-004** — Comparison with a named reference. For OBJ-004 the planning and estimating integration lead varies only Outlet access from day 6 to day 7 under Gauges exercise 2. With one kit, check last tests on days 7 and 8 and finishes on days 8 and 9 against the day 8 deadline. Compare five and six hire days at 100 USD with the recalculated totals of 5,000 and 5,100.

For the combined comparison the integration lead regenerates the workbook
from identified sheet revisions. Follow the actual IF-09, IF-11, IF-12
and IF-13 ranges on recalculation. Repeat affected comparisons through
their callers alongside an unchanged case.
[Q-01 and Q-04](../../_Decomposition/DECOMPOSITION.md#open-issues) leave
the tool, trial authority and qualification open. Before adaptation or
replacement, engineering leads compare existing staffing checks, dates,
allocations, explanations, refusals and repeatability under matched rules
and inputs against permitted references or independent answers. Resolve
differences before reliance. The owner decides method changes and
distribution subject to rights.

## Governing Values and Decisions — Axiology

Make the effect of a single choice easy to see without losing the earlier
plan or concealing a different constraint behind an equal finish.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-004, SOW-025 | REQ-001 | AC-001 | VER-001 | Original, changed and restored kit cases with daily demand and the binding rule. |
| OUT-002 | OBJ-004, SOW-025 | REQ-001 | AC-002 | VER-002 | Task assignments and dates for each isolated change. |
| OUT-002 | OBJ-004, SOW-025 | REQ-002 | AC-003 | VER-003 | Independent orders, match findings, recalculated P1 bookings, hire and total. |
| OUT-002 | OBJ-004, SOW-025 | REQ-002 | AC-004 | VER-004 | Last tests, handovers and charges linked to each access date. |
