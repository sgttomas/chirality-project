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

These four questions describe the general project ontology. The agent
should use it to understand the team's language, even when the team has
never used a formal breakdown.

**What constitutes a project?** People undertake a bounded effort for
a purpose under particular conditions. Identify the intended results,
who needs them, who is undertaking the work and the constraints on
delivery. A project can be under consideration before anyone has
committed to deliver it.

**What constitutes scope?** Scope sets the bounds of the results and
work under consideration. It identifies inclusions, exclusions, interfaces
with others and points still to settle. Trace each to its source or
assumption. “Supply two gauges” leaves open who installs them and who
provides access.

**How does the work fit together?** An objective identifies a condition
for success. A commitment identifies what someone has undertaken to do,
for whom and under what conditions. Packages organise scope. Within a
package a deliverable is a contribution with a responsible party and a
result someone can use. Several deliverables can serve one objective,
and one deliverable can serve several obligations. Activities produce
or check those results. They take time and use resources such as people
and equipment. Sharing one kit across two sites can make an otherwise
plausible pair of dates impossible.

**How do a deliverable, its scope of work and its dependencies relate?**
The scope of work states the contribution, its purpose, boundaries and
criteria for adequacy. A dependency says what the receiving deliverable
needs, from whom, for which use, when and in what condition. A drawing
may suffice for layout while its certified revision is needed for issue.
The receiver can identify both needs before the supplier agrees to
either. Establish separately what was promised, what was received and
whether it can be used.

The practitioner and agent decide together how to represent this team's
execution philosophy in a calculation, what carries through an award
and what counts as a change. The job's sources and circumstances matter
to each answer.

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
The team uses the Skills available in its selected published edition.
Here is how the proposed experience could build on that guide.

| Practitioner and agent | What helps |
| --- | --- |
| Examine the request, drawings and clarifications. Identify revisions, conflicts, open questions and the basis for an offer. | `prepare-sources-and-dbm` helps assemble a working design basis. |
| Trace objectives and scope items to packages and deliverables. Review gaps with the manager. | `project-decomp` guides the breakdown. After acceptance, `project-setup` helps establish the requested work in this job's root. |
| Establish what the recipient needs from each contribution. Identify the evidence and each distinct use of an input. | `scope-of-work` and `dependency-extract` guide the scopes and declarations of need. |
| Estimate the work, including the checks. Relate hours and purchases to activities, book resources, test dates and reprice duration-dependent items. | Use the team's methods and instruments. Project should connect and check the estimate and schedule in both directions. [Try the gauges](TWO_GAUGES.md). |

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
and resume there.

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
