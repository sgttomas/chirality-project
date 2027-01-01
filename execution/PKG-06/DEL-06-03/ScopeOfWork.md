---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-06-03
package_id: PKG-06
decomposition_basis: execution/_Decomposition/DECOMPOSITION.md
project_scope_refs: [SOW-066, SOW-067]
package_objective_refs: [OBJ-010]
---

# Check a candidate before selection

## Purpose and Objective Traceability

The desktop lead gives the operator grounds to refuse an incompatible
or changed frontend before loading it. This is the preselection part
of OBJ-010 under [Choosing and recovering a frontend](../../../docs/PRD.md#choosing-and-recovering-a-frontend).

## Deliverable Definition — Ontology

- **OUT-001** — A local check in MOD-13 with refusal cases. Define IF-25 for the results of App's IF-05 verifier and the separate Project binding check.
- **OUT-002** — Findings for the operator identifying the exact build, access, change authority and T3 reporting and sharing choices.

Keep IF-25 in step with the selected verifier and installed desktop.
At [selection A](../../_Decomposition/DECOMPOSITION.md#product-structure)
App checks a macOS application bundle with PlistBuddy. The product
check belongs in `tools/verify/`. Development tests stay outside it.
Other platforms need evidence under Q-06. A matching digest establishes
integrity relative to its source. It cannot authenticate the builder or
decide whether to trust Project.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Before asking for trust, verify both outputs against the independently retained inventory digest. Check the separate IF-23 binding and IF-24 identity against the independently selected App and Project revisions, Library edition and actual desktop.
- **AC-001** — A matching pair can be presented for inspection. Missing, changed or mismatched evidence for either output, the inventory, the binding, desktop identity or version prevents selection without loading the candidate.
- **REQ-002** — Let the person responsible for the desktop inspect and decide separately for this Project build, even if they trust App.
- **AC-002** — Before selection the operator can identify the source, version, builder, access and who could later change the resolved location. They can inspect host reporting and sharing choices and decline without changing the active frontend.

## Production and Verification Method — Praxeology

- **VER-001** — Executable check — Start with a matching pair and require a positive finding without loading it. On disposable copies vary one web asset, offline file, inventory, digest or binding at a time. Withhold the retained digest or binding. Try a replacement inventory against the original digest, a well-formed wrong App or Project revision, a different Library edition and a wrong bundle or version. Require refusal in each case and observe that no candidate loads.
- **VER-002** — Comparison with a named reference — For OBJ-010 compare the actual installed bundle identifier and version, independently selected sources and retained digest with the verifier inputs and returned findings. Verify an old build against the upgraded desktop without loading it. A supplied version string or sample alone cannot demonstrate installed compatibility.
- **VER-003** — Judgment by the desktop operator — Check the findings against the known builder, permissions, resolved path and actual host settings. Identify who could replace the files after trust. Decline a verified build and confirm the prior selection remains active.

Use samples for repeatable phase 6 refusals. The installed comparisons
require the corresponding isolated desktops. DEL-06-04 carries the
combined recovery trial.

## Governing Values and Decisions — Axiology

Make the trust decision easy to examine while preserving the operator's
choice. A failed or incomplete check must never result in a load.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-010, SOW-067 | REQ-001 | AC-001 | VER-001, VER-002 | Matching control and isolated refusals, including installed identity and absence of loading |
| OUT-002 | OBJ-010, SOW-066 | REQ-002 | AC-002 | VER-003 | Operator can explain access, find host choices and refuse the build |
