# Chirality Project

**Proposed product requirements** · [Work with an agent](WORKING_TOGETHER.md) · [Try the two gauges](TWO_GAUGES.md)

**Chirality Project gives practitioners and their agents the means to
develop their own project delivery systems while delivering projects.**

A project manager and an engineer may start with a brief and a question
about what they can offer. As they develop the proposal and execution
plan, they also decide how to divide the work, what to estimate and
how to judge whether a date is credible. The people doing the work
continue to shape those arrangements through award, execution and
completion.

A calculation made for one proposal might help the team settle a question
and be discarded. It might become an instrument the team uses repeatedly
or adapts for another job. In that case a colleague should be able to
understand its assumptions, try a different case and recognise where the
method stops working.

The proposed first exercise starts with the delivery organisation and
runs from a proposal through award to a dated forecast and assessment
of a change. The [two-gauge case](TWO_GAUGES.md) and
[walkthrough](WORKING_TOGETHER.md) illustrate one team's choices.

## What Project adds to App

[Chirality App](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#1-purpose)
is a dependency of Project. App gives people a place to develop
instruments, methods and applications. Project extends that capability
into [project delivery](https://github.com/sgttomas/chirality-library/blob/ad4569eaed37d59d079394154bd219e9420fd21d/docs/SYSTEM_ARCHITECTURE.md#developing-a-practice-through-its-use)
through a Project-specific build of App's custom frontend for T3 Code.
Project must retain App's general capabilities in full, including its
standalone offline workspace for developing methods. People should be
able to develop an instrument without setting up an organisation or a
delivery job.

At the [examined App revision](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/README.md#ask-about-a-workbook)
people can compare saved workbooks and quote cells into a draft message.
The quote records what was shown. It omits the project revision and case.
A stored formula result may be stale. T3 Code hosts conversations and
optional executable Workflows. The selected published edition of
[Chirality Library](https://github.com/sgttomas/chirality-library)
supplies the shared Skills. Use the methods and limits of that edition
and distinguish them from any adaptations the project adopts.

Project brings an understanding of engineering projects, a working
environment organised around deliverables and dependable instruments
for recurring work such as estimating and scheduling. The practitioner
can direct an agent, use a tool directly or develop a way to repeat a
useful operation. A second team should be able to adopt, change or
decline that method on its own terms.

This direction draws on the [Chirality Framework](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/docs/thesis/CHIRALITY_FRAMEWORK.md#whose-capability-is-extended)
and the thesis on [what a firm retains](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/docs/thesis/09_discussion.md#938-what-the-firm-retains).

The first job uses existing App interactions and requires no change
to App itself. Where a delivery task warrants a new interaction,
extend the Project build. For instance,
if planners repeatedly apply a comparison to the wrong forecast, showing
the job, case and revision beside that comparison may help. Test that
with the planners before committing to a new view.

| Where the work lives | What the practitioner should be able to do |
| --- | --- |
| The organisation profile | Describe the delivery organisation and point to its practices, tools, standards and quality procedures where the team maintains them. Reuse the profile across jobs. |
| The job's root folder | Keep this project's basis, decomposition, scopes, dependencies and working records together. Identify which practices and revisions apply. Refer to authoritative records in their owning systems. |
| Chirality Project | Apply the organisation's practices and Library methods, work within the decomposition and adapt useful tools during delivery. The product repository builds the application. Profiles and jobs stay outside it. |
| App | Select what to discuss, develop a method or view with an agent and examine a proposed change in context. Keep a custom view as a project file or separate program. |

Start with a worksheet, a written method or an existing tool wherever it
serves. A spreadsheet can calculate hire days. A comparison can show that
two work order cells changed. Establishing whether each site was assigned
the right order also needs an independent source of that relationship.
Rechecking thousands of such assignments, booking shared capacity and
reproducing a forecast are good uses of maintained software. Each major
addition should identify who needs it, what they tried and which failure
it addresses.

### Taking an App update

Project maintainers must be able to pull improvements from App by
changing a versioned reference to its source. Keep Project additions
separate so that a maintainer can rebuild against the selected revision
without copying changes by hand. Each build must identify its Project
and App revisions, the matching T3 Code version and the Library edition
selected by App. Establish the comparison with App on the first build
and repeat it for each update.

1. **Prepare the candidate.** Compare the proposed App revision with
   the one in use, including changes to the Library edition and T3 Code
   desktop. Build in a new location. If the desktop version changes,
   use a separate test environment with the required version so that
   the working combination remains available.
2. **Compare the work.** Run App's general checks on the Project build.
   Try the same tasks in the selected App revision and the candidate
   Project build on their matching desktop. Exercise Project additions
   on copies of saved work. Compare the results with those from the
   previous working combination on its own matching desktop.
3. **Decide whether to adopt.** Adopt the candidate only when both the
   general App checks and the Project checks pass. Include new and
   existing capabilities. Losing a general capability fails the update
   even if App itself removed it. Only the Project owner can change
   the preservation requirement.

App maintains the shared frontend. Project maintains its additions
and verifies each combination it adopts. The teams can agree to maintain
a shared improvement in App and bring it back through the same update
path. A new Library edition in a build leaves each job's recorded basis
intact. Its team decides when to adopt a different method or edition.

### Choosing and recovering a frontend

The person responsible for the desktop decides whether to trust and
select a particular Project build. Apply [App's trust requirements](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#L360-L366)
before asking for that decision. Identify the source and version,
who built it, what access it will have and who can change it afterwards.
Keep the host's reporting and sharing choices visible. Check the build
against its [independently retained inventory digest](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tools/README.md#L67-L84)
and verify the installed desktop's identity and version. Refuse a
mismatch. Trust in App alone does not authorise Project's additions.

Before changing desktop versions, save work and [restore T3's bundled frontend](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tools/README.md#L116-L127).
Check it after restart. Return to a previous Project build only after
verifying it on its matching desktop. If that desktop is unavailable,
the bundled interface restores access to T3 while Project features
await a compatible build. Switching must preserve job records, local
methods and issued results. It cannot undo a write or recall a message.

## What the first job needs

P01–P12 form the proposed first scope. The
[project ontology](PROJECT_ONTOLOGY.md) describes the common ground
a person or agent can use to enter a project. Learn how this team
organises the work from its people, documents and working practices.
Start with the contribution in question. Follow a relationship when
the intended use calls for it.
A report can draw on many contributions without requiring each
contributor to maintain a picture of the whole project.

The practitioner and agent work out how the execution philosophy affects
the estimate and schedule, what carries through award and what constitutes
a change in this job. Project must let another person follow those choices,
check their grounds and calculate their consequences.

| Work | Start with | What Project should provide beyond that |
| --- | --- | --- |
| Organisation and job basis (P01) | Conversation, the team's procedures and examples, the selected Library edition and the job's sources | Let the team set up, save, reuse or copy an organisation profile. Identify the practices used on each job and surface conflicts. |
| Decomposition, scopes and needs (P02–P03) | Library methods and the team's registers and documents | Give each deliverable a place to work. Reuse register queries to find the relevant scope, needs and materials. Check identities, revisions, coverage and distinct uses even after rows move. Leave the adequacy of a technical input to its recipient. |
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
validation. Learn [how the team runs the project](ONBOARDING.md#how-does-the-team-run-the-project)
during onboarding, including progress measurement, cost and schedule
control, forecasting, workload, interfaces, change management and
reporting. Let a team develop its practices as work proceeds.

A copied profile has its own identity. Carry only the descriptions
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
existing records for planning and assessment. The team can establish
recurring controls and reporting as deliverables from the start.

**Initial definition and setup.** Start with the [five project Skills](ORGANISATION_AND_PROJECT.md#from-the-clients-documents-to-a-plan).
The team establishes a working design basis from sources, agrees the
decomposition, then sets up the selected deliverables with their scopes
and needs. People can guide this workflow directly. An executable T3
Workflow is optional. Recheck changed sources when resuming.

When the practitioner requests setup for a new engineering project,
provide [the project environment](ORGANISATION_AND_PROJECT.md#the-project-environment).
Give each deliverable its own `Work/` folder beside `ScopeOfWork.md`
and `deliverable.yaml`. Provide `skills/`, `tools/` and `workflows/`
at the project root. The shared need for `workflows/` extends to
software projects. The deliverable-level `Work/` requirement applies to
the engineering projects served here.

Where storage omits empty folders, repeating setup must restore them
before work begins. Preserve existing files and flag missing work.
Keep examples and archived copies out of queries and checks of current
deliverables.

**P02 · Define the contribution.** Relate each objective and scope item
to the packages and deliverables that address it. A scope of work says
what the recipient needs, who is responsible and what will demonstrate
adequacy. After setup all project contributions belong within the
decomposition. This includes internal work such as maintaining a schedule
throughout delivery. The team chooses how to organise its activities and
the materials it develops in `Work/`. Finishing one update can leave
the continuing responsibility in place.

Let the team find unassigned scope, overlap and work with no agreed
basis. A useful partial estimate can precede a complete plan. Show its
coverage and the limits on its use.

When an assignment needs a comparison across a work breakdown structure,
control accounts or engineering and procurement groupings, preserve the
team's identifiers and the basis for each match. Flag relevant gaps
before assigning a responsibility, charge or date.

**P03 · Describe a need from the recipient's side.** Retain the input,
supplier, particular use, condition and timing. Preliminary dimensions
may support layout while final issue still needs certification. Keep
the uses distinct through reordering. Show separately what the supplier
has undertaken, what arrived, whether it is adequate and who may
authorise use. Where a need affects the schedule, show the activities,
release condition and reason for the link. A link alone cannot establish
a promise or grant permission.

Use bounded reconciliation as the work develops. Compare the result with
the relevant scope and conditions. A new input may satisfy an unchanged
need. Revise the documents where their meaning changes. Where the team
changes the project definition, coordinate the authorised revisions to
the Design Basis Memorandum (DBM), the decomposition or both. Preserve
issued positions.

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

Let people retain and adapt useful project-local Skills, tools and
workflows during execution. Keep them discoverable from the project's
instructions. Give an agent a way to find the chosen method before
inventing another. Saving a definition grants no permission to load or
run it. The team chooses which practices to repeat, when to ask for a
report and what to bring together for that purpose.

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

Use App's existing files and previews in the Project build for the
first job. Keep the build [current with App](#taking-an-app-update).
Introduce a dedicated Project panel only if a demonstrated gap warrants
a separate decision. No live selection, unsaved workbook view or
embedded dashboard is assumed.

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

P13–P15 describe later uses to examine with practitioners. The team
already decides how to carry out this work. Consider additional software
only where a repeatable operation would benefit from it. The examples
below prescribe no reporting cycle, approval sequence or automation.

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
| Take an App update and try the improvement in both builds. Without a delivery job, edit a Skill in the offline workspace, save the Markdown file and reopen it in the Project build. Then compare two saved forecasts and check the underlying work orders. | The new App behaviour is missing, the general task requires onboarding, the wrong forecast is used or the order check no longer works. |
| Remove a previously supported App capability from both comparison builds. Check against the last working version. | Agreement between the two candidates hides the loss and Project adopts the update. |
| Test a desktop upgrade separately. Verify the old build against the new desktop without loading it. Inspect the new build and its access, then try it and restore the bundled frontend. | Testing displaces the working build, the old pairing passes verification on the new desktop, the user cannot tell who controls the new build or recovery requires the old desktop or changes job files. |
| Request a copy of each bid draft in its deliverable's `Work/` folder, one at a time. Leave the last destination occupied. | A file is overwritten, a successful copy leaves two working sources or the failed transfer displaces the original. |
| Set up two engineering deliverables. Save work in one, leave the other empty, check out the project elsewhere and repeat setup. | Existing work changes or a required folder is missing after setup. |
| Save an old scope and declaration under `Work/`. Try a different ID and then the same ID as the live deliverable. | A check treats the example as current, a query adds a deliverable or a live need disappears from the answer. |
| Have a team save a local method, tool and workflow definition during delivery. Ask another participant to find the chosen versions. | The new participant must reconstruct the method from chat, a same-named method silently replaces it or saving starts a run. |
| Have a planner issue one forecast, then revise remaining work under the same schedule deliverable. | The earlier issue changes, a second schedule owner is needed, the scope has to be rewritten merely to report progress or the first issue closes the responsibility. |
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

- **Building on App.** Project maintainers must choose how to bring in
  App source, apply Project additions and repeat the checks before
  committing to a build mechanism. The [current App build](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tools/assemble.mjs#L66-L104)
  assembles a web client for a specific T3 Code revision. It supplies
  no plug-in interface for Project.
- **Project ontology.** The common concepts remain open to refinement
  with practitioners. A team's particular way of categorising and
  executing work belongs with that team.
- **Project environment.** Decide how the engineering setup and the
  shared need for local workflow storage will be supplied. Confirm
  discovery of the intended local versions and separation of stored
  definitions from host execution before relying on them.
- **Profile handling.** The organisation profile describes the team and
  refers to materials maintained elsewhere. Where to save a profile,
  how to share it and how to resolve references across machines remain
  open. The organisation controls its sources and access.
- **First work environment.** The product owner and practitioners should
  choose the first workbook and scheduling environments before committing
  to formats or automation. Try saved cases and existing App selections
  first. If users repeatedly lose which revision was examined, evaluate
  a dedicated interaction in the Project build. Involve the App team
  where it would serve both products.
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
