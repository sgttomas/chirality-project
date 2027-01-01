# Project ontology

**[Working definition for discussion](PRD.md#decisions-still-open)** · [Onboarding](ONBOARDING.md) · [Product requirements](PRD.md)

A planner maintains the schedule. An engineer reviews a drawing.
Both contribute to the project. The schedule describes the engineer's
review. Preparing the schedule is also work, with its own purpose,
responsibility and demands on the team.

Chirality Project should give an agent enough understanding to recognise
both contributions. How this team organises either one is something the
agent learns from the people doing the work and the project they develop.

## What constitutes a project?

A project is a bounded undertaking for a purpose. An **objective** says
what would count as success. A **commitment** says what a party has
undertaken to do, for whom and on what terms. A project can be under
consideration before anyone has committed to deliver it.

The following concepts give a practitioner and an agent a common starting
point. The team chooses its language and representations. Several of these
questions may be answered in one document. Some answers will still be open
when a proposal takes shape.

| What the team needs to understand | Where to start |
| --- | --- |
| Why undertake the project, for whom and with what authority? | Project charter |
| What requirements, assumptions and conditions inform the design? | Design Basis Memorandum (DBM) |
| What does the work consist of? | Work breakdown structure (WBS) |
| How is the scope divided and who looks after each part? | Package list |
| What contributions are needed, including those that serve the project itself? | Deliverables list |
| What funds are allocated and on what basis? | Budget |
| What work is planned, when and with which resources? | Schedule |
| How does the team recognise, consider and authorise a change? | Change management |
| Who is responsible, accountable, consulted and informed for a given matter? | Project RACI |

The [onboarding guide](ONBOARDING.md) invites the team to bring its own
materials, including subjects the agent has never encountered. A new job
can begin with the brief and the human's intentions.

## What constitutes scope?

Scope bounds the results and work under consideration. Identify whose
scope is being discussed, what it includes, what it excludes, where it
meets another party's work and what remains undecided. A client may need
an operating facility while the engineer undertakes only the design.

On the [two-gauge job](TWO_GAUGES.md), access may be for the client to
arrange. The installer still needs permission to enter. The team's
assumed date, the client's undertaking and actual permission answer
different questions.

## How do objectives, commitments, packages, deliverables, activities and resources relate?

Consider the same work from three perspectives.

**Organisation.** Which disciplines contribute? Who leads each, who
answers for the combined result and who has authority to issue it?
Look to the team's arrangements on this job.

**Decomposition.** The team divides scope into **packages**. Each package
has **deliverables**. A deliverable is a contribution for which someone
is responsible, with a purpose, a scope of work and dependencies. It can
serve a client, another participant or the project as a whole.

**Execution.** People accomplish the work one **activity** at a time,
often in parallel. The team chooses its activities and how to organise
them. Activities take time and draw on **resources** such as staff and
equipment. Several activities can produce one output. One check can
cover several outputs. Both production and checking have a cost.

On the gauge job, the client wants working gauges at both sites.
The firm has committed to installation, tests and a data handover
by day 8. The team groups the site work into two packages. The
handover needs results from both sites. The team works one site at
a time with a shared kit. On day 4 the specialist needs the kit to
test Inlet. The installer has to wait to use it at Outlet.

### Who checks that the engine can come out?

Suppose the [generator job](ONBOARDING.md#where-does-an-additional-input-belong)
requires room to lift out the engine for maintenance. Mechanical and
Electrical have separate design packages. An agent has only the brief
and two drawing extracts.

> M2 shows the engine lift. E4 shows a cable tray above it. Is there
> a section showing the clearance? Who checks the two designs together?

The manager and both leads confirm that nobody has taken on the combined
check. On this job the project management package includes a design
coordination deliverable. The project engineer agrees with the manager
and leads to include the clearance check in that scope. Each discipline
retains responsibility for its own design.

Mechanical marks the space needed for the lift in the room model.
Electrical uses it to adjust the tray route and sends back the revised
elevation. The project engineer checks the revised route against the
model and answers for the coordinated result. Both leads review the
extra time and cost with the manager.

On this job the firm has authorised the manager to issue the drawings.
The operator still decides whether to authorise the outage.

The two drawing sets make up the final issue to the client. Mechanical
maintains the model as an internal deliverable. Electrical and the
project engineer refer to that one source, each citing the revision
used. A sketch made during the check can remain a working paper.

### A deliverable can continue throughout the project

Suppose the team includes schedule maintenance in the scope of its
project management package. The schedule is a deliverable in that
package. A planner may complete Friday's update and issue a forecast.
Next week brings new information and another update under the same
scope. Three questions can have different answers.

- Was Friday's update completed?
- Is that forecast still useful for today's decision?
- Has the team finished its responsibility for maintaining the schedule?

The same reasoning applies to cost control, interface coordination,
change management and reporting. One deliverable can cover a continuing
responsibility for the whole project. Several reports can draw on
Friday's forecast without maintaining another schedule or counting
the planner's work again.

### Different ways of grouping the same work

On the gauge job the site leads each plan a test. Procurement buys both
tests under one order. The WBS might group the work by site and show
shared work separately. If the team uses control accounts, each brings defined
scope, schedule and budget under a manager for measuring performance.
When asked to explain a charge, establish which test it covers and where
the team accounts for it. An undivided quotation supplies no site split.

Under the [Library 5.4.0 project method](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/project-decomp/resources/contract.md#non-negotiable-invariants)
each scope item, including excluded and undecided items, has one home
in a flat set of packages. Recording an exclusion there leaves the work
excluded. Each deliverable belongs to one package.
Any package containing design work corresponds to one discipline.
Design deliverables group outputs by kind. A drawing set is one
deliverable and its individual sheets are **artifacts**.

Teams can describe the product in their own terms. One generator room
in the client's breakdown of the facility can span several design
packages. Follow the connections that matter for the decision at hand.

## How does a deliverable relate to its scope of work and dependencies?

The **scope of work** states the intended contribution, its boundaries
and how someone can judge its adequacy. A **dependency** states what
the receiver needs, from whom, for which use, when and under what conditions.
The receiver can recognise a need before a supplier has undertaken to
meet it.

For example, the specialist needs the installation complete, the kit
available and permission to be on site for testing. The handover team
needs the test results. Preliminary readings may be enough to lay out
a table. Issue may require checked readings. An operator comparing the
two elevations also needs a common reference. [Try the comparison](ORGANISATION_AND_PROJECT.md#does-the-handover-work-for-the-operator).

When the checked readings arrive, the handover team can update the
table. The scope and the need for checked readings can both remain
exactly as written. If the operator now needs a comparison outside
the agreed scope, the team has a different question to resolve.

The practitioner and agent work out the execution philosophy, what
carries through award and what counts as a change in the circumstances
of the job. The [project environment](ORGANISATION_AND_PROJECT.md#the-project-environment)
gives them somewhere to develop their answers.
