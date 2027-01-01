---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-04-01
package_id: PKG-04
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-023]
package_objective_refs: [OBJ-004]
---

# Explain dates from logic

## Purpose and Objective Traceability

The Planning lead shows when the work could finish before levelling and
which conditions drive that date. This is the network contribution to
[OBJ-004](../../_Decomposition/DECOMPOSITION.md#objectives-to-challenge)
under SOW-023 and [P05](../../../docs/PRD.md#from-the-offer-to-the-work).

## Deliverable Definition — Ontology

- **OUT-001** — Network calculation in the MOD-06 worksheet, defining [IF-11](../../PRODUCT_STRUCTURE.md#interface-register) for logic dates, resource bookings, spans and waits.
- **OUT-002** — Logic and refusal cases distinguishing a date from evidence of a booking.

Use one calendar and the engineer's supported activities, effort,
durations and release assumptions. DEL-02-05 explains each release.
DEL-04-02 adds finite bookings. The network can be checked before those
bookings or a price exist.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Derive dates from the selected sequence, calendar and releases. Carry IF-07 labelled values and IF-10 conditions through IF-11. Keep precedence, capacity conflicts and unserved work distinguishable.
- **AC-001** — Account for every selected activity and predecessor. Each earliest start and finish follows its duration, working days and governing releases. An expected release retains its supplier, use, timing, evidence and reason without implying a promise, receipt, adequacy or permission.
- **AC-002** — A missing prerequisite, unsupported duration or circular chain identifies the affected work and leaves dependent dates open. Independently supported dates remain available.
- **AC-003** — A logic date can stand alone. A confirmed absence of a booking, an unknown booking and a supplied booking remain distinct even when dates coincide.

## Production and Verification Method — Praxeology

Reference the checked IF-07 ranges by label. Check version, job, case,
selection, owner, source revision, units, method, refresh and recalculation.
Keep assumptions and trials distinct from saved inputs.
The [phase 5 examination](../../_Decomposition/DECOMPOSITION.md#inputs-and-checks)
uses the [gauge plan](../../../docs/TWO_GAUGES.md#can-the-team-finish-on-time).

- **VER-001** — Comparison with a named reference. Walk the gauge plan by hand on eight-hour days without resource or site sequencing limits. Check every link and IF-10 field against the source, including the distinction between expected access and permission. Designs on days 1 and 2 and access on days 3 and 4 give installation and test on days 3–4 at Inlet and 4–5 at Outlet, then handover on day 6. Move only Inlet access to day 5 and expect handover on day 7.
- **VER-002** — Executable check. Separately withdraw Outlet's release condition, blank its required duration, invalidate its source revision at equal duration and make installation depend on its own test. Check the reason and open dependent dates through handover in each run, unchanged Inlet dates and recovery after correction.
- **VER-003** — Executable check. Keep Outlet's day 4 logic start. Try an absent booking, an unknown one and a supplied booking on day 4, then day 5. Inspect the state, source and dates returned through IF-11. Only the supplied cases show a booking and neither changes the logic start.

Under [Q-01 and Q-04](../../_Decomposition/DECOMPOSITION.md#open-issues),
the instrument and authority to try it remain open. Before adaptation
or replacement, engineering leads compare network dates, explanations,
refusals and repeatability with existing checks and permitted references
or independent answers on matching inputs and rules. Resolve differences
before reliance. The owner decides method changes and distribution subject
to rights. Additional calendars remain open under Q-08.

## Governing Values and Decisions — Axiology

Make a date easy to explain without turning missing evidence into an
early start.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-004, SOW-023 | REQ-001 | AC-001 | VER-001 | Activity and release records against the hand calculation and both recalculated paths. |
| OUT-002 | OBJ-004, SOW-023 | REQ-001 | AC-002 | VER-002 | Each broken input, blocked successors, unaffected dates and restored chain. |
| OUT-002 | OBJ-004, SOW-023 | REQ-001 | AC-003 | VER-003 | Four booking readings beside the same logic date. |
