---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-02-02
package_id: PKG-02
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-012, SOW-036, SOW-039]
package_objective_refs: [OBJ-002, OBJ-006, OBJ-007]
---

# Respect a file request

## Purpose and Objective Traceability

The file tools lead helps the person requesting a change tell what
happened, which source to keep using and what remains to do in the
owning tool under [PRD P10–P11](../../../docs/PRD.md#how-a-result-earns-reliance).

## Deliverable Definition — Ontology

- **OUT-001** — The local file operation and effect report. This adds the command line operation to MOD-10 and defines IF-18 for a requested folder, save, edit, copy or working transfer.
- **OUT-002** — Refusal and recovery cases using disposable originals and two revisions.

IF-18 governs Project-guided writes. Native editors and general host
actions retain their own controls. Under Q-02 the organisation identifies
permitted material, recipients and recoverable actions. The owner decides
access, sharing and residual risk.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Require an explicit request. Confirm job, target, operation, revision, authority, recipient and permitted content at the point of effect. Limit help to a draft or permitted examination when the route or authority is uncertain.
- **AC-001** — Only the requested effect occurs. Preserve originals, issued records and unrelated edits. An explicit edit leaves the prior revision recoverable. The report identifies the actual change, what stayed intact and remaining work.
- **AC-002** — Missing or revoked authority, disallowed recipients or content, an ambiguous request, stale revision or occupied new destination leave files untouched. A refusal identifies the unresolved condition.
- **REQ-002** — Change the working source only on a requested transfer to the responsible deliverable's `Work/` folder after verifying the copy against the agreed revision.
- **AC-003** — A verified transfer identifies the destination as the sole working source and retains the original unchanged. An ordinary copy, failed verification, collision or failed transfer leaves the original current.

## Production and Verification Method — Praxeology

Compare the report with independent inspection of the files and the
team's working source. Supply the cases for DEL-02-06 to repeat under
OBJ-002. The practice lead checks the guided route on the host separately.

- **VER-001** — Executable check — on two disposable revisions with a recovery copy, request one folder, a named save and an explicit edit separately. Compare all changed paths and contents with each request and report, recover the prior revision and check the issued copy and unrelated note survive.
- **VER-002** — Executable check — try a draft, ambiguous target, occupied destination, withheld authority, forbidden material or recipient. Between request and effect separately change the job, target, operation, revision, authority, material or recipient eligibility. Occupy a previously empty destination. Try a parent path outside the agreed job and redirect `Work/` through a link to a separate disposable folder. Inspect the trial job, the separate folder and the working selection at effect and after refusal. Require a reason, no write, rename or switch, and all intervening edits intact.
- **VER-003** — Comparison with a named reference — the [bid drafts](../../../docs/WORKING_TOGETHER.md#1-prepare-the-offer--p01p04). Try an ordinary copy, a successful transfer, a failed copy, altered destination contents before verification and a final occupied target. Inspect both revisions, the next working selection and the report. Only the successful transfer may switch the source.

## Governing Values and Decisions — Axiology

Make a requested change easy to recover without extending anyone's
authority or silently displacing another person's work.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | SOW-036, SOW-039, OBJ-002, OBJ-006 | REQ-001 | AC-001 | VER-001 | Requests, observed file differences, restoration and reported effects agree. |
| OUT-002 | SOW-036, SOW-039, OBJ-006, OBJ-007 | REQ-001 | AC-002 | VER-002 | Refusal grounds and unchanged files relative to the state at effect. |
| OUT-002 | SOW-012, OBJ-002 | REQ-002 | AC-003 | VER-003 | Verified contents and one current source after each attempt. |
