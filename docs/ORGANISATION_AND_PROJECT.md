# The delivery organisation and its first project

**Proposed experience** · [Product requirements](PRD.md) · [Working with an agent](WORKING_TOGETHER.md)

A project manager has a request for a proposal to install two water-level
gauges. This is the team's first time using Chirality Project. The agent
knows something about delivering projects. It has yet to learn how this
team works.

## Start with the organisation

> **Agent** — Who would deliver this work? We can use a saved organisation,
> start a new one or copy one you've set up before.

> **Manager** — Start a new one called Field Team A. We're a small
> engineering firm. I price the work and a discipline lead checks it.
> We keep our procedures in the engineering document register.

> **Agent** — Where should a colleague look for each? Walk me through
> the last estimate you were comfortable issuing. What did the lead
> check, and who could send it to the client?

> **Manager** — Our guide is E2. The lead checks scope coverage, hours
> and rates. I can issue the offer. For field work we follow Q4, but
> the client sometimes appoints a witness.

> **Agent** — I'll include the estimating and review practices and
> references to E2 and Q4 in the draft profile. I haven't seen either
> document. For the gauges, I'll look for any witness requirement in
> the client's request. Who normally plans the site work?

The practitioner can start from conversation, a procedure or a permitted
example. Ask which practices are usual and what was exceptional about
that example. A person working alone can describe their own practice.
If a method is still being developed, help them work it out and mark
what remains undecided. Use their answers to choose the next question.

### What the team keeps

**The saved profile describes the organisation and points to materials
maintained elsewhere.** A useful draft for the manager would cover
the following ground. The examples illustrate what might emerge over
several exchanges.

| Subject | What a colleague should learn | Where to look |
| --- | --- | --- |
| People and responsibilities | What the team delivers, what it buys in and who usually prepares, checks and issues work | Organisation chart and delegations |
| Execution and scheduling | How the team divides work, plans field access and checks crew availability | Planning guide and resource calendars |
| Estimating and commercial practice | How effort is estimated, how quotations are used and who sets the offered price | E2, rate sources and commercial policy |
| Project controls and reporting | How the team measures progress, forecasts cost and workload, handles interfaces and changes, and decides what to report | Current practices, reporting examples and tools |
| Engineering standards | Which standards the team normally uses and how it handles departures | Standards register |
| Quality | How reviews are arranged, what is examined, how findings are resolved and what evidence the recipient needs | Q4 and applicable checklists |

For example, the manager might see this entry in the draft.

> **Field Team A · Estimating**
>
> The manager prepares the estimate. A discipline lead checks scope
> coverage, hours and rates. Source described by the manager — engineering
> document register, estimating guide E2. Contents and revision unconfirmed.

The job has a different question. *Which revision did we use for this
offer, and where did the rates come from?* The answer belongs with the
estimate. A profile alone cannot answer it.

