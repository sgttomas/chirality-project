---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-06-01
package_id: PKG-06
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-057, SOW-058, SOW-059, SOW-060, SOW-061, SOW-062]
package_objective_refs: [OBJ-008, OBJ-009, OBJ-010]
---

# Build the selected frontend

## Purpose and Objective Traceability

The build lead must be able to take an App improvement into Project
while the working installation stays usable. This supplies both outputs
for OBJ-008, the preservation comparison for OBJ-009 and the version
evidence for OBJ-010. See [Taking an App update](../../../docs/PRD.md#taking-an-app-update)
and [the build trials](../../_Decomposition/DECOMPOSITION.md#what-the-build-trials-need).

## Deliverable Definition — Ontology

- **OUT-001** — A versioned input list, assembly recipe and inspection instructions for the Project edition in MOD-12, including the separate Project addition.
- **OUT-002** — The web frontend and standalone `Chirality.html` in one sealed inventory. Define IF-23 for the paired output, its independently retained digest and the separate Project binding.
- **OUT-003** — Checks on the composed candidate, identifying which sources, outputs and tasks they exercised.

Use [selection A](../../_Decomposition/DECOMPOSITION.md#product-structure)
for the first trials. App supplies the frontend and checks under IF-05.
Project keeps its addition separate and IF-23 in step with App.
The composition method, asset rights and cost of full builds remain
open under Q-05 and Q-07.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Rebuild in a new location from an identified App source, its matching T3 and Library inputs and unchanged dependency locks. Compare selections before an update. Keep the working combination available and isolate any desktop version change.
- **AC-001** — The fresh frontend includes the selected Project example and preserves the original guide choices, Skills, assets, licences and notices. Changing the App reference brings in the selected improvement without copying edits by hand, modifying upstream sources or replacing a trusted build.
- **REQ-002** — Bind both outputs to their actual inputs without altering App's sealed inventory.
- **AC-002** — A retained build identifies the clean App revision, Library edition and matching T3 version. Evidence outside the candidate binds the Project revision and those selections to the independently retained inventory digest covering both outputs. A disposable check cannot establish origin.
- **REQ-003** — Exercise App's direct and full frontend checks on Project from the first candidate and on every update.
- **AC-003** — Results cover the composed web sources, built assets and exact supplied offline file. Any skipped, missing or inapplicable comparison is visible with its reason and limits. A missing required result leaves coverage open.

## Production and Verification Method — Praxeology

- **VER-001** — Comparison with a named reference — Compare each output in both directions with the selected App's engineering guide, packages, assets and notices. From phase 1 try a synthetic entry, then separately the DEL-01-03 bid example for phase 4. Inspect writes to the common Project input list, recipe and exported web copy of `discoveryText.ts`. Before updating compare current and selected App, T3 and Library versions. Rebuild from the changed reference and check the improvement, isolation and unchanged upstream sources, locks and working build.
- **VER-002** — Comparison with a named reference — Compare independently selected Project and App revisions and App's T3 and Library pins with the external binding and regenerated inventory. Recompute the digest and enumerate both outputs against the inventory in both directions. Substitute an unrelated check copy or a different binding and expose the discrepancy.
- **VER-003** — Executable check — Run direct type checks, tests, offline build and browser tests plus the full frontend checks on the composition. At App selection A use `--full` for chat, right panel, command palette, Office, PDF, Workflow restart and frontend restore. Run the offline browser checks on the inventoried file itself. Inspect actual tests after command changes. If `availableParallelism()` is below eight, identify the three skipped scroll tests and run them on a suitable host before claiming coverage.

The early trial needs no bid text. A second selection is needed only
for the update trial. Repeat affected checks after input or recipe
changes. Build fixtures exercise restart and restore mechanics.
DEL-06-04 exercises the installed desktop. DEL-06-05 compares general tasks.

## Governing Values and Decisions — Axiology

Reduce the effort of taking an update while preserving reproducibility,
attribution, general capabilities and the working installation.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-008, OBJ-010, SOW-057, SOW-058, SOW-059, SOW-061 | REQ-001 | AC-001 | VER-001 | Selected inputs, actual edits, clean rebuilds and preserved choices |
| OUT-002 | OBJ-008, OBJ-010, SOW-060 | REQ-002 | AC-002 | VER-002 | Both outputs accounted for against independent source and digest evidence |
| OUT-003 | OBJ-008, OBJ-009, SOW-062 | REQ-003 | AC-003 | VER-003 | Candidate-specific results with skipped and repeated comparisons identified |
