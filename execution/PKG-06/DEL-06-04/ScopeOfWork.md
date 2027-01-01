---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-06-04
package_id: PKG-06
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-068, SOW-069, SOW-070]
package_objective_refs: [OBJ-009, OBJ-010]
---

# Prove both recovery routes

## Purpose and Objective Traceability

The desktop lead carries OBJ-010. An operator changing T3 versions
needs to recover access and know which saved work survived. These
trials also supply the preservation evidence for OBJ-009. See
[Choosing and recovering a frontend](../../../docs/PRD.md#choosing-and-recovering-a-frontend)
and the [objective checks](../../_Decomposition/DECOMPOSITION.md#who-checks-the-combined-result).

## Deliverable Definition — Ontology

- **OUT-001** — Operator instructions and separate desktop scenarios for restoring bundled T3 and returning to an earlier verified Project pairing.
- **OUT-002** — A before and after comparison of access, job records, local methods and issued results for each switch.

This test suite exercises IF-03 and IF-25. Only the operator selects a
frontend. A switch cannot undo a write or recall a message. Access to
matching isolated desktops and the cost of paired trials remain open
under Q-06 and Q-07.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Save work, restore T3's bundled frontend and check it after restart before changing desktop versions. Keep the working combination available.
- **AC-001** — The operator can resume in bundled T3 after restart with no dependency on Project or the earlier desktop. The check identifies which frontend actually loaded.
- **REQ-002** — Exercise the upgrade in isolation. Verify each candidate on its matching installed desktop before a separate operator decision.
- **AC-002** — The old build is refused on the new desktop without loading. The operator can try the verified new pair, restore bundled T3 and return to Project only after fresh verification on the matching prior desktop. Without that desktop, bundled access remains available while Project recovery stays open.
- **REQ-003** — Preserve the saved work across each switch, including a return to bundled T3 alone.
- **AC-003** — All selected records, local methods, issued versions and case evidence remain recoverable without loss, substitution or changes to their contents.

## Production and Verification Method — Praxeology

- **VER-001** — Executable check — For OBJ-010 use the first authorised candidate on an isolated desktop. Save work, restore the bundled frontend, restart and reopen the work. Verify the bundled identity and actual T3 access before any version change. Repeat after the upgrade with the prior desktop unavailable.
- **VER-002** — Comparison with a named reference — For OBJ-010 compare observed selections and restarts with DEL-06-03 findings for each installed pair. Test the mismatched old build first without loading, then the operator-approved new pair, bundled recovery and the reverified old pair. Repeat without the old desktop and check that no unverified substitute loads.
- **VER-003** — Comparison with a named reference — For OBJ-010 compare all saved copies against the pre-switch originals in both directions after every switch. Begin with DEL-01-04 cases and sample job records, methods and issues. Reopen them in their owning tools. Repeat with DEL-06-06 on the saved delivery job when available, checking the actual method revision and issued result.

The phase 7 bundled trial can run before an upgrade pair or the full
delivery cases exist. Report the stages separately on the PR that
exercises each one. A service fixture cannot prove desktop recovery.

## Governing Values and Decisions — Axiology

Restore useful access promptly while preserving the evidence behind
the work and the operator's control of selection.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-010, SOW-068, SOW-069 | REQ-001 | AC-001 | VER-001 | Bundled identity, saved work and access after each restart |
| OUT-001 | OBJ-010, SOW-069 | REQ-002 | AC-002 | VER-002 | Refusal before load and both recovery routes on identified installations |
| OUT-002 | OBJ-009, OBJ-010, SOW-070 | REQ-003 | AC-003 | VER-003 | Complete pre-switch selection compared with each recovered set, including the later job trial |
