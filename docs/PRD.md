# Chirality Project

**Proposed product requirements** · [Work with an agent](WORKING_TOGETHER.md) · [Try the two gauges](TWO_GAUGES.md)

A project manager has priced two installations. The client accepts both,
replaces a demonstration with a data handover and keeps the deadline.
The engineer wants a specialist to perform the tests. Which parts of
the offer can the team still count on? Can they deliver on time, and
what will it now cost?

Chirality Project helps project managers and engineers develop their own
way of answering those questions. They can build a proposal, work out
how to execute it and use that work throughout delivery. A colleague
taking over should be able to find the grounds for an answer, challenge
the method and make another plan.

The first usable outcome starts with the delivery organisation and runs
from a proposal through award to the assessment of a change. It includes
the effect of that change on a dated forecast. Recurring controls, formal
change administration and completion extend the same work later.
The requirements below describe
proposed outcomes. The worked example illustrates them using invented
records. The [interaction walkthrough](WORKING_TOGETHER.md) illustrates
P10 with example files and exchanges. Teams choose their own names and
working formats.

## What Project adds to App

At the [examined App revision](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/README.md#ask-about-a-workbook)
people can compare saved workbooks and quote cells into a draft message.
The quote records what was shown. It omits the project revision and case.
A stored formula result may be stale. T3 Code hosts conversations and
optional executable Workflows. The selected published edition of
[Chirality Library](https://github.com/sgttomas/chirality-library)
supplies the Skills. Use the methods and limits of that edition.

**Project helps a team develop its own project delivery system.** The
team can reuse what it knows about delivering work, establish what
applies on a particular job and connect decisions to their effects. The
person who changes a count can find which estimate allowed for it, what
activities use the effort, which dates might move and who relied on
those dates. Starting at a threatened milestone, the planner can go
back to the affected work, constraints, quantities and assumptions.

The [program architecture](https://github.com/sgttomas/chirality-library/blob/91ecb08119ae2d12d7ed95b9599e0e5dec1b76b2/docs/SYSTEM_ARCHITECTURE.md)
proposes building on App. The following division describes the intended
experience. It assumes no new feature in App.

| Where the work lives | What the practitioner should be able to do |
| --- | --- |
| The organisation profile | Describe the delivery organisation and point to its practices, tools, standards and quality procedures where the team maintains them. Reuse the profile across jobs. |
| The job's root folder | Keep this project's basis, decomposition, scopes, dependencies and working records together. Identify which practices and revisions apply. Refer to authoritative records in their owning systems. |
| Chirality Project | Use the application to bring these practices and the Library's methods to a job, trace work into estimates and schedules and check the results. The product repository builds the application. Profiles and jobs stay outside it. |
| App | Select what to discuss, develop a method or view with an agent and examine a proposed change in context. Keep a custom view as a project file or separate program. |

Start with a worksheet, a written method or an existing tool wherever it
serves. A spreadsheet can calculate hire days. A comparison can show that
two work order cells changed. Establishing whether each site was assigned
the right order also needs an independent source of that relationship.
Rechecking thousands of such assignments, booking shared capacity and
reproducing a forecast are good uses of maintained software. Each major
addition should identify who needs it, what they tried and which failure
it addresses.

## What the first job needs

P01–P12 form the proposed first scope. The
[project ontology](PROJECT_ONTOLOGY.md) remains open for examination.
Start with what constitutes a project and its scope, how objectives,
commitments, packages, deliverables, activities and resources relate,
and how each deliverable relates to its scope of work and dependencies.
Test these ideas against the team's own terms, records and decisions.
Teams can keep their own terms and file layouts.

The practitioner and agent work out how the execution philosophy affects
the estimate and schedule, what carries through award and what constitutes
a change in this job. Project must let another person follow those choices,
check their grounds and calculate their consequences.

| Work | Start with | What Project should provide beyond that |
| --- | --- | --- |
| Organisation and job basis (P01) | Conversation, the team's procedures and examples, the selected Library edition and the job's sources | Let the team set up, save, reuse or copy an organisation profile. Identify the practices used on each job and surface conflicts. |
| Decomposition, scopes and needs (P02–P03) | Library methods and the team's registers and documents | Reuse register queries. Check identities, revisions, coverage and distinct uses even after rows move. Leave the adequacy of a technical input to its recipient. |
| Estimate and plan (P04–P06) | Editable formulas, quotations, planning assumptions and existing calculation tools | Maintain checks from priced work to bookings and back. Reuse labour calculations and capacity scheduling where qualified. A worksheet can add a purchase or calculate hire on the verified span. |
| Proposal, award and methods (P07–P08) | The issued documents, a correspondence table and separately saved cases | Check for missing or double allocations and replay the identified calculation. The team explains why an obligation survived, changed or ended. |
| Working in App and ordinary tools (P09–P11) | Conversation, existing file previews, Library Skills and the job's revision and approval procedures | Check the subject and inputs and expose stale evidence. Show drafts in conversation. On request, prepare a result the person can reopen. Keep authoritative actions in the responsible system. |
| First assessment (P12) | A dated worksheet and the organisation's own records | Recalculate the affected plan, reconcile charges, identify exposed commitments and compare a proposed decision with the unchanged approved position. |

The maintained calculations and checks can be small programs callable
from the team's tools. A new editor, automated approval service or
common database has no demonstrated role in this first job.

## From the offer to the work

**P01 · Establish the organisation and the job.** Start with the
[delivery organisation](ORGANISATION_AND_PROJECT.md). Use a saved
profile, enter a new one or create one by copying another. When there
is no profile, begin onboarding in conversation. Let the practitioner
save the description and references for later use. The team maintains
the referenced materials elsewhere.

Cover who does the work, execution and planning practices, estimating
methods, standards, commercial policies and how the organisation manages
quality. Include quality assurance, quality control, verification and
validation. A copy has its own identity. Carry only the descriptions
and references selected and permitted for reuse. Recheck applicability
and access. Appointments, approvals, job records and exceptions stay
with their source.

Use the [onboarding subjects](ONBOARDING.md#what-the-organisation-does-and-what-this-job-needs)
as prompts, including the team's planning, control, quality and commercial
records. The practitioner can introduce any other subject. Use a real
entry or example to propose which practice, project, scope, result or
need it concerns, who relies on it and why. Distinguish a reusable
practice, a job-specific fact and evidence for a claim. Show several
uses of one source where relevant. Let the practitioner correct the
interpretation or add a relationship in their own terms. Revisit the
affected uses after a correction. Keep uncertain uses open. No particular
set of registers is required to begin.

Then start from the brief or enter a job in progress. Identify the job
root, sources and revisions, applicable practices, assumptions, exclusions,
constraints, outstanding decisions and people responsible. Reconcile an
existing job's own identifiers and issued positions first. Retain a
retrievable profile revision or the applicable practices with the job,
alongside the source revisions used. Preserve the basis for each result
when the profile or a referenced source changes.
Show missing or conflicting evidence and which uses depend on resolving
it. Repeating setup must preserve local work and flag conflicts.

For a new bid, show the work the sources support, where assumptions
enter the first estimate and schedule, and which questions matter next.
When joining a live job, start from the decision and date in question.
Distinguish what has been issued, authorised, performed, forecast or
proposed. Follow evidence back to its source. The first scope uses
existing records for planning and assessment. Recurring controls and
change administration remain under P13–P14.

Let people and agents follow the work from sources through decomposition,
scopes and dependencies to the estimate and schedule using the available
Skills. An authorised T3 Workflow can help coordinate handoffs and waits.
Keep the work usable without that Workflow. On resumption, check the
current sources before using earlier answers.

**P02 · Define the contribution.** Relate each objective and scope item
to the packages and deliverables that address it. A scope of work says
what the recipient needs, who is responsible and what will demonstrate
adequacy. Let the team find unassigned scope, overlap and work with no
agreed basis. A useful partial estimate can precede a complete plan.
Show its coverage and the limits on its use.

Where the team uses a work breakdown structure, control accounts or
different groupings for engineering and procurement, show how each
relates to the work. Preserve the team's identifiers and the basis for
each match. Flag gaps before assigning a responsibility, charge or date.

**P03 · Describe a need from the recipient's side.** Retain the input,
supplier, particular use, condition and timing. Preliminary dimensions
may support layout while final issue still needs certification. Keep
the uses distinct through reordering. Show separately what the supplier
has undertaken, what arrived, whether it is adequate and who may
authorise use. Where a need affects the schedule, show the activities,
release condition and reason for the link. A link alone cannot establish
a promise or grant permission.

**P04 · Cost the proposed work.** Let the estimator choose how to derive
quantities, effort, rates and allowances. Support internal labour,
quoted or purchased items and charges that depend on duration in the
first job. Show units, currency, time basis, sources, assumptions and
rounding. Reconcile contributions to totals, including shared items,
repeated work and omissions. Cost and client price have separate grounds.
A quote covering two sites may be valid in total even if no site split
or labour profile is known.

**P05 · Test the team's execution choices.** Turn the
team's chosen sequence, release rules, calendars, crew limits, resource
availability and priorities into a dated plan. Show the effect of logic
alone and of finite capacity. Identify waits, conflicts, unserved work
and dates at risk. A practitioner can compare changing the sequence
with changing the resources and inspect the bookings behind each date.
Reprice time-dependent charges on the resulting spans.

**P06 · Reconcile work across representations.** An estimate line may
fund several activities. An activity may draw on several lines. Check
coverage, amounts, units and assignments in both directions against
the intended scope. Expose missing or duplicate portions, including a
required check left unfunded after a split. Allow a supported purchase
without invented labour hours. If the team cannot establish a mapping,
retain the gap and qualify the affected result.

**P07 · Issue an offer and reconcile the award.** Assemble the proposed
scope, exclusions, execution assumptions, estimates, price, resources,
dates and dependencies. Identify which premises still need commitments.
Preserve each issued version. At award, help the team compare the two
positions in both directions and explain which work it considers
retained, changed, removed, added or unresolved and why. Let practitioners
split or combine work, change the performer or change estimating methods
without losing what was offered or agreed. Distinguish an award change
from a subsequent internal choice. Require separate evidence for an
authorised budget and schedule baseline, with their effective dates.

## How a result earns reliance

These requirements apply throughout delivery.

**P08 · Keep a method open to revision.** Supply usable starting methods
and known examples. Let a practitioner change a rule, such as the basis
of effort or which eligible task gets a scarce crew, and try it in a
separate case. Recover the earlier result and identify which inputs,
method versions, policies and calculation components produced each
answer. Compare an input change under one method and a method change
on unchanged inputs. Keep limits on replay visible. An experiment leaves
the last usable plan intact.

**P09 · Use the team's instruments.** Start with editable workbooks and
ordinary project records. Identify the owner, location, revision and
meaning of each relied-on input. Show whether a value was observed,
calculated or assumed, with evidence of relevant refresh and
recalculation. A saved number alone cannot establish that the calculation
is current. Flag changed meanings even when amounts agree, or identify the unverified
connection. Let people use the job's existing systems without maintaining
the same fact by hand in two places.

**P10 · Work directly and with an agent.** Show the first draft in the
conversation. “Revise the estimate” or “update the execution plan” gives
the person an answer to inspect and refine there. Leave the job files
unchanged until the person explicitly asks for a file or an edit to one.
An initial request can itself name that file operation. Creating a copy
leaves the original intact. If the target or revision is uncertain,
resolve it before writing. Identify what was saved, what stayed
unchanged and any work the person must finish in the owning program.

Use App's existing files and previews for the first job. Introduce a
dedicated Project panel only if a demonstrated gap warrants a separate
decision. No live selection, unsaved workbook view or embedded dashboard
is assumed.

Whether in conversation or a requested file, tie the result to the job,
subject, source revisions, selection, method and any saved case used.
Distinguish a premise supplied in the message from a saved input.
If the case exists only in the conversation, describe it as a trial.
A person can open or quote a saved result and compare it with the
current work. If
context is missing or changed, obtain the intended record before relying
on the answer. A late reply about an earlier case must stay identifiable
after a switch.

A person with the requisite files and tools can inspect the basis,
revise a premise, calculate and investigate the result
with App and agents closed and without a development environment.

**P11 · Protect decisions and recover work.** Identify who may propose,
perform, authorise, reverse and rely on an act. Use the applicable
authority at the point of effect. A Skill, quotation or completed
Workflow grants no approval. Where authority cannot be established,
limit the operation to permitted examination or a proposal. Preserve
originals and issued records. Carry only material the recipient may
receive. Work must remain recoverable after a change of host, personnel
or conversation.

For the first assessment, Project reads the approved position and
prepares a separate proposal. The project manager acts in the system
that owns the budget. If a local check stops, reopen the assessment,
preserve intervening edits and check the decision against that system's
record. Leave an unconfirmed outcome open. Identify each confirmed order
and count it once in comparisons from its effective date. Preserve the
original baseline and earlier reports. Project neither submits nor
retries a budget change in this first scope.

## From a change to completion

**P12 · Assess a change at a reporting date.** Start with a notice or
finding. Establish with the team which position it might affect and
on what grounds. Trace the effects through scope, intended uses, cost,
remaining work, resource availability and dates. Reconcile incurred costs and
commitments with the remaining estimate, counting each amount once.
Compare the forecast with the plan, approved budget and contractual
dates. Distinguish an expectation from permission to act, technical
acceptance and commercial entitlement. Keep a pending effect in the
forecast when that is the team's best expectation. Show what each
possible decision would change.

The next capabilities extend the first assessment into continuing
administration. The first demonstration should expose the records they
will need.

**P13 · Maintain controls.** Reconcile dated actuals, quantities,
progress under a stated credit rule, remaining work and the time-phased
forecast. Leave missing returns unknown. Account for outstanding orders,
corrections and disputes. Explain movement against both the prior report
and the applicable approved position. Preserve issued reports when later
evidence changes the outlook.

**P14 · Manage a change through its disposition.** Follow a technical,
operational or commercial change from origin through assessment,
authorisation, implementation and verification. Identify affected work
already performed, pending decisions and responsibility for residuals.
Apply the authorised extent once, including partial approval or
rejection. A technical release, an internal funding decision, a
contract amendment and an instruction to proceed can happen separately.
If automated application is later authorised, determine what took
effect before any retry. Preserve unrelated edits and keep an uncertain
outcome open.
Keep unrelated work moving while a decision waits.

**P15 · Close and hand over.** Reconcile delivered and accepted scope,
remaining balances, commitments, changes and continuing obligations.
Identify what prevents closure and who has agreed to receive outstanding
work. Let a successor recover the applicable evidence and methods and
identify what they cannot repeat. A package can close before the job
where the governing terms allow it.

## What to preserve and how to examine it

Preserve the meaning of scope, work units, receiver needs, releases,
allocations and commitments when adapting tools. In the first job,
retain direct labour pricing, network construction, resource levelling,
staffing comparisons, explanations of dates and costs, and repeatable
calculations. Assess existing implementations together with their
checks before replacing any of them. Prior private reference results
are unavailable here. Reuse is conditional on a permitted comparison
or an independently established answer, and on distribution rights.
For unchanged behaviour, compare contributions, allocations, dates,
capacity, refusal cases and reproducibility under the same inputs and
policies. Keep existing uncertainty and staffing search methods for
separate qualification. Running simulations or optimising a roster is
outside P01–P12. Where simulation is later used, identify the population, seeds,
sampling method and unresolved runs. Distinguish a forecast percentile
from the probability of meeting a commitment. Investigate discrepancies
before relying on a replacement.

The first exercise uses one currency, one calendar, a fixed crew
arrangement and explicit hires. It need not implement a general
purchasing system, a common server, a new workbook editor, a dedicated
desktop or a catalogue of dashboard components. Teams can organise
their existing files by basis, scope, estimate, schedule, cases,
progress, change or completion as useful.

| Examination | What would count against the design |
| --- | --- |
| Start with no organisation. Save a profile, use it on a job, then copy it for a different organisation. Change a referenced procedure and require an external certifier on the second job. | The copy alters the original, imports private job material, confers authority or silently revises the first job's basis. The second job claims certification without evidence. |
| After the offer, edit only the original profile to remove a review requirement. Leave the referenced procedures unchanged. Reopen the offer with a colleague. | The earlier review requirement disappears or the colleague mistakes the requirement for evidence that the review happened. |
| Start a bid with a brief and a prior example. Add an unfamiliar record, then correct one interpretation. | The team must complete a fixed intake, an old appointment carries over, the correction misses an affected use or the record has to be duplicated. |
| Join the [gauge job](ONBOARDING.md#joining-a-project-in-progress) with one order across two sites. Replace the Inlet accrual with its matching invoice. Compare a pending extension with a later partial grant. | The same charge counts twice, the forecast changes merely because an invoice arrived, or an action, request or partial grant changes the deadline beyond its authority. |
| Check a handover against the test records, then try to use it to compare two elevations measured from different local zeros. | Correct transcription is taken as evidence that the operator can make the comparison. |
| Pause while waiting for access information. Revise the source and resume, with and without a Workflow. | The old answer passes for a fresh calculation, an unrelated result is discarded or the team needs a running Workflow to recover the saved work. |
| Develop the [two gauges](TWO_GAUGES.md) from the offer through a changed forecast. Reorganise the work at award. | Balanced totals conceal different obligations, double counting or an impossible booking. |
| Ask for two draft revisions in conversation. Then request just one case as a new file. Inspect the result with App's existing file views and reopen it in the owning tool. | A draft changed job files, an unrequested case was saved, the original changed, or the requested result can only be understood in the original conversation. |
| Reorder a register and move workbook rows. Keep a stale result, withdraw one supporting input and then restore it. | A different use is silently selected, an unsupported value appears current or the remaining supported work is lost. |
| Hold inputs fixed and change one rule, such as the hire terms in the example. Restore the old case. Change focus while an explanation is pending. | The two results cannot be reproduced or the explanation follows the wrong case. |
| P11–P12. Interrupt a local check, edit an unrelated note and reopen the assessment. Withhold external confirmation, then supply two copies of the same confirmed order. Compare dates on either side of its effective date. | An unconfirmed decision appears settled, the order counts twice or too early, the baseline or earlier report changes, the note disappears or Project writes to the budget system. |
| For any later P14 automation, interrupt an authorised update immediately before and after its effect. Repeat with an unrelated edit and a partial decision. | A retry duplicates the effect, exceeds the authorised extent, loses other work or treats an uncertain outcome as settled. |
| For P13–P15, correct a return after issue, partially authorise already started work and try to close a package while a residual is disputed. | Yesterday's report changes, the same work is charged twice or responsibility disappears at handover. |
| Hand a second team a job with a lump-sum subcontract and fixed weekly appointments. Let them use their own files. | They must invent labour, inherit the first team's rules or recover the author's conversation. |

For **fitness in use**, observe a team setting up its organisation
profile and reusing it on a second job. See which questions it can
skip, which references it can still follow and which practices it
needs to reconsider. Ask the team to introduce something outside the
prompts, correct the agent and explain where that correction matters.
Observe a project manager and engineer preparing
and defending a proposal, a planner revising the work after award and
a colleague continuing it without the original agent. Compare their work
with their usual tools given the same information and assistance. Ask
what they had to re-enter, which disagreement they discovered in time
and which decision they would stand behind. Observe an actual reporting
cut, change and handover before claiming fitness for those stages.

## Decisions still open

- **Project ontology.** Examine which relationships a practitioner
  needs the agent to recognise across different delivery arrangements.
  In particular, test different meanings of a package and different
  units of issue, responsibility and use. The current examples leave
  those questions open.
- **Profile handling.** The organisation profile describes the team and
  refers to materials maintained elsewhere. Where to save a profile,
  how to share it and how to resolve references across machines remain
  open. The organisation controls its sources and access.
- **First work environment.** The product owner and practitioners should
  choose the first workbook and scheduling environments before committing
  to formats or automation. Try saved cases and existing App selections
  first. If users repeatedly lose which revision was examined, evaluate
  a dedicated interaction with the App team.
- **Calculation coverage.** Before committing to a particular implementation,
  the engineering leads should compare supported cases, refusal behaviour
  and maintenance needs. The owner decides any change to a reference
  method. A second calendar, additional currencies and new risk models
  need evidence from a further job before being promised.
- **Reliance and distribution.** The organisation identifies decision
  rights and the adequacy of records on its jobs. The product owner
  decides the access boundary before live operations and the material
  eligible for distribution before publication. A design decision confers
  neither access nor distribution rights.
