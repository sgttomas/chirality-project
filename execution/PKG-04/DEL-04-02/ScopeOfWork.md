---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-04-02
package_id: PKG-04
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-024]
package_objective_refs: [OBJ-004]
---

# Book finite capacity

## Purpose and Objective Traceability

The Planning lead shows whether the crew and equipment can deliver the
work on the logic dates. SOW-024 and [P05](../../../docs/PRD.md#from-the-offer-to-the-work)
contribute the bookings behind [OBJ-004](../../_Decomposition/DECOMPOSITION.md#objectives-to-challenge).

## Deliverable Definition — Ontology

- **OUT-001** — Capacity calculation extending the DEL-04-01 network in MOD-06 under [IF-11](../../PRODUCT_STRUCTURE.md#interface-register).
- **OUT-002** — Booking trace by activity, resource and working day, with waits, spans and dates at risk.
- **OUT-003** — Conflict cases for competing demands and unavailable capacity.

The planner supplies the crew limits, resource availability, priorities
and site rules. DEL-03-03 prices the checked span under the chosen hire
terms. The Commercial lead compares the plan with the agreement.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Level eligible work on the selected calendar. Preserve IF-07 support and IF-10 release conditions, logic dates and the reasons for each shift.
- **AC-001** — Account for every activity and its demand. Dated bookings respect precedence, availability, crew limits, sequence and priority. Explain a capacity conflict separately from a site rule even when either would cause the same wait.
- **AC-002** — Show each unmet demand, why it cannot be served and which successors and dates are exposed. Known zero capacity leaves work unserved. Unknown availability leaves feasibility open. Neither supports a promised finish.
- **REQ-002** — Supply the checked activity dates, resource use and intervening idle days for the same case through IF-11.
- **AC-003** — Revised access moves bookings only where it constrains the work. The gauge span through the last test distinguishes idle days from use and excludes handover. Completed work stays fixed and expected access grants no entry.

## Production and Verification Method — Praxeology

Recalculate in the chosen worksheet with Project and agents closed.
Use the [gauge records](../../../docs/TWO_GAUGES.md#can-the-team-finish-on-time)
for the [phase 6 checks](../../_Decomposition/DECOMPOSITION.md#inputs-and-checks).

- **VER-001** — Comparison with a named reference. Walk P1 by hand. Compare every activity's logic dates, release, demand and available capacity with its booking. Check designs on days 1 and 2, Inlet installation and test on 3 and 4, Outlet on 5 and 6 and handover on 7. Identify the day 4 kit conflict and the one-site rule. Then allow interleaving with one kit. Inlet priority keeps these bookings. Give Outlet priority on every contested day. Expect Inlet installation on day 3, Outlet installation and test on 4 and 5, Inlet test on 6 and handover on 7. Check one kit booking per day from 3 through 6 in both trials.
- **VER-002** — Executable check. Keep Inlet first. Set kit capacity to zero from day 3, then mark it unknown. Inspect both sites' demand, unserved work or uncertainty, reasons and the unsupported handover date. Restore one kit and check that each day serves at most one site and no activity disappears.
- **VER-003** — Comparison with a named reference. In Gauges exercise 2, access on day 5 leaves P1 bookings unchanged. With the day 4 return and notice of expected access on day 14, check four active days (3, 4, 14 and 15) and nine idle days (5–13) within the 13-day span. Check the unchanged Inlet work, outstanding permission and day 16 handover against the day 8 deadline.

[Q-01 and Q-04](../../_Decomposition/DECOMPOSITION.md#open-issues) leave
tool choice, trial authority and qualification open. Before adaptation
or replacement, engineering leads compare existing levelling and its
checks against permitted results or independent daily allocations under
identical inputs and policies. Check dates, explanations, refusals and
repeatability. Resolve discrepancies before reliance. The owner decides
method changes and distribution subject to rights.

## Governing Values and Decisions — Axiology

Make the reason for a wait easy to find while preserving every demand,
including work that could not be booked.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-004, SOW-024 | REQ-001 | AC-001 | VER-001 | Daily demand, available units, bookings and reasons beside the hand plan for each case. |
| OUT-003 | OBJ-004, SOW-024 | REQ-001 | AC-002 | VER-002 | Activity coverage and affected dates with zero, unknown and restored capacity. |
| OUT-002 | OBJ-004, SOW-024 | REQ-002 | AC-003 | VER-003 | Recalculated resource days, span and finish against progress, notice and deadline. |