Keep the first draft in conversation. On “Save this as our organisation
profile”, confirm the intended destination if unclear and save only the
requested profile, subject to [the file rules](WORKING_TOGETHER.md#what-a-request-changes).
Include enough detail to find the sources again. Distinguish a practice
reported by the manager from a procedure the agent actually examined.
Leave missing references visible. The organisation continues to maintain
its procedures, workbooks and rates in their usual places.

**Reuse** selects the same organisation for another project. **Copy**
starts an independent profile for another organisation. Show what would
carry over. Include only descriptions and references the recipient may
receive and the practitioner selects. Check the references themselves
for restricted information. Leave the original intact. A copied reference
confers no access to the material. The new team establishes who holds
each responsibility.

For instance, a second firm adopts the check against site identifiers.
Its client requires an external certifier. The team can draft the scope
and estimate the check while the appointment is open. Identify any
missing fee or lead time. Leave certification and any issue that requires
it pending. Reusing a checking practice cannot appoint the first firm's
checker or carry over an approval.

## What the agent brings

Use the [project ontology](PROJECT_ONTOLOGY.md) to recognise what the
practitioner is working on. Learn the organisation's conventions from
its people and materials. On each assignment, start with the relevant
scope, its needs and the work already in hand. A question about one
installation need not involve every discipline on the project.

## From the client's documents to a plan

Open the **individual project's root folder**. Its decomposition, scopes,
needs and records belong there. When saving the basis, identify the
organisation and the revisions of the sources used. Keep a retrievable
profile revision or describe the practices applied in the job record.

Suppose Field Team A later edits its profile so that small offers no
longer need a discipline lead's check. The estimating guide E2 stays
the same. A colleague reopening the gauge offer must still see that a
lead's check was required. To find out whether it happened, look for
the review evidence on that job.

If E2 itself changes, compare the revisions with the team before using
the new one. Preserve the earlier basis. If the old source is unavailable,
identify the affected assumptions and limits on repeating the estimate.
A job-specific exception stays on that job.

App's [Start an engineering project guide](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/frontend/desk/discoveryText.ts#L279-L287)
brings together five Skills from [Chirality Library 5.4.0](https://github.com/sgttomas/chirality-library/tree/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills).
Together these form the initial workflow for defining and setting up
an engineering project. The team can start from sources before there
is a decomposition. Preparing the basis and agreeing how to divide the
work make setup possible. A runnable T3 Workflow for this sequence
remains a separate possibility.

| Practitioner and agent | What helps |
| --- | --- |
| Examine the request, drawings and clarifications. Identify revisions, conflicts, open questions and the basis for an offer. | `prepare-sources-and-dbm` helps assemble a working design basis. |
| Trace objectives and scope items to packages and deliverables. Review gaps with the manager. | `project-decomp` guides the breakdown. After acceptance, `project-setup` helps establish the requested work in this job's root. |
| Establish what the recipient needs from each contribution. Identify the evidence and each distinct use of an input. | `scope-of-work` and `dependency-extract` guide the scopes and declarations of need. |

The manager can discuss the whole job in conversation. The agent
coordinating that conversation as `HELP_HUMAN` can select the source
preparation Skill and involve the appropriate roles for the other four.
The links below give the role limits for Library 5.4.0.

| Skill | Roles that can select it |
| --- | --- |
| [`prepare-sources-and-dbm`](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/prepare-sources-and-dbm/execution.json) | `HELP_HUMAN`, `HELPS_HUMANS`, `WORKING_ITEMS`, `TASK` |
| [`project-decomp`](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/project-decomp/execution.json) and [`project-setup`](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/project-setup/execution.json) | `WORKING_ITEMS` |
| [`scope-of-work`](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/scope-of-work/execution.json) and [`dependency-extract`](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/dependency-extract/execution.json) | `TASK`, `WORKING_ITEMS`, `HELPS_HUMANS` |

Creating files requires a request covering them and the necessary
permissions. On an existing job, establish what is already usable
and resume there. The team can develop estimates and plans with its
chosen instruments as soon as it has sufficient grounds for the intended
use. [Try the gauges](TWO_GAUGES.md).

## The project environment

Once setup is complete, every contribution has a place in the project
decomposition. This is the proposed layout for a **new engineering job**.
The example shows one deliverable. The same arrangement applies to each
deliverable in each package.

```text
project-root/
├── skills/
├── tools/
├── workflows/
└── execution/
    ├── _Decomposition/
    └── PKG-01/
        └── DEL-01-01/
            ├── ScopeOfWork.md
            ├── deliverable.yaml
            └── Work/
```

**Inside a deliverable.** Read `ScopeOfWork.md` for the purpose,
boundaries and criteria. Read `deliverable.yaml` for the inputs the
recipient needs and their conditions of use. Each engineering deliverable
gets **`Work/`**. The team chooses how to organise its calculations,
working papers, drawings and other materials there.

Shared sources and issued records can stay where the team maintains
them. For a [room model](PROJECT_ONTOLOGY.md#who-checks-that-the-engine-can-come-out)
in the firm's design system, identify who maintains it, where to find
the current model and which revision each recipient used. An ordinary
copy in `Work/` leaves the original current. Only a
[requested transfer](WORKING_TOGETHER.md#1-prepare-the-offer--p01p04)
makes the verified copy the sole working source. Preserve the team's
arrangements when entering an established job.

**Across the project.** As a method proves useful, the practitioner
can keep a local Skill in `skills/`, a reusable calculation or other
instrument in `tools/`, or a workflow definition in `workflows/`.
A planner might develop a workload calculation in the schedule
deliverable's `Work/` and later ask to make the operation available
to other leads. Keep the reusable operation in one place. The case,
inputs and report still belong to the contributions that use them.
The team decides whether anything should travel to another project.

### What setup must provide

| Convention | Engineering projects served by Chirality Project | Software projects |
| --- | --- | --- |
| `Work/` under each deliverable | Provide it for materials developed under that scope. | Code and tests can remain in the product's own source tree. No new `Work/` requirement. |
| `skills/`, `tools/` and `workflows/` at the project root | Provide all three places for local reuse. | The same need applies to all three. |

The software column records a shared setup need for Chirality Library
to consider. This proposal changes no other project's setup.

The [Library 5.4.0 entry convention](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/project-setup/resources/project-entry.md#the-surfaces)
names `skills/` and `tools/`. It gives no standard home for `workflows/`.
The [preparation helper](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/project-setup/resources/current-project.md#structural-preparation)
creates the deliverable directory and initial declaration. It leaves
out `Work/`. Chirality Project proposes to restore the [earlier
`Work/` convention](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/docs/alignment-manual/Chirality_in_Practice_Edition_3.md#a-production-contract)
for engineering deliverables so that working materials can live beside
the scope they serve.

Git omits empty folders from a fresh checkout. When the team requests
setup again, restore the missing folders. Flag any expected files
that are missing. Creating an empty folder cannot recover those files.

The project's entry instructions should lead a new participant to
the methods the team has chosen. If a local Skill and a Library Skill
share a name, identify the intended source and version before use.

Queries and checks of current work should use only the project's live
declarations and scopes. An example saved in `Work/` may include a
historical `deliverable.yaml`. The [5.4.0 reader](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/tools/deliverables/cli.py#L112-L150)
can count a different ID as another deliverable. With the same ID, it
can keep the example, reject the live declaration as a duplicate and
return a partial answer that omits a real dependency. When run across
a project, the [boundary check](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/tools/scope_of_work/check_boundary_owner_resolution.py#L242-L247)
can also include an example's `ScopeOfWork.md`. Check which sources
were used before relying on the result. Discard a partial answer
returned with an error.

Treat `workflows/` as a place for source. Keep unapproved drafts
outside watched locations and loaders. A host can evaluate code on
save. Check the destination before writing. Loading, enabling and running
an executable Workflow each need the applicable authority. See the
[Library's authoring guidance](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/create-workflow/SKILL.md#before-host-evaluation).

### Working within the decomposition

Agent 0 (`HELP_HUMAN`) maintains the purpose and continuity of the
project with the human. A Type 1 agent (`HELPS_HUMANS` or
`WORKING_ITEMS`) owns an undertaking in its own top-level thread
and integrates its result. A Type 2 agent (`TASK`) carries out a
bounded assignment and returns it to the caller without delegating.

The practitioner can steer directly or develop a workflow with the
team. When a particular contribution needs clarification,
[`define-work`](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/define-work/SKILL.md)
can help. An existing brief or a conversation may suffice.

A new input may require a revised calculation while leaving the scope
and the need unchanged. Use [bounded reconciliation](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/bounded-reconciliation/SKILL.md)
to compare the result with the affected scopes, criteria and conditions
on its use. Correct a stale description within authority. A shortfall
in the work still needs repair.

When the team changes the project definition, identify whether the
DBM, the decomposition or both need revision. Library 5.4.0 provides
`prepare-sources-and-dbm` for the working design basis and
[`scope-change`](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/scope-change/SKILL.md)
for a `WORKING_ITEMS` agent to amend the accepted decomposition.
Coordinate them where the decision affects both. Preserve existing
commitments until the responsible people change them.

### Does the handover work for the operator?

Suppose the gauge order calls for a data handover. The firm's **quality
assurance** practice arranges an independent examination before issue
and provides a way to resolve findings. Its **quality control** includes
checking each site identifier, reading and unit against the test records.

**Verification** can show that the data match both test records exactly.
For **validation**, suppose the operator needs to know where the water
surface is higher. Inlet reads 1.2 m and Outlet 0.9 m above their respective
local zeros. If Outlet's zero is 0.5 m above Inlet's, the water at Outlet
is actually 0.2 m higher. Without the relationship between the zeros,
the operator cannot tell from the two readings.

Confirm the intended use, who can supply the reference elevations and
whether obtaining them is in scope. Trace any extra work into cost and
time. This variation leaves the original worked example unchanged.

### What should survive a pause?

During initiation, an optional T3 Workflow could present the proposed
breakdown for a manager's decision, keep track of which revision they
examined and return to the affected scopes if the brief changes. Accepting
the breakdown alone gives no instruction or authority to write job files.

Later, a Workflow could carry the question about site access from the
planner to the manager and wait for an answer. On resumption, identify
the job and earlier sources, read the current notice and recheck the
affected work. In the [gauge forecast](TWO_GAUGES.md#try-to-break-the-answer),
moving expected access from day 14 to day 15 moves handover from day 16
to day 17 and increases continuous hire by 100 USD. Replaying the earlier
answer would miss both effects. Neither date grants access.

With Workflows off, a colleague can use the saved job records and the
outstanding question to do the same check. A draft left only in chat
has no such guarantee.

The Library's [Workflow authoring Skill](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/create-workflow/SKILL.md)
guides development. Running a Workflow requires an authorised program
on the T3 host. App's [restart test](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tests/workflow-restart.ts)
uses local variables to distinguish a stored observation from a fresh
one. The profile, full route and workbook recovery still need to be
demonstrated.
