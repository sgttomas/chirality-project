---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-06-02
package_id: PKG-06
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-058, SOW-060, SOW-062]
package_objective_refs: [OBJ-008, OBJ-009, OBJ-010]
---

# Supply the standalone file

## Purpose and Objective Traceability

A practitioner can develop a Skill with T3 closed and take the saved
edit back to Project. The build lead supplies the independent offline
part of OBJ-008 and OBJ-009 and the file identity used in OBJ-010.
See [What Project adds to App](../../../docs/PRD.md#what-project-adds-to-app)
and [the build trials](../../_Decomposition/DECOMPOSITION.md#what-the-build-trials-need).

## Deliverable Definition — Ontology

- **OUT-001** — An offline file identity record added to MOD-12. Define IF-24 to identify the exact `Chirality.html` supplied in the IF-23 build, its Project and App revisions and its Library edition.
- **OUT-002** — An offline edit and save check on that exact file, with a Markdown example for reopening.

Keep IF-24 in step with the paired build. Extend the shared instructions
after DEL-06-01. Q-05 leaves unchanged reuse of App's output open.
If the files differ, identify the difference and return the adaptation
and cost question before relying on equivalence.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Trace the supplied standalone file to the paired inventory and separate Project binding on the first build and each update.
- **AC-001** — The file belongs to the identified build. Unchanged reuse requires byte equality with App's standalone output and the browser test input. A matching filename alone cannot establish either comparison.
- **REQ-002** — Preserve independent use of the method workspace without T3, a network connection, an organisation profile or a delivery job.
- **AC-002** — The practitioner can inspect a supplied Skill, change a working copy and save the chosen text as Markdown. The supplied edition remains intact and the saved text can be read independently.

## Production and Verification Method — Praxeology

- **VER-001** — Comparison with a named reference — Resolve the file through the IF-23 inventory and binding. Compare both revisions and the Library selection with the build inputs. Compare bytes with App's standalone output and the actual browser test input (`dist/Chirality.html` at selection A). Substitute a different file with the same name and require a discrepancy.
- **VER-002** — Executable check — With T3 closed, network off and no job or profile, open the inventoried file itself. Exercise the offline browser checks there. Make a distinctive edit, save Markdown and compare the entire saved text with the intended copy. Reopen the supplied Skill and check that the original survives.

Repeat locally from phase 5 on a built copy. DEL-06-05 reopens the
saved edit in the hosted candidate. DEL-06-06 checks the combined
round trip. Neither later trial holds up the offline check.

## Governing Values and Decisions — Axiology

Keep the work portable without losing its origin or changing the
published method.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-008, OBJ-010, SOW-060, SOW-062 | REQ-001 | AC-001 | VER-001 | Inventory match, both byte comparisons and detection of the wrong copy |
| OUT-002 | OBJ-008, OBJ-009, SOW-058, SOW-062 | REQ-002 | AC-002 | VER-002 | Offline result, exact saved edit and unchanged original |
