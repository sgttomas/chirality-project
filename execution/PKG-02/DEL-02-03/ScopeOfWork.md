---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-02-03
package_id: PKG-02
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-009, SOW-010, SOW-011]
package_objective_refs: [OBJ-002]
---

# Prepare and select current work

## Purpose and Objective Traceability

The file tools lead supplements requested setup under
[PRD P01](../../../docs/PRD.md#from-the-offer-to-the-work). A team
returning after checkout should find its work and the same live needs
even if it kept examples with identical names.

## Deliverable Definition — Ontology

- **OUT-001** — Folder preparation and checkout cases for the selected engineering deliverables and the job root.
- **OUT-002** — A selector for current scopes and declarations, with archive cases. This changes MOD-10 after DEL-02-02 and defines IF-19, the versioned selection of job folders and current records.

The owner and maintainers still decide who supplies setup (Q-03).
Check the adopted edition, tooling and unwatched destination first.
Library 5.4.0's preparation helper leaves out `Work/`. Preserve
existing jobs' arrangements.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Use the agreed breakdown and IF-02 identities to locate the selected work. Use IF-18 for requested changes. Defer the affected operation when the destination is unsafe or selection incomplete.
- **AC-001** — Each selected engineering deliverable gets `Work/` beside `ScopeOfWork.md` and `deliverable.yaml`. The root has `skills/`, `tools/` and `workflows/`. Repeating setup restores omitted folders, preserves all files and distinguishes conflicts and missing work from empty folders.
- **REQ-002** — Select exact current paths before traversal or reading. Preserve IDs, criteria and distinct uses. Keep earlier IF-19 records readable.
- **AC-002** — Queries and checks read only the selected live scopes and declarations. Examples and archives cannot add a result or displace a live need even with identical IDs.
- **AC-003** — Ambiguous current paths or missing records identify incomplete coverage. A reader error discards the partial answer.

## Production and Verification Method — Praxeology

Use bounded reads. Filtering recursive results can lose a live
declaration before selection. Compare each reader's actual inputs
against the agreed paths. Supply these cases for OBJ-002 in DEL-02-06.

- **VER-001** — Comparison with a named reference — PRD P01 and the two-deliverable checkout exercise. Keep edits in one and leave the other empty. Check out elsewhere, repeat setup twice and compare the full expected tree and prior file contents with IF-18 effects. Remove expected work, obstruct one folder and try an unsafe destination separately. Require explicit gaps and no destructive repair or unsafe write.
- **VER-002** — Executable check — place an old scope and declaration under `Work/` with a distinct ID, then the live ID and different needs. Compare the paths actually read by queries and checks with the agreed breakdown before and after adding each archive. Require the same live IDs, criteria and separate uses with no archived reads. Reopen the prior IF-19 selection and repeat.
- **VER-003** — Executable check — supply two competing live paths, remove a selected declaration and introduce a read error after one good result in separate trials. Inspect incomplete findings, deferred effects and absence of a usable partial answer on error.

## Governing Values and Decisions — Axiology

Reduce the work of resuming a job while preserving authored material
and the distinction between a current record and an example.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | SOW-009, SOW-010, OBJ-002 | REQ-001 | AC-001 | VER-001 | Expected and observed folders, preserved contents, missing work and operation reports. |
| OUT-002 | SOW-011, OBJ-002 | REQ-002 | AC-002 | VER-002 | Actual read paths and live results for both archive variants and the prior selection. |
| OUT-002 | SOW-010, SOW-011, OBJ-002 | REQ-001, REQ-002 | AC-003 | VER-003 | Reported gaps beside actual reads, withheld answers and writes. |
