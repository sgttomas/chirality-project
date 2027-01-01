---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-06-05
package_id: PKG-06
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-058, SOW-062, SOW-063, SOW-064]
package_objective_refs: [OBJ-008, OBJ-009]
---

# Compare general capabilities

## Purpose and Objective Traceability

The compatibility lead checks whether someone can still do the same
work in App and Project, including work outside a job. The comparison
supports OBJ-008 and OBJ-009 under [Taking an App update](../../../docs/PRD.md#taking-an-app-update)
and [the build trials](../../_Decomposition/DECOMPOSITION.md#what-the-build-trials-need).

## Deliverable Definition — Ontology

- **OUT-001** — A retained set of general tasks with inputs and observable results, independent of the candidate's test list.
- **OUT-002** — Comparison instructions, suite and findings for the selected App, Project candidate and, on updates, the last adopted combination.

The suite exercises the supplied products. DEL-06-06 combines the
findings with delivery checks. The operator controls desktop selection.
The owner alone may change the preservation requirement. Q-05 to Q-07
leave build evidence, installations and examination cost open.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Establish coverage from App's responsibilities, active requirements and supplied capabilities. Add new uses and retain earlier tasks even when upstream removes their checks.
- **AC-001** — Each general capability has a task and observable result, including offline use. Each task has identifiable grounds. Missing tasks, unexercised cases and changed test coverage remain visible.
- **REQ-002** — On the first build and every update, compare identical tasks on the selected App and Project outputs, using matching desktops for hosted work.
- **AC-002** — A practitioner without a job or organisation profile can edit a Skill offline, save Markdown and reopen the exact edit in the Project frontend. General tools, existing previews, settings, drafts and destinations remain usable on both products. Differences have an identified cause or remain open.
- **REQ-003** — On updates, compare with the last adopted version on its own matching desktop.
- **AC-003** — The comparison detects a previously supported capability lost by both new products even if upstream also removes its test. A loss fails the update. Missing evidence cannot count as preservation.

## Production and Verification Method — Praxeology

- **VER-001** — Comparison with a named reference — Map App's PRD sections 3 and 4 at selection A (App/REQ-05 through App/REQ-11) and actual supplied capabilities to tasks and back. Include development tools, Skill sources and copies, Workflows, instrument reuse, workbook comparisons, appearance and document quotations. Repeat with the selected revision's additions and the retained tasks. Inspect what changed commands actually execute. Omit one task and expose the gap.
- **VER-002** — Comparison with a named reference — Compare each result with the retained task and the same operation in the selected App. Without onboarding, reopen the DEL-06-02 Markdown and check the edit and original. On matching desktops try workbook, Word and PDF previews, settings and unsent drafts. Check destinations, content and unchanged sources. Try Workflows off, on where permitted and an unavailable server. Require no silent destination change. Identify trials missing authority.
- **VER-003** — Comparison with a named reference — Retain the first supported tasks and results outside the candidate checks. Replay the last adopted set on its original pairing and both new products. In isolated comparison copies remove offline editing from both candidates and omit its upstream check. Require the retained edit task to expose the loss. Withhold the prior result separately and identify the missing comparison.

Start the hosted comparison in phase 8 after verified selection and
bundled recovery. It supplies the setting for the practice lead's
hosted request and the integration lead's first workbook comparison.
The first build needs no predecessor.

## Governing Values and Decisions — Axiology

Keep all general work usable. Agreement between candidates cannot
justify dropping an earlier capability.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-008, OBJ-009, SOW-058, SOW-063 | REQ-001 | AC-001 | VER-001 | Coverage in both directions, including additions and the missing task |
| OUT-002 | OBJ-008, SOW-058, SOW-062 | REQ-002 | AC-002 | VER-002 | Matched results by task and pairing, including the saved Markdown |
| OUT-002 | OBJ-009, SOW-063, SOW-064 | REQ-003 | AC-003 | VER-003 | Prior results, rejection of common loss and separate missing-evidence case |
