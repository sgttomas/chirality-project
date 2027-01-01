---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-05-02
package_id: PKG-05
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-040, SOW-041]
package_objective_refs: [OBJ-007]
---

# Read a decision at a date

## Purpose and Objective Traceability

For [P11](../../../docs/PRD.md#how-a-result-earns-reliance) and OBJ-007
the commercial lead helps a manager resume a local assessment and
establish which confirmed decisions apply on the date in question.

## Deliverable Definition — Ontology

- **OUT-001** — Effective-date comparison in the positions worksheet (MOD-08), defining IF-15 for its callers.
- **OUT-002** — Interruption and duplicate evidence examples with a separate proposal and a retained issue.

The manager acts in the budget system. Project reads permitted evidence
supplied from that system. The organisation identifies permitted records,
recipients and recoverable operations. Q-02 leaves host controls, access
and reliance decisions open.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Reopen against the relevant revision and the budget owner's evidence. Preserve intervening edits. Keep an unconfirmed proposal separate from the last confirmed position.
- **REQ-002** — Use IF-09 findings to distinguish decisions from copies of evidence. Apply each confirmed decision once to the comparison from its effective date, preserving the baseline and earlier reports.

- **AC-001** — After interruption the unrelated note survives. Without confirmation the proposal remains open. The inquiry makes no submission, retry or budget write at any stage.
- **AC-002** — The applicable amount follows the decision identity, approved extent and effective date. Repeated evidence has no additional effect. An uncertain match stays unresolved.

## Production and Verification Method — Praxeology

Use the [supplied baseline and sample decisions](../../../docs/TWO_GAUGES.md#try-to-break-the-answer)
for the phase 5 check. Inspect local file effects through IF-18.
DEL-05-04 carries the later OBJ-007 comparison against the forecast.
This trial uses supplied decisions. If an existing calculation or
explanation is to be adapted or replaced, Q-04 applies before reuse.

- **VER-001** — Executable check — interrupt the local inquiry about a 400 USD increase. Add a site meeting note and reopen without confirmation, then with it. Inspect the note, pending result, last confirmed B1 and subsequent decision. Check requests and effects throughout for any submission, retry, loss of edits or change to the supplied records.
- **VER-002** — Comparison with a named reference — use Gauges exercise 4. Present two copies of C1 effective day 5. Expect 4,900 on day 4 and 5,300 USD on day 5. In a separate case replace C1 with two copies of a decision approving only 300 of the proposed 400 and leaving the balance pending. Expect 4,900 then 5,200, with 100 still open. Compare both cases in both date orders with B1 and the day 4 report intact. Obscure the decision key and check that amount and date alone cannot establish identity.

## Governing Values and Decisions — Axiology

Make an interrupted comparison easy to resume while keeping the
decision with its issuer. A resumed step cannot confirm an approval.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-002 | OBJ-007, SOW-040 | REQ-001 | AC-001 | VER-001 | Reopened inquiry, note and observed effects with and without confirmation |
| OUT-001 | OBJ-007, SOW-041 | REQ-002 | AC-002 | VER-002 | Evidence matches, dated amounts, unresolved key and preserved originals |
