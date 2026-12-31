# Project ontology

**Open for discussion** · [Onboarding](ONBOARDING.md) · [Product requirements](PRD.md)

> “We have one testing package. Why are there two tests on the schedule?
> Where does the cost go?”

On the [two-gauge job](TWO_GAUGES.md), procurement placed one order.
The specialist owes a test at each of two sites. One test can be complete
while the other is waiting for access. Counting the orders gives the
wrong answer to a question about progress. Counting the whole order
against each site gives the wrong cost.

These four questions are a starting point for what an agent should
understand before meeting a team. Test the proposed relationships against
the team's own work. Keep its terms and identify where they mean different
things to different people.

## What constitutes a project?

People undertake a bounded effort for a purpose under particular
conditions. Identify the intended results, who needs them, who is
undertaking the work and the constraints on delivery. A project can be
under consideration before anyone has committed to deliver it.

An organisation may work on several projects. Several organisations
can work on the same project. Establish whose undertaking the person
is describing. The operator may be putting a monitoring system into
service. The engineering firm's part may end with tested gauges and a
data handover. The specialist may answer for tests alone. Each needs
to know what the others will provide at their interfaces.

## What constitutes scope?

Scope sets the bounds of the work and results under consideration.
Identify inclusions, exclusions, interfaces and unresolved boundaries.
Trace each to a source, decision or stated assumption. Keep the party
and the purpose of the statement in view.

“Supply two gauges” leaves open who installs them and who provides
access. Work outside the firm's scope may still be essential to its
plan. If the client will arrange access, identify what the installer
needs, where the client undertook to provide it and what permits entry.
An unanswered question about responsibility is still open even if a
planner has put in a date.

## How do objectives, commitments, packages, deliverables, activities and resources relate?

| Concept | What to establish | Example from the awarded job |
| --- | --- | --- |
| Objective | What result would count as success, and for whom? | The client needs working gauges at both sites. |
| Commitment | Who has undertaken what, for whom, on what terms? | The firm agreed to both installations, tests and handover by day 8. |
| Package | Which scope has the team grouped for a purpose, and who looks after it? | The execution plan groups work by site. Procurement buys both tests together. |
| Deliverable | Which contribution has a responsible party and a result someone can use? | The handover combines data from both sites for the client. |
| Activity | What work produces, checks or releases a result? | Test Inlet, test Outlet and assemble the handover are distinct activities. |
| Resource | What people, equipment or other capacity does the work require, in what quantity and when? | One shared kit serves both installations and both tests. |

An objective can depend on several contributions. One deliverable can
serve several commitments. A review activity can cover more than one
deliverable. A second use of an existing result may require an additional
check without repeating its production. Trace each use before adding
hours, cost or a scheduling constraint.

### What does the team mean by a package?

Try this arrangement on the gauge job. The WBS and control accounts
are illustrative. Check them against the team's actual assignments.

- A **work breakdown structure (WBS)** organises the scope into successively
  more specific parts. Here the team distinguishes Inlet, Outlet and
  shared work. A WBS entry identifies work to follow through the plan.
- A **control account** brings defined scope, schedule and budget under
  an identified manager for measuring performance. Suppose each site has
  one, with shared hire and handover managed separately. Establish which
  work and charges each covers from the team's assignments.
- The **site packages** each contain design, installation and a test.
  The **procurement package** for specialist testing crosses both.
  Follow each test to its site, order line, booking and charge. A shared
  order does not establish how to allocate a lump sum.
- The **package and deliverable registers** identify the contributions
  the team tracks. The same name in two registers might refer to the
  work being bought, the result due or a document that describes it.
  Ask what each entry represents before matching identifiers.

For example, follow the Outlet test in either direction. The installer
needs written access and the shared kit. The specialist needs the completed
installation, the kit and permission to be on site for testing. Check
whom the access arrangement covers. The handover team needs the result.
The order allocates 750 USD to the test. The approved plan books the
specialist for day 6. If entry is granted on day 14 and covers both
activities, installation moves to day 14 and testing to day 15. Handover
moves even though the specialist's price stays the same.

The [Library 5.4.0 project method](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/project-decomp/resources/contract.md#non-negotiable-invariants)
uses one flat set of packages. Each scope item, whether included,
excluded or undecided, has exactly one `PKG-XX` home. Each deliverable
belongs to one package. A home for an excluded item records responsibility
for its treatment without bringing it into scope. Any package that
includes design work must correspond to exactly one discipline. Within
a design package a drawing set can be one deliverable with individual
sheets as artifacts.

When using that method, identify any accepted package assignments or
propose them for the team's consideration. Map the team's WBS, control
accounts, site and procurement groupings to those assignments. For
example, link the single Outlet test scope item to the relevant entries
in both the Outlet plan and the specialist order. A site grouping that
spans design disciplines needs links to the separate discipline packages.
Preserve the team's own
identifiers. Show missing or disputed matches before assigning a cost,
date or responsibility.

## How does a deliverable relate to its scope of work and dependencies?

The scope of work states the contribution, its purpose, boundaries and
criteria for adequacy. A dependency describes what the receiver needs,
from whom, for which use, when and in what condition. Establish separately
what the supplier has promised, what arrived and whether it suffices.

Suppose the handover team can prepare the table with preliminary readings.
For issue it needs checked readings, site identifiers and units. For an
operator comparing elevations it also needs the relationship between the
two gauges' zeros. [Try the comparison](ORGANISATION_AND_PROJECT.md#does-the-handover-work-for-the-operator).
One test record might support the first use and leave the others open.
Follow the need back to the supplier's scope. If nobody undertook to
supply the reference elevations, show that gap to both parties.

In the other direction, suppose the specialist corrects one site record.
Find the uses of that record and which checks, releases or calculations
need reconsideration. A revised document can describe the same physical
test. Establish what happened before booking a repeat test or charging
for it.

## Questions still open

Try these with a second team's records before treating the relationships
above as settled.

- If a client calls each sheet a deliverable while the design lead issues
  a set, which identities must the team follow independently for review,
  payment and use?
- When two disciplines contribute to one client submission, which results
  can each stand behind and who is responsible for the assembled result?
- If procurement replaces two orders with one while the work stays the
  same, how can the team recognise the same scope, tests and costs across
  both arrangements?

The practitioner and agent work out how the execution philosophy affects
an estimate and schedule, what carries through award and what constitutes
a change in the circumstances of the job.
