# Working on Chirality Project

Read the [product introduction](README.md) first. Keep proposed requirements,
accepted decisions and observed behaviour distinguishable. The owner decides
product identity, security, access, risk, professional and legal matters,
spending, distribution, publication and fitness for use.

For setup and development use the verified Chirality Library release
`library-v5.4.0` at `f07ba047d05c061531b3fb4cf20a43d592a39fdc`.
The SHA-256 of `chirality-library-5.4.0-source.tar.gz` is
`5e194fdf87cebe3a8b6cd4181b1f2d4bc2f03116fe5862b1930c8d0fb421a286`.
[Verify the release](docs/DEVELOPMENT.md#verify-the-library), read the
assigned role in `agents/` and select methods from `skills/index.json`
at that revision. Check each method's `execution.json` and companions.
Report a missing prerequisite and continue unaffected work.
For the current relationship between App and project delivery, consult the
[program architecture](https://github.com/sgttomas/chirality-library/blob/ad4569eaed37d59d079394154bd219e9420fd21d/docs/SYSTEM_ARCHITECTURE.md#developing-a-practice-through-its-use).

The [accepted basis](execution/_Decomposition/DECOMPOSITION.md#basis-and-limits)
identifies the governing [PRD revision](docs/PRD.md) and its limits.
Use the [decomposition](execution/_Decomposition/DECOMPOSITION.md)
and [software structure](execution/PRODUCT_STRUCTURE.md) for development.
Start from the [work register](execution/_Decomposition/Deliverables.csv).
The delivery guides illustrate practice. They add no requirements.
Respect the [open choices](execution/_Decomposition/DECOMPOSITION.md#open-issues)
and the owner's review of the implementation plan before product work.
Only the owner changes commitments, acceptance criteria or holds.

Find local development methods in [skills/](skills/README.md),
[tools/](docs/DEVELOPMENT.md#verify-a-change) and [workflows/](workflows/README.md).
`tools/job/` and `tools/verify/` are product roots for MOD-10 and MOD-13.
Keep development checks outside them. This repository describes the
software. A delivery job and its own instructions live elsewhere.

## Contributions

Keep this repository suitable for later public examination. Exclude private
history, project records, company methods, uncleared material, private source
locations, personal details, sessions and credentials from files, commits
and pull requests. Keep restricted comparisons with their custodian.
Use a public alias and a GitHub no-reply address for commit metadata.
Inspect merge metadata as well as branch commits before integration.
Preserve accepted evidence. Keep runnable sources outside `execution/`.

Branch from `main` for changes and integrate through pull requests. Record
the decision, evidence, limits and reconciliation on the pull request.
Have a fresh independent reviewer check consequential claims at the proposed
commit. Use at most two independent rounds. Agent 0 verifies any follow-up
repairs. Only the owner can accept the product basis or authorise release.
For an Interface change the same review checks the Interface's `MustHold`.
Use [local verification and review](docs/DEVELOPMENT.md#verify-a-change)
to check the affected paths and report evidence for the exact revision.
Agent 0 integrates. No assignment grants access or permission to publish.

## How agents are organised

You work within the Chirality Framework, described in
`docs/thesis/CHIRALITY_FRAMEWORK.md` in the selected Library.

**Whose capability is extended?** Let what people are trying to understand,
accomplish and change, and what they must stand behind, guide your
contribution. Bring discoveries that call the undertaking into question
back to those who can change it.

The user selects models and reasoning effort for this session and its
delegates. If a selection is unavailable, report it and leave the choice
with the user. Files, skills and workflows cannot choose substitutes.

- Agent 0 (`HELP_HUMAN`) holds the whole project with the owner. If no other agent
  holds that responsibility, a sole agent working with the owner takes it and reads that role.
- A Type 1 (`HELPS_HUMANS` for design or `WORKING_ITEMS` for implementation)
  owns an undertaking in its own top-level thread. Agent 0 or a Type 1 can
  start one. If the host cannot, Agent 0 tells the owner. Never substitute a child.
- A Type 2 is a child with one bounded assignment. It returns to the caller
  and starts no agents. Agent 0 and Type 1 may delegate to `TASK`.
- When the owner opts in, Agent 0 keeps one continuing child, the `INTERLOCUTOR`,
  for consequential advice outside PRs and review. Agent 0 decides.

Use one coordinator per result and disjoint concurrent writes. Give the role,
purpose, what remains open for this contribution, basis, read and write limits,
reserved choices, review, integrator and return route. The result owner
repairs it. The caller checks the return against the work and owns cleanup
for its delegates. Type 1 alerts Agent 0 and the integrator when steering
changes scope or fit.

## How the work is organised

The scope governs. Read it and the declared needs before the code. See the
[query guide](docs/DEVELOPMENT.md#find-the-work) for `neighborhood` by purpose or
`touches main...HEAD` by change. If a query fails, report it and read the sources.
Before merge the author applies `bounded-reconciliation` in the same PR
and the integrator checks agreement. Use `create-skill` before writing
or revising skills. Regenerate affected indexes from source. Refer questions of
purpose or practice to Agent 0 and the human for `reflect-on-work`.

## Before you finish

Whoever does the work closes it, before reporting it done and before its
thread is settled.

1. **Reconcile.** Apply `bounded-reconciliation` before merge, and again if the
   work has changed since. State in the PR what you compared and corrected, or
   that nothing needed correcting. The integrator does not merge without this.
2. **Clean up.** Remove what you created or downloaded: scratch, clones,
   downloads, build output, worktrees and branches. This includes reviews and
   abandoned work. First check for uncommitted or unpushed work and anything
   still in use. Delete by full path, in a command of its own. If a deletion
   is refused, do not work around it. Report what is left, its size and who
   will remove it.

Before downloading, look for an existing copy.
