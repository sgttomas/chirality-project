# What should Chirality Project help a team do?

**Groups 1 and 2 accepted · Prepared for Group 3**

The owner [accepted the software scope and design](#decision-log).
The [seven packages](#packages) divide work on Chirality Project.
Delivery teams choose how to describe their products and coordinate
work across disciplines. Start with [the first worksheet check](#first-use)
or see [what remains open](#open-issues).

“What would eight hours of design cost at 75 USD an hour?” A manager
with a brief should get **600 USD for design alone** in conversation.
The installation price and finish can stay open. This needs no register,
booking or saved file.

“Can we offer day 8?” On the [two-gauge job](../../docs/TWO_GAUGES.md),
vary only the date of written permission to enter Outlet. Access on
day 6 allows installation that day, testing on day 7 and handover on
day 8. Access on day 7 pushes handover to day 9. Follow a connection
when it can change the answer.

## Basis and limits

At [checkpoint B in PR #8](https://github.com/sgttomas/chirality-project/pull/8)
the product owner accepted the App dependency and update requirements,
retaining the limits of [PR #6](https://github.com/sgttomas/chirality-project/pull/6).
The sole normative source is [docs/PRD.md](https://github.com/sgttomas/chirality-project/blob/5c4b3630ecd5fce853825aaa27b97344e58d5b8c/docs/PRD.md)
at `5c4b3630ecd5fce853825aaa27b97344e58d5b8c` on `main`. Its tree matches
the accepted candidate `7e8bf02008fd9b3179669eaf4a4899ec3f7e6868`.
P01–P12 cover the delivery organisation, bid, award and a dated change
assessment. Shared conditions govern the Project build, its use, updates,
preservation and examination. Guides and examples add no requirements.

## Vocabulary map for a delivery job

The agent brings a [working project ontology](../../docs/PROJECT_ONTOLOGY.md)
that remains open to refinement.
The team uses its own terms, adds relationships as needed and decides how
to execute, what survives award and what counts as a change. The SOW and
OBJ identifiers below describe the accepted software scope. A job keeps its
own scope, objectives and identifiers.

| CanonicalTerm | Synonyms | Notes |
| --- | --- | --- |
| Delivery project | Job | Bounded undertaking for a purpose. An objective says what success means. |
| Scope | Work in question | What is included, excluded or undecided for a given party. |
| Package | Group of work | Division of job scope containing deliverables. Other groupings may cut across it. |
| Deliverable | Contribution | Its scope of work names the responsible party, intended result and criteria. One responsibility can span many updates. |
| Need | Dependency | What a recipient requires for a particular use, under what conditions and when. |
| Commitment | Undertaking by a party | What someone agreed to provide and on what terms. A need alone commits nobody. |
| Activity | Item of work | Work that draws on resources such as people, equipment and time. |
| Case | Alternative | A calculation on identified inputs under particular rules. |

## Structured scope of work

`SourceRef` cites the pinned PRD by line and the decision where relevant.
`IN` covers outcomes within the accepted basis, including the Project
build. Ordinary tools or Skills may already meet individual delivery
needs. Which additional software they warrant remains open.
`OUT` records first-scope exclusions. `TBD` leaves further software undecided.
Profiles and jobs stay outside the product repository.

### What can we establish from the work in hand?

| ScopeItemID | InOutStatus | Statement | SourceRef |
| --- | --- | --- | --- |
| SOW-001 | IN | Use a saved profile or begin in conversation. During onboarding the agent learns relevant practices, including QA/QC, verification, validation, controls and reporting. Let the team save the description and references for reuse. | P01 161–174 |
| SOW-002 | IN | Copy only selected, permitted descriptions and references into a distinct profile. Recheck applicability and access. Leave appointments, approvals, exceptions and job records behind. | P01 176–179 |
| SOW-003 | IN | Distinguish usual practice, job facts and evidence in unfamiliar material. Let practitioners add or correct relationships in their own terms. | P01 181–190 |
| SOW-004 | IN | Revisit affected uses after a correction. Keep uncertain uses open and show which answers depend on missing or conflicting evidence. | P01 185–200 |
| SOW-005 | IN | From a brief, show supported work, exclusions, assumptions, constraints and decisions needed for an estimate or date. | P01 192–204 |
| SOW-006 | IN | Join an existing job at the date in question. Reconcile identifiers and distinguish issued, authorised, performed, forecast and proposed work. | P01 192–208 |
| SOW-007 | IN | Preserve the basis of retained work in the job root, including responsible people, source revisions and retrievable profile revision or practices used. Explain a chat-only answer's basis in chat without changing files. | 67, P01 192–200, P10 328–335, 343–346 |
| SOW-008 | IN | Support the five Skills in the Library edition the team adopted for the job, from design basis to agreed breakdown and requested setup. Respect role limits and recheck sources on return with or without a T3 Workflow. | 42–45, 109–110, P01 210–214 |
| SOW-009 | IN | On request for a new engineering job, provide `Work/` beside each deliverable's `ScopeOfWork.md` and `deliverable.yaml`, plus `skills/`, `tools/` and `workflows/` at the job root. | P01 216–222 |
| SOW-010 | IN | Repeat setup to restore omitted folders, preserving local files and flagging conflicts or missing work. | P01 200, 224–225 |
| SOW-011 | IN | Exclude examples and archives from queries and checks of current work, even with matching identifiers. | P01 226–227, 452 |
| SOW-012 | IN | On a requested transfer, make the verified copy in `Work/` the sole working source. Ordinary copies, collisions and failed transfers leave the original current. | P10 331–335, 450 |
| SOW-013 | IN | Trace objectives and scope to job packages, deliverables, owners and criteria. Show gaps, overlaps and unsupported work. | P02 229–240 |
| SOW-014 | IN | Give every contribution a home in the job breakdown after setup. Retain ongoing responsibility across updates. | P02 232–236, 454 |
| SOW-015 | IN | When a question requires comparing groupings, preserve local identifiers and reasons for matches. Flag gaps before attributing work, cost or dates. | P02 242–245 |
| SOW-016 | IN | Keep each recipient's use, required input, supplier, condition and timing distinct through reordering. | P03 247–250 |
| SOW-017 | IN | Distinguish supplier undertaking, receipt, recipient's judgment of adequacy and authority to use an input. | P03 250–254 |
| SOW-018 | IN | Explain which activity waits on a need and what releases it. | P03 252–254 |
| SOW-019 | IN | Reconcile results with scope and needs. Where meaning changes, coordinate authorised revisions to the affected scope, design basis or breakdown. | P03 256–261 |

### What can we offer and what did we agree?

| ScopeItemID | InOutStatus | Statement | SourceRef |
| --- | --- | --- | --- |
| SOW-020 | IN | Price direct labour with the estimator's quantities, effort, rates and allowances. | P04 263–268, 421–425 |
| SOW-021 | IN | Include supported quotations and purchases without inventing a split or labour hours. | P04 269–270, P06 284–286 |
| SOW-022 | IN | Reconcile estimate totals to contributions, exposing units, currency, time basis, rounding, shared costs, omissions, repeats and partial coverage. | P02 239–240, P04 263–270 |
| SOW-023 | IN | Build the activity network and show dates from sequence, calendar and release conditions alone. | P05 272–277, 421–425 |
| SOW-024 | IN | Level work against available resources and priorities. Explain dates, waits, conflicts, unserved work and risks from bookings. | P05 272–277, 421–425 |
| SOW-025 | IN | Compare the effects of changing sequence and changing staffing or other capacity separately. | P05 276–277, 423–425 |
| SOW-026 | IN | Reprice duration charges over the resulting spans under the team's hire terms. | P04 264–266, P05 278 |
| SOW-027 | IN | Check assignments, amounts, units and coverage both ways between priced scope and activities, including splits and combinations. Qualify unsupported matches. | P06 280–286 |
| SOW-028 | IN | Assemble the offer's scope, exclusions, plan, resources, dates, cost, client price and premises still needing commitments. Preserve each issue. | P04 268, P07 288–291 |
| SOW-029 | IN | Help the team compare offer and award both ways through regrouping. Keep its judgments and reasons for work retained, changed, removed, added or unresolved distinct from later internal choices. | P07 291–296 |
| SOW-030 | IN | Identify budget and schedule baselines from separate approval evidence and effective dates. | P07 296–297 |

### Can a colleague check the answer and assess a change?

| ScopeItemID | InOutStatus | Statement | SourceRef |
| --- | --- | --- | --- |
| SOW-031 | IN | Offer starting methods and examples. Let teams retain adaptations and find chosen versions of Skills, tools and workflows through job instructions. Saving neither authorises nor starts execution. | 42–45, P08 303–317, 453 |
| SOW-032 | IN | Vary inputs and rules separately. Recover the prior plan and explain each case's inputs, policies, method and calculation versions and replay limits. | P08 303–310 |
| SOW-033 | IN | Reference facts without duplicate entry. Identify owner, location, revision, meaning and observed, assumed or calculated status. | P09 319–326 |
| SOW-034 | IN | Show refresh and recalculation evidence. Flag stale results, changed meanings and unverified connections even when amounts match. | P09 321–325 |
| SOW-035 | IN | Keep drafts and revisions in conversation until a file or edit is explicitly requested. Use App's existing files and previews in the Project build for the first job. | P10 328–341 |
| SOW-036 | IN | Resolve the target and revision before writing. Preserve originals and report actual changes and outstanding work in the owning tool. | P10 331–335, P11 361–364 |
| SOW-037 | IN | Tie even late replies to job, subject, selection, source revisions, method and case. Label chat-only trials and distinguish assumptions from saved inputs. Recheck changed context. | P10 343–351 |
| SOW-038 | IN | Let a colleague inspect, change and recalculate saved work on another machine with ordinary tools, without App, agents or a development environment. | P10 353–355, P11 362–364 |
| SOW-039 | IN | Respect authority at the point of action and recipient limits. Where authority is uncertain, confine help to permitted examination or proposals. | P11 357–364 |
| SOW-040 | IN | Resume an interrupted assessment against the budget owner's record, preserving intervening edits and leaving unconfirmed decisions open. | P11 366–371 |
| SOW-041 | IN | Count confirmed orders once from their effective dates in comparisons, preserving the baseline and earlier reports. | P11 370–373 |
| SOW-042 | IN | Trace a finding through affected scope and uses. Recalculate remaining work, capacity, dates and cost at the reporting date. | 153, P12 377–386 |
| SOW-043 | IN | Reconcile incurred charges, outstanding commitments and remaining estimate without counting any amount twice. | P12 380–382 |
| SOW-044 | IN | Compare forecast and alternatives with plan, approved budget and contract dates. Include pending effects when they are the team's best expectation, independently of permission, technical acceptance or commercial entitlement. | P12 382–386 |

### What must survive an App update?

| ScopeItemID | InOutStatus | Statement | SourceRef |
| --- | --- | --- | --- |
| SOW-057 | IN | Provide a Project-specific build of App's custom frontend for T3 Code. | 28–33, P10 337–341 |
| SOW-058 | IN | Retain all general App capabilities. Provide the standalone method workspace as a separate file usable offline without T3. Let people develop instruments without setting up an organisation or job. | 33–36, 447 |
| SOW-059 | IN | Take updates by changing a versioned reference to App source. Keep Project additions separate so maintainers can rebuild without copying changes by hand. | 82–85, P10 337–338 |
| SOW-060 | IN | Identify the Project revision, App revision and Library edition for both the frontend and the offline file. Identify the matching T3 Code version for the frontend. | 33–36, 85–87 |
| SOW-061 | IN | Compare proposed and current App, desktop and Library versions. Build in a new location. Test desktop changes in a separate environment, keeping the working combination available. | 90–94, 449 |
| SOW-062 | IN | On the first build and every update, run App's general checks on Project, including offline checks on the file Project supplies. Compare identical tasks in App and Project, using the matching desktop for hosted tasks. | 33–36, 87–88, 95–97, 447 |
| SOW-063 | IN | Exercise Project additions on copies of saved work. Repeat the last adopted version's general App and delivery tasks on the candidate, even if App dropped a check. Compare results across versions, each frontend on its matching desktop. | 95–104, 447–448 |
| SOW-064 | IN | Adopt only when App and Project checks pass for new capabilities and those previously supported. Losing a general capability fails the update even if App dropped it. Only the Project owner can change this requirement. | 100–104, 448 |
| SOW-065 | IN | Preserve each job's recorded basis across Library updates. Its team decides whether to adopt a different method or edition. | 109–110 |
| SOW-066 | IN | Show the build's source, version, builder, access and who can change it. Keep host reporting and sharing choices visible. The person responsible for the desktop decides whether to trust and select Project separately from App. | 114–121 |
| SOW-067 | IN | Before asking for trust, check the build against an independently retained inventory digest and verify installed desktop identity and version. Refuse mismatches without loading. | 114–121, 449 |
| SOW-068 | IN | Before changing desktop versions, save work, restore T3's bundled frontend and check it after restart. | 123–124, 449 |
| SOW-069 | IN | Return to the previous Project build only after verifying it on its matching desktop. If that desktop is unavailable, recover T3 access through its bundled frontend while awaiting a compatible Project build. | 124–127, 449 |
| SOW-070 | IN | Preserve job records, local methods and issued results across switches. Switching cannot undo writes or recall messages. | 127–128 |

### Where does the first scope stop?

| ScopeItemID | InOutStatus | Statement | SourceRef |
| --- | --- | --- | --- |
| SOW-045 | OUT | Submit or retry a budget change from Project. | P11 366–373 |
| SOW-046 | OUT | Run simulations. | 431–433 |
| SOW-047 | OUT | Optimise a roster. | 431–433 |
| SOW-055 | OUT | Impose a fixed intake, catalogue of relationships, execution path or reporting cycle. Teams may develop their own. | PR #8, Excluded portions, 134–139, P01 187–190, P08 316–317 |
| SOW-056 | OUT | Require changes to App itself, a new Project panel, a dedicated Project desktop application, new editor, automated approval service, shared server or database, purchasing suite, dashboard catalogue, embedded dashboard, live selection or unsaved workbook state for the first job. | PR #8, Excluded portions, 57–59, 155–157, P10 337–341, 438–441 |
| SOW-048 | TBD | Dedicated software for recurring controls and reporting. | P13 388–398 |
| SOW-049 | TBD | Software to administer a change through disposition. | P14 400–410 |
| SOW-050 | TBD | Dedicated closure and handover software. | P15 412–417 |
| SOW-051 | TBD | A delivery-specific interaction in the Project build, such as showing which forecast revision a planner examined. Demonstrate the gap, try the change with practitioners and obtain a separate decision before committing to it. | PR #8, Not accepted, 57–62, P10 337–341, 501–506 |
| SOW-052 | TBD | Additional calendars. | 507–511 |
| SOW-053 | TBD | Additional currencies. | 507–511 |
| SOW-054 | TBD | New risk models. | 507–511 |

## Objectives to challenge

Try these examples with practitioners. Ranges trace each objective to
scope items. The examples exercise selected conditions within them.

| ObjectiveID | What practitioners or maintainers should be able to demonstrate | Scope items |
| --- | --- | --- |
| OBJ-001 | Explain the 600 USD in chat without setup or file changes. Have the engineer correct which test a record covers. Revisit affected answers only. Copy a profile without transferring appointments or changing an earlier bid. | SOW-001–SOW-005, SOW-007, SOW-020, SOW-035, SOW-037 |
| OBJ-002 | Repeat requested setup after checkout. Recover empty folders and the live need despite an archived namesake. Try an ordinary copy and a transfer to an occupied destination. Both leave the original current. | SOW-008–SOW-012, SOW-036 |
| OBJ-003 | Detect unassigned scope, overlapping assignments and work without an agreed basis. Reorder two uses of one input. Show why layout can proceed while issue awaits certification. Updating a schedule leaves its continuing scope intact. | SOW-013–SOW-019 |
| OBJ-004 | Explain the gauge plan's 4,900 USD and day 7 finish. Detect reversed site orders despite equal totals. Show why adding a kit alone cannot override the sequence. | SOW-020–SOW-027 |
| OBJ-005 | Recover the offer. Identify the handover replacing the demonstration despite equal hours, the separate choice of specialist and the evidence for baseline approval. | SOW-028–SOW-030 |
| OBJ-006 | Save a local Skill, tool and workflow. A colleague finds the chosen versions through job instructions despite a namesake. Neither step starts a run. Switch hire rules, identify the earlier reply's case, reject a stale result and reproduce 5,800 versus a conditional 5,050 USD without App. | SOW-031–SOW-039 |
| OBJ-007 | Join the gauge job at day 4 and recover the interrupted assessment from records effective then. Reconcile 2,750 incurred and 3,050 remaining. Forecast day 16 against days 7 and 8 while access remains unconfirmed. Given duplicate evidence of one 400 USD increase effective day 5, compare against 4,900 on day 4 and 5,300 on day 5. | SOW-006, SOW-039–SOW-044 |
| OBJ-008 | Change the App source reference and rebuild. Try the improvement in both products. With T3 closed and no organisation or job set up, edit a Skill in the identified offline file supplied with Project. Save the Markdown and reopen it in the Project frontend. Compare copies of two saved forecasts and catch swapped site assignments against the orders. | SOW-027, SOW-035, SOW-057–SOW-063 |
| OBJ-009 | Remove offline editing from both candidates and its check from the new App revision. Repeat the earlier editing task and reject the update. After a separate update that changes the Library edition, recover the job's original method and issued result. | SOW-062–SOW-065, SOW-070 |
| OBJ-010 | Test a desktop upgrade in isolation. Restore the bundled frontend before upgrading. Refuse the old build on the new desktop without loading it. Let the operator inspect and decide whether to select the candidate. Recover the verified old pairing. In a separate trial without the old desktop, restore T3's bundled frontend and check access after restart. Check saved work after each switch. | SOW-060–SOW-061, SOW-066–SOW-070 |

## Evidence and open choices

The first exercise uses one currency, one calendar, a fixed crew arrangement
and explicit hires (PRD lines 438–443). Compare specified staffing cases
separately. Teams can already provide controls and reports as deliverables.
The owner can reconsider SOW-048–SOW-054 with evidence from use.

- **Build and updates** (SOW-057–SOW-070). App maintains the shared
  frontend. Project maintains its additions and verifies each combination.
  By agreement, shared improvements can return through App updates.
  Project maintainers still need to choose how to bring in source,
  apply additions and repeat checks. Whether Project supplies App's
  offline file unchanged or extends it remains open. The examined App
  supplies no Project plug-in interface (PRD lines 33–36, 106–110, 485–489).
- **Update evidence** (OBJ-008–OBJ-010). PR #8 reports that App's verifiers
  rejected mismatched T3 versions in a synthetic comparison across 0.1.17
  and 0.1.18. The combined Project build, preservation of capabilities,
  desktop pairing, trust and recovery still need demonstration before use.
- **External responsibilities** (SOW-008, SOW-035, SOW-040). App
  (`43d2b9b5`) compares saved workbooks and quotes cells. A quote proves
  neither revision nor recalculation. T3 Code hosts conversation and optional
  Workflows. The Library supplies published Skills. The manager acts in the
  budget system. Project would read its record (PRD lines 38–45, 366–373).
- **Tools** (SOW-026–SOW-027, SOW-051, SOW-056). A worksheet can price
  hire over a checked span. The team chooses which days count. Two copies
  can agree on swapped orders, so check against the orders themselves.
  SOW-056 excludes only prerequisites. Custom tools and small callable
  calculations remain options. Choose formats with practitioners.
  Involve App when an interaction would serve both products
  (PRD lines 69–78, 155–157, 501–506).
- **Setup and discovery** (SOW-008–SOW-011, SOW-031). PR #6 reports that
  Library 5.4.0 helpers omitted folders and a historical declaration
  displaced a live need. Engineering deliverables need `Work/`. Software
  and non-software projects share the need for root `workflows/`. The
  choice of who supplies setup and local method discovery remains open.
  Check that storing definitions cannot trigger execution (PRD lines 216–222, 493–496).
- **Calculation coverage** (SOW-020–SOW-027, SOW-032). No predecessor
  structure, implementation or reference results accompany the basis. Engineering
  leads should assess existing calculations with their checks before
  replacement. Compare contributions, allocations, dates, capacity,
  refusals and repeatability under identical inputs and policies. Reuse
  requires a permitted comparison or independent answers, resolved
  discrepancies and distribution rights (PRD lines 421–436).
- **Reliance** (SOW-002, SOW-034–SOW-039). Which profile storage,
  sharing, cross-machine references and native workbook and scheduling
  tools can the owner and practitioners support? Test recovery and
  recalculation against ordinary practice. The organisation judges its
  records and authority. Access, changes to reference methods, fitness
  and distribution remain owner decisions (PRD lines 470–481, 497–516).

## Group 2 software design

**Can the manager trust the installation assignments?** The two gauge
installations still cost 1,200 USD if someone exchanges the work order
references. Even two identical estimates can share the mistake. Start
with a check the estimator can run against the orders in an ordinary
worksheet. [Follow the first call](#first-use) before deciding how much
software the rest warrants.

Use editable calculations, selected records and concise guidance for
delivery. Build the missing file operations and the Project edition
separately. Keep the calculations usable with Project and agents closed.
A team can use its own instruments and supply the relevant values or
extracts when the question arises. No common register of relationships,
new App panel or running Workflow is assumed.

**What does the delay at Outlet mean for handover?** The team calls
the change “Outlet access delay”. The manager and engineer follow
[site notice N1](../../docs/WORKING_TOGETHER.md) to the installation,
test, kit hire and handover. Inlet is complete. A correction from day
14 to day 15 revises the expected access date for the same delay.
Extra funding changes the budget when it takes effect. Written
permission to enter is still outstanding.

## Packages

Each package answers for one kind of software work, including its limits.
The lead roles identify responsibility for that work. They imply no
appointments on a delivery job. Package numbers give no sequence.

| PackageID | Name | ScopeDescription and boundaries | Deliverables |
| --- | --- | --- | --- |
| PKG-01 | Practice and evidence | Help a team describe its practice, ground an answer and reopen a case. The team chooses the work and its meaning. | DEL-01-01–DEL-01-04 |
| PKG-02 | Scope and working files | Put requested work in the right place and test the correspondence between scope, needs, orders and activities. Keep the matching rule here even when checking costs. | DEL-02-01–DEL-02-06 |
| PKG-03 | Estimating | Price effort, purchases and hire from supported quantities and spans. Leave dates to planning and the selling price to the team. | DEL-03-01–DEL-03-03 |
| PKG-04 | Scheduling | Explain logic, finite bookings and supplied staffing alternatives. Leave pricing and any roster search outside. | DEL-04-01–DEL-04-03 |
| PKG-05 | Commitments and forecast | Compare duties, effective decisions and the dated forecast. The organisation issues and approves in its own systems. | DEL-05-01–DEL-05-04 |
| PKG-06 | App compatibility | Build and check Project with App, including offline work, selection and recovery. Existing App interactions serve the first job. | DEL-06-01–DEL-06-06 |
| PKG-07 | Change management | Identify the change with the team, what it calls into question and the evidence connecting it to affected work. Leave the effects to the packages responsible for that work. | DEL-07-01 |

## Deliverables and scope ledger

[Deliverables.csv](Deliverables.csv) groups the contributions by package,
including anticipated artifacts, responsibility, size and phase.
[ScopeLedger.csv](ScopeLedger.csv) assigns one home to every accepted
statement and maps the included ones back to deliverables and objectives.
Group 1 governs wording and classification. Its ranges expand inclusively.
PKG-07 owns SOW-042. Its change lead helps the team identify which
uses the change affects. PKG-02 checks scope, PKG-04 revises bookings
and PKG-03 prices them. DEL-05-04 uses those results for the dated
forecast. The organisation chooses who owns a change on its job and
how to manage it. SOW-049 remains undecided in PKG-07.

SOW-065 has one home in PKG-06. PKG-02 supplies the job's method choice
that the update must preserve. The role in a row owns its examination.

## Product Structure

The full form shows where contributors could edit the same calculation,
file operation or build. The modules describe this software. In the module
and interface tables, `accepted` means agreed at Group 2 and unbuilt
at this revision. Locations indicate coarse roots. Each module
depends only on earlier rows, with no departures. External stewardship
covers selection and change of the cited input only.

- [L · Library 5.4.0](https://github.com/sgttomas/chirality-library/tree/f07ba047d05c061531b3fb4cf20a43d592a39fdc)
  supplies methods and conventions for the trial. A job can have a different
  recorded edition. Obtain its actual methods and limits or flag the gap.
- [T · T3 Code 0.1.18](https://github.com/pingdotgg/t3code/tree/v0.1.18)
  is the desktop selection of [A · App](https://github.com/sgttomas/chirality-app/tree/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac)
  for this design. Installation and trust remain unverified.

| ModuleID | Name | Responsibility | Hides | StewardPackageID | DependsOn | Runtime | Standing | Locations | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MOD-01 | Published methods | Supply the selected Skills, register conventions and tools. | Edition and helper internals. | PKG-02 | — | Files and local tools | external | L / skills and tools | Project answers for the selection. |
| MOD-02 | T3 Code | Host the frontend, conversation and optional Workflows. | Desktop and server operation. | PKG-06 | — | Desktop and server | external | T / desktop and server | No new service. |
| MOD-03 | Chirality App | Supply the general frontend and standalone file. | Upstream assembly, viewers and method editor. | PKG-06 | MOD-01, MOD-02 | Hosted web client and offline HTML | external | A / frontend and tools | The offline file needs no T3. |
| MOD-04 | Basis and cases | Qualify labelled values for a use and identify limits on replay. | Value states, source classification, freshness and variation of one premise. | PKG-01 | — | Worksheet | accepted | instruments/basis/ | Inputs can be sparse. |
| MOD-05 | Work correspondence | Check selected matches, coverage and conditions for a particular use. | How identities, portions and releases survive regrouping. | PKG-02 | MOD-04 | Worksheet | accepted | instruments/work/ | Uses independent scope evidence. |
| MOD-06 | Dates and bookings | Apply precedence, release and capacity constraints to supported work. | Network, priority and levelling rules. | PKG-04 | MOD-04, MOD-05 | Worksheet | accepted | instruments/plan/ | Accepts effort as a premise. |
| MOD-07 | Cost | Price supported work and explain contributions to a total. | Rates, unsplit purchases and span charges. | PKG-03 | MOD-04, MOD-05, MOD-06 | Worksheet | accepted | instruments/cost/ | Only duration pricing needs bookings. |
| MOD-08 | Positions | Assemble the offer and resolve which position applies at a date. | Commercial judgments, separate approvals and when an order takes effect. | PKG-05 | MOD-04, MOD-05, MOD-06, MOD-07 | Worksheet | accepted | instruments/positions/ | References plans and prices. |
| MOD-09 | Change assessment | Reconcile incurred and outstanding work to explain a forecast and any change being assessed. | Selection of affected work, accrual replacement and comparison against effective positions. | PKG-05 | MOD-04, MOD-05, MOD-06, MOD-07, MOD-08 | Worksheet | accepted | instruments/assessment/ | Reuses scope findings, dates and prices. |
| MOD-10 | Job files | Handle requested local changes and select current records and methods. | Path selection, collision checks and recovery of the working source. | PKG-02 | MOD-01 | Local file tool | accepted | tools/job/ | No new system of record. |
| MOD-11 | Delivery guidance | Carry the bid example, organisation description and source questions. | How practice and a proposed answer are expressed. | PKG-01 | MOD-01, MOD-04, MOD-10 | Readable files | accepted | methods/delivery/ | File handling only on request. |
| MOD-12 | Project edition | Combine identified App inputs with the Project addition and supply both outputs. | Selection, staged composition and output provenance. | PKG-06 | MOD-02, MOD-03, MOD-11 | Build, then existing host or offline file | accepted | edition/ | No dependency on a live job. |
| MOD-13 | Build verification | Use App's verifier and check the Project binding before selection. | How the verified output relates to the selected Project source. | PKG-06 | MOD-02, MOD-03, MOD-12 | Local verification tool | accepted | tools/verify/ | The operator decides trust. |

The six worksheet modules share one convention for labelled values.
MOD-04 supplies the checked ranges in IF-07. Reference them by label.
Only a supported value enters arithmetic. A required unknown leaves
the dependent answer open, even if a sheet would silently sum past it.
An independently supported order total can survive an unknown split.
Keep one editable source per calculation. IF-08 preserves a saved case.

The engineer supplies scope, effort and release assumptions. Dates and
bookings feed duration pricing. Changing a rate alone cannot reschedule
work. A different sequence is a separate trial. The assessment uses those
same calculations. MOD-05 alone checks correspondence between independent
records. The team judges the match. Pricing, commercial decisions and
charge accounting use those findings.

Use `prepare-sources-and-dbm` for the basis. In L, only WORKING_ITEMS
selects `project-decomp` and `project-setup`. Respect the separate role
limits on `scope-of-work` and `dependency-extract`. Select exact paths
from the agreed breakdown **before** reading scopes or declarations.
The [recursive reader](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/tools/deliverables/cli.py#L112-L150)
can discard the live need before a filter sees it. Use bounded reads of
the selected files and discard partial answers on error. Keep discovery
separate from loading or running a method. For a Project-guided job
write, including one requested in conversation, use IF-18 or leave a
draft. The file tool controls only its own effects. Native editors and
general host actions retain their own controls (Q-02).

Try the bid example in a fresh web assembly of App's
[engineering guide](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/frontend/desk/discoveryText.ts#L278-L288).
Preserve its options, Skills and standalone file. At A, a retained
[build](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tools/frontend.mjs#L22-L36)
requires a clean Git revision. App [stages both outputs](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tools/verify.mjs#L104-L145)
in one sealed inventory. Keep the Project binding outside it. A disposable
check proves no retained build's origin. Composition still needs proof
(Q-05). Worksheets and local checks can travel separately.

## Interface Register

The external definers L, T and A refer to the exact selections above.
`in step` follows the named source or host, `free` changes with its callers,
and `versioned` keeps earlier forms readable. A stored form specifies what
must survive, leaving native formats open. The local commands describe
planned operations. The job supplies permitted evidence of outside
decisions. The design includes no connection to a budget service.

| InterfaceID | ProviderModuleID | Kind | Offers | MustHold | DefinedBy | ChangeRule | Standing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| IF-01 | MOD-01 | cross-repository | Published Skills, helper entry points, resources and notices | Check origin, edition, role limits and companions. A name grants no authority. | L | in step | exists |
| IF-02 | MOD-01 | stored format | Breakdown registers, ScopeOfWork.md and deliverable.yaml | Preserve accepted IDs, scope criteria and separate receiver uses. A filename alone cannot identify the current copy. | L | in step | exists |
| IF-03 | MOD-02 | process | Desktop selection, bundled recovery and host settings | Match desktop identity and version. Retain access to reporting and sharing choices. | T | in step | exists |
| IF-04 | MOD-02 | network | Existing T3 conversation, file and Workflow operations | Keep the chosen host and destination. A stored step does not prove a fresh read. | T | in step | exists |
| IF-05 | MOD-03 | cross-repository | App source, assembly, checks, verifier, assets, licences and notices | Use the identified source, locks and compatible T3 selection. Preserve attribution. | A | in step | exists |
| IF-06 | MOD-03 | stored format | App frontend, offline HTML, Markdown Skill and saved file selections | Compare the supplied outputs. A quoted cell or passage is a snapshot. | A | in step | exists |
| IF-07 | MOD-04 | stored format | Labelled worksheet value and basis | VALUE includes explicit zero. UNKNOWN lacks support. ABSENT confirms no item. Require a valid state and a nonblank entry for VALUE. Before reuse check version and applicable job, case, selection, owner, source revision, units, method, refresh and recalculation. Separate trials from saved inputs. | DEL-01-01 | versioned | accepted |
| IF-08 | MOD-04 | stored format | Editable case and retained evidence | Preserve IF-07 and its version, prior inputs, calculation version, result and replay limits. A chat trial needs no file. | DEL-01-04 | versioned | accepted |
| IF-09 | MOD-05 | in-process | Coverage, assignment and charge matches | Use IF-07 and independent literal keys, units and portions both ways. Missing or ambiguous matches qualify the answer. | DEL-02-01 | free | accepted |
| IF-10 | MOD-05 | in-process | Activity release and reason | Name supplier, use, timing and evidence. Keep need, promise, receipt, adequacy and permission distinct. | DEL-02-05 | free | accepted |
| IF-11 | MOD-06 | in-process | Logic dates, resource bookings, spans and waits | Carry IF-07 and IF-10 conditions. Show unserved work and capacity conflicts separately from precedence. | DEL-04-01 | free | accepted |
| IF-12 | MOD-07 | in-process | Line contributions and cost totals | Carry IF-07 and relevant IF-09 findings. Count each purchase and duration charge once. | DEL-03-01 | free | accepted |
| IF-13 | MOD-07 | in-process | Charge on a checked span | Use IF-07, IF-11 dates and one stated hire rule, including idle days where applicable. | DEL-03-03 | free | accepted |
| IF-14 | MOD-08 | stored format | Offer, award and basis comparison | Use the same IF-07 labelled references for supplied records and calculated results (IF-11 dates and bookings, IF-12 costs). Keep IF-09 findings, issued versions, team judgments and separate evidence for each effective baseline. | DEL-05-01 | versioned | accepted |
| IF-15 | MOD-08 | in-process | Decision as of a date | Use IF-09 findings and apply supplied confirmation once per decision from its effective date. No submission or retry. | DEL-05-02 | free | accepted |
| IF-16 | MOD-09 | in-process | Incurred and remaining amounts | Use IF-07 and IF-09 to count each charge once against IF-12. Keep totals distinct from their splits. | DEL-05-03 | free | accepted |
| IF-17 | MOD-09 | stored format | Dated forecast and alternatives | When using IF-26, retain the team's change reference, question, affected uses and source revision for that issue. Later readings leave it intact. Preserve IF-07 states and version, IF-08 evidence, IF-11 bookings, IF-12 costs with IF-13 hire rule and charge, IF-15 decisions and IF-16 splits. | DEL-05-04 | versioned | accepted |
| IF-26 | MOD-09 | in-process | Change under assessment | Use the team's reference and question. Explain which position could change and why. Cite IF-07 source revisions and only relevant IF-09 scope and IF-10 uses. Leave uncertain links open. This input confers no authority. | DEL-07-01 | free | accepted |
| IF-18 | MOD-10 | command line | Local file or folder request and effect report | Confirm revision, target, operation, authority and permitted recipient at effect. Preserve originals. No uncertain write or silent transfer. | DEL-02-02 | free | accepted |
| IF-19 | MOD-10 | stored format | Selected job folders and current records | Use IF-02 identities before traversal. Restore empty folders through IF-18 and report missing content separately. | DEL-02-03 | versioned | accepted |
| IF-20 | MOD-10 | stored format | Job references to local and published methods | Resolve chosen source and version with companions. Storage and discovery cannot start execution. | DEL-02-06 | versioned | accepted |
| IF-21 | MOD-11 | stored format | Editable profile description and source references | Use IF-18 to copy only selected permitted material under a new identity. Keep actual appointments with the job. | DEL-01-02 | versioned | accepted |
| IF-22 | MOD-11 | stored format | Delivery example and draft guidance | Identify the IF-07 basis and any trial. Route explicitly requested job writes only through IF-18. Otherwise keep a draft, including on refusal or an unavailable route. | DEL-01-03 | versioned | accepted |
| IF-23 | MOD-12 | cross-repository | Project frontend and build identity | Bind the Project revision separately to the inventory digest for both outputs, selected App revision, Library edition and T3 version. Preserve assets and notices. | DEL-06-01 | in step | accepted |
| IF-24 | MOD-12 | stored format | Project-supplied offline file and identity | Identify the exact Chirality.html in IF-23 with both revisions and Library edition. Open and edit without T3, a job or a network. | DEL-06-02 | in step | accepted |
| IF-25 | MOD-13 | command line | Preselection findings for the operator | Use IF-05 to verify both outputs against the independent digest and installed desktop identity and version. Check IF-23 against the selected App and Project revisions before loading. Show source, builder, access, who can change it and host choices. The operator decides. | DEL-06-03 | in step | accepted |

## Allocation

A mark records a definition or edit. Calling an operation creates no
landing. A new file is an addition even when it must take its turn in a
shared module. External sources remain untouched. Trials and comparison
suites outside the supplied product land in none.

| DeliverableID | Contribution | Where it lands | Interface defined |
| --- | --- | --- | --- |
| DEL-01-01 | Ground a result | MOD-04 adds, MOD-04 defines | IF-07 |
| DEL-01-02 | Describe and reuse a practice | MOD-11 adds, MOD-11 defines | IF-21 |
| DEL-01-03 | Answer a bid question | MOD-11 adds, MOD-11 defines | IF-22 |
| DEL-01-04 | Reopen a calculation | MOD-04 adds, MOD-04 defines | IF-08 |
| DEL-02-01 | Match assignments and amounts | MOD-05 adds, MOD-05 defines | IF-09 |
| DEL-02-02 | Respect a file request | MOD-10 adds, MOD-10 defines | IF-18 |
| DEL-02-03 | Prepare and select current work | MOD-10 changes, MOD-10 defines | IF-19 |
| DEL-02-04 | Check a contribution | MOD-05 changes | — |
| DEL-02-05 | Explain a release | MOD-05 adds, MOD-05 defines | IF-10 |
| DEL-02-06 | Find the chosen method | MOD-10 changes, MOD-10 defines | IF-20 |
| DEL-03-01 | Price an effort | MOD-07 adds, MOD-07 defines | IF-12 |
| DEL-03-02 | Count a purchase once | MOD-07 changes | — |
| DEL-03-03 | Reprice a hire | MOD-07 changes, MOD-07 defines | IF-13 |
| DEL-04-01 | Explain dates from logic | MOD-06 adds, MOD-06 defines | IF-11 |
| DEL-04-02 | Book finite capacity | MOD-06 changes | — |
| DEL-04-03 | Compare staffing choices | MOD-06 adds | — |
| DEL-05-01 | Reconcile offer and award | MOD-08 adds, MOD-08 defines | IF-14 |
| DEL-05-02 | Read a decision at a date | MOD-08 adds, MOD-08 defines | IF-15 |
| DEL-05-03 | Reconcile incurred and remaining cost | MOD-09 adds, MOD-09 defines | IF-16 |
| DEL-05-04 | Assess the changed forecast | MOD-09 adds, MOD-09 defines | IF-17 |
| DEL-06-01 | Build the selected frontend | MOD-12 adds, MOD-12 defines | IF-23 |
| DEL-06-02 | Supply the standalone file | MOD-12 adds, MOD-12 defines | IF-24 |
| DEL-06-03 | Check a candidate before selection | MOD-13 adds, MOD-13 defines | IF-25 |
| DEL-06-04 | Prove both recovery routes | none | — |
| DEL-06-05 | Compare general capabilities | none | — |
| DEL-06-06 | Check delivery work on an update | none | — |
| DEL-07-01 | Trace a change to affected work | MOD-09 adds, MOD-09 defines | IF-26 |

### Shared edits

Work in each row proceeds one contribution at a time in the stated
order. A row counts all landings on that module. Separate rows may
progress independently when their inputs are ready. There is no generic
extension point to maintain.

| Module | Deliverables | Packages | Treatment |
| --- | --- | --- | --- |
| MOD-04 | 2 | 1 | order: DEL-01-01 > DEL-01-04 |
| MOD-05 | 3 | 1 | order: DEL-02-01 > DEL-02-04 > DEL-02-05 |
| MOD-06 | 3 | 1 | order: DEL-04-01 > DEL-04-02 > DEL-04-03 |
| MOD-07 | 3 | 1 | order: DEL-03-01 > DEL-03-02 > DEL-03-03 |
| MOD-08 | 2 | 1 | order: DEL-05-01 > DEL-05-02 |
| MOD-09 | 3 | 2 | order: DEL-07-01 > DEL-05-03 > DEL-05-04 |
| MOD-10 | 3 | 1 | order: DEL-02-02 > DEL-02-03 > DEL-02-06 |
| MOD-11 | 2 | 1 | order: DEL-01-02 > DEL-01-03 |
| MOD-12 | 2 | 1 | order: DEL-06-01 > DEL-06-02 |

PKG-05 stewards the assessment worksheet. PKG-07 adds its own example
and selection of affected work there so the forecast can use the same
references. The order protects shared edits. A team can account for
charges and prepare a forecast without a change notice.

| Other shared material | Treatment |
| --- | --- |
| Build and offline inspection instructions | order: DEL-06-01 > DEL-06-02 |
| Comparison instructions | order: DEL-06-05 > DEL-06-06 |

**Handwritten dependency manifests.** For each shared manifest, take
DEL-02-02, DEL-02-03, DEL-02-06, DEL-06-01 and DEL-06-03 in that
sequence, keeping only the writers of that file. Once the files are
known, check each adjacent pair by hand against the later writer's
declared need for the earlier edit. If DEL-02-06 and DEL-06-01 edit
different manifests, this rule creates no need between them. Other
inputs still apply. For example, DEL-06-03 needs the DEL-06-01 inventory
even with separate files. The setup reader checks the tables above
and cannot evaluate the manifest condition.

Name shared Project manifests and locks when selecting tools. Regenerate
locks with the chosen package manager after each manifest edit. Keep
upstream locks intact. The build lead regenerates inventories and retains
the digest separately. The integration lead regenerates each combined
test workbook from identified sheet revisions and checks the actual
ranges on recalculation. Edit the sources and cases freely within the
team's authority. Never hand-edit generated copies or locks. Keep prior
tasks and results as reference data. Explain replacements and repeat
affected comparisons on fresh copies.

## Examination and Integrated Path

### First use

**DEL-02-01 carries the first integrated check at phase 2.** Once
DEL-01-01 can identify the source and case and a practitioner has a
compatible worksheet, use the two installation rows from
[Gauges, exercise 1](../../docs/TWO_GAUGES.md#try-to-break-the-answer).
The estimator selects the estimate revision and independent order list.
Resolve both sets of keys through IF-07 before counting. Missing, stale
or ambiguous evidence leaves the check open. Here the orders have Inlet
with W1 and Outlet with W2, once each. Recalculate in the worksheet.

For these two complete orders with literal text keys, try this call
for the selected site and order in A2 and B2.

`=SUMPRODUCT(--EXACT(Orders!A$2:A$3,A2),--EXACT(Orders!B$2:B$3,B2))`

The manager should see **two unmatched rows** for
Inlet with W2 and Outlet with W1, with both counts zero and the same
1,200 USD total. Correct and reorder the rows. Each count becomes one.
Inspect the returned site, reference, source revision and finding together.

Now list Inlet with W1 twice in the estimate. Both counts are one.
Checking from the orders back to the estimate reveals two assignments
for Inlet and none for Outlet. Also check amounts, units and splits.
A hand calculation checks the expectation. Only the recalculated sheet
shows what reached the manager.

The owner can see this local result before a complete schedule or desktop
build. For the first **hosted** comparison the integration lead uses the
same checked copies after DEL-06-05. Open the saved results in the
trusted Project candidate. Use **Compare** on two identically wrong
copies and quote the selected findings into an unsent draft. Expect
[App's comparison](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/frontend/workbook/compare.ts#L127)
to report no difference and the sheet to flag both errors. Check the actual
selection and revisions. This tests the handoff separately from the
formula and keeps the existing viewer. The full update comparison waits
for DEL-06-06 and the dated cases.

### Inputs and checks

The phase is the earliest planned point for the full examination. Only the
listed inputs and shared edit orders constrain the work. Inputs are needed
by the row's examination, or before the operation where authority or
safe selection matters. Each lead supplies its own small synthetic examples
from the cited PRD, accepted objective or Gauges unless another source is
named. Use approved copies for host trials. A local check marked Yes can
be repeated cheaply while working. It cannot establish behaviour on a
different machine.

| DeliverableID | Phase | Inputs and source | Expected examination and observation | Cheap? |
| --- | --- | --- | --- | --- |
| DEL-01-01 | 1 | P09–P10, Q-01 worksheet and one source used twice. | Refresh once. Switch job, case, selection, method and units separately at equal value. Only affected uses lose support. Distinguish zero, unknown, absent and a blank. Keep a chat trial distinct. | Yes |
| DEL-02-02 | 1 | P10–P11 and two disposable revisions with stated authority, target and recovery copy. | Create one requested folder. Refuse stale or occupied targets. Report actual effects. Only a verified requested transfer changes the working source. Unknown authority leaves files alone. | Yes |
| DEL-01-02 | 2 | DEL-01-01 basis, DEL-02-02 copy rules and the two organisations in PRD lines 455–457. | Start in conversation. Correct an unfamiliar record's use. Copy a practice and change its review requirement. The first bid keeps its basis and the copy confers no appointment. | Yes |
| DEL-01-04 | 2 | DEL-01-01 source fields, an eight-hour estimate and an editable copy in the chosen tool. | Change hours, then rate independently. Restore the original, read its IF-07 version and flag a stale cache. Repeat on another machine for OBJ-006. | Yes locally |
| DEL-02-01 | 2 | DEL-01-01 basis, Gauges site orders and a sample invoice citing the undivided 1,500 order in exercise 6. | Swap equal-cost orders, reorder correct rows, omit and duplicate a portion. Neither `w1` nor `W*` matches `W1`. Return keys, units and gaps both ways. Match the invoice to the order by its literal key. With no site breakdown, leave each site's share unknown. Change the key alone and flag the mismatch. | Yes |
| DEL-02-03 | 2 | DEL-02-02 file operations, Library layout and two selected deliverables from PRD lines 451–452. | Repeat after checkout. Restore folders, retain edits, flag missing work. Historical copies never enter the reader. Ambiguous live paths leave the answer incomplete. | Yes |
| DEL-03-01 | 2 | DEL-01-01 labelled values, Gauges offer hours and independent rate arithmetic. | Eight hours at 75 USD per hour gives 600. Removing the rate leaves hours supported and cost open. Distinguish an absent purchase from an unpriced one. | Yes |
| DEL-01-03 | 3 | DEL-01-02 practice, DEL-01-01 basis, DEL-03-01 price and DEL-02-02 file operation. | Show 600 USD for design alone, two drafts without file edits and a late reply naming its case. Withhold IF-18 and retain only the draft. Repeat on the host for OBJ-001. | Yes locally |
| DEL-02-04 | 3 | DEL-02-01 match and DEL-02-03 current selection, with a schedule scope and two issues. | Detect missing, overlapping and unsupported work. A second forecast retains the first issue, scope and owner. | Yes |
| DEL-02-06 | 3 | DEL-02-03 current paths, Library packages, a job choice, a local namesake and a sample listing for another edition. | Find the adopted edition with Workflows off. No silent fallback or execution. Recheck the source after a wait. Repeat with a real edition change for OBJ-009. | Yes locally |
| DEL-02-05 | 4 | DEL-02-04 scoped work and P03's preliminary dimensions and certification example. | Layout remains supported while issue waits. Show the blocked activity and reason. A new reading can satisfy the same need. A changed purpose calls for authorised reconciliation. | Yes |
| DEL-03-02 | 4 | DEL-03-01 cost basis, DEL-02-04 checked assignments and the two versions of testing terms in Gauges. | Two tests under one 1,500 order count once. Without split evidence the total stands and site costs and labour remain unknown. | Yes |
| DEL-05-01 | 4 | DEL-01-01 basis, DEL-02-04 checked scope, DEL-03-01 design cost and supplied Gauges records R1, A1, P1 and B1. | In a separate offer trial, reference the calculated cost of eight design hours through IF-07. Remove the rate and restore it. The line goes from 600 to unknown and back without re-entry. R1 stays intact. Find the replaced demonstration, later specialist choice and unchanged deadline. Without B1, A1 alone approves neither budget nor schedule. Repeat with bookings and full costs for OBJ-005. | Yes |
| DEL-06-01 | 4 | Pinned App, T3, Library and build tools. Try a sample from phase 1. DEL-01-03 supplies the real example for the full check. | Rebuild separately with each addition. Run applicable App checks from the first output. Verify both entries and their provenance. Change the App reference for the update trial. | No, full builds |
| DEL-04-01 | 5 | DEL-02-05 release records, labelled durations and the Gauges calendar and precedence. | With access on day 4 and without resource or site sequencing limits the earliest handover is day 6. Flag a missing condition or circular chain. | Yes |
| DEL-05-02 | 5 | DEL-05-01 baseline record, DEL-02-02 file protection and Gauges B1 and C1. | Interrupt the inquiry and add a note. Reopen without confirmation, preserving the note and pending state. Two copies of C1 give 4,900 on day 4 and 5,300 on day 5 with no budget write. | Yes |
| DEL-06-02 | 5 | DEL-06-01 sealed pair, separate binding and App's offline checks. | Identify and exercise the supplied file itself with T3 closed and network off. Edit a Skill, save Markdown and check its contents. | Yes on a built copy |
| DEL-07-01 | 5 | DEL-01-01 references, DEL-02-01 matches, DEL-02-05 uses and supplied P1, day 4 progress, N1 and its correction (Gauges, exercise 5). | Ask which part of P1 to revisit. Trace one access delay to W2, leaving completed W1 intact. Show why the second reading corrects N1. Without that evidence leave the link open. Keep unrelated notices with the same date separate. | Yes |
| DEL-04-02 | 6 | DEL-04-01 network and Gauges resource availability, site rule and priorities. | A single kit in use at Inlet on day 4 pushes Outlet to day 5 and handover to day 7. Zero capacity exposes unserved work. | Yes |
| DEL-06-03 | 6 | DEL-06-01 inventory, DEL-06-02 file identity, independent digest and binding, App verifier and installed desktop. | Reject changed bytes, missing digest, wrong Project or App revision and wrong desktop before loading. A pass still leaves the operator free to refuse. | Yes with samples |
| DEL-03-03 | 7 | DEL-03-02 reconciled costs, DEL-04-02 checked bookings and Gauges hire terms. | Check four days at 100, then thirteen. Returning the kit costs 550 including one remobilisation, conditional on agreement. | Yes |
| DEL-04-03 | 7 | DEL-04-02 trace, DEL-01-04 cases and two independent one-day tasks with one or two crews. | Adding a kit alone leaves day 7. On the independent tasks, two crews reduce two days to one. Compare priority separately. | Yes |
| DEL-06-04 | 7 | DEL-06-03 verification, DEL-01-04 samples, operator and isolated desktops. For return to Project, a verified prior pair. | Restore bundled T3 and check restart before version change. Recover the old pair, then T3 alone when that desktop is unavailable. Preserve records and issues. | No, desktop trials |
| DEL-05-03 | 8 | DEL-03-03 priced spans and purchases, DEL-05-01 order evidence and Gauges day 4 return. DEL-07-01 precedes the shared edit only. | Reconcile 2,750 and 3,050. A matching invoice replaces the accrual without changing 5,800. With one undivided purchase and no test accrual evidence retain the total but leave site and incurred splits open. | Yes |
| DEL-06-05 | 8 | DEL-06-04 bundled recovery, DEL-06-02 supplied file, DEL-06-03 operator checks, App tasks and retained tasks for updates. | Compare the same tasks in App and Project on matching desktops. Without onboarding reopen the offline edit and use existing previews. Detect loss even if both candidates agree. | No, paired runs |
| DEL-05-04 | 9 | DEL-01-04 cases, DEL-05-02 decisions, DEL-05-03 costs, DEL-04-02 bookings, DEL-03-03 hire and Gauges actuals. Add DEL-07-01 for the change trial. | Without a notice, P1 assumptions give day 7 and 4,900. Expected access on day 14 gives day 16 and 5,800, nine days after plan and eight after contract. Day 15 gives day 17 and 5,900. Reopen the hire terms and repeat exercise 6 through the assembled forecast. No permission, entitlement or new baseline follows. | Yes |
| DEL-06-06 | 10 | DEL-06-05 comparison, DEL-02-06 choice, DEL-04-03 alternatives, DEL-05-04 forecast copies and prior results for all supported tasks. | Detect a swapped order, stale case or lost task. A missing comparison leaves adoption open. Retain the job edition, methods and issued results across a successful change. | No, paired runs |

### Three checks using the team's own records

- **DEL-02-01 · Match across groupings.** In the [gauge offer and plan](../../docs/TWO_GAUGES.md#what-survived-award),
  R1 groups design by task and P1 by site. Give the three rows distinct
  local keys. Keep each key literal. Use the team's explanation that the
  same 16 hours were split equally between Inlet and Outlet. Return the
  correspondence and its grounds in both directions. Withhold the
  explanation. The rows still total 16 hours on each side, but the
  attribution of the offer hours to the sites is now unverified.
- **DEL-02-04 · Check the combined responsibility.** In the
  [generator example](../../docs/PROJECT_ONTOLOGY.md#who-checks-that-the-engine-can-come-out),
  start with the brief and two extracts. Ask who checks clearance.
  Confirm the gap with the leads. Try assigning the same combined check
  twice and flag the overlap. With one agreed coordination scope, retain
  both discipline checks. Have both recipients cite the same room model.
  Revise the lift envelope. Recheck the tray route and clearance against
  that revision while preserving the evidence for the earlier issue.
- **DEL-05-04 · Join the job at day 4.** Use the [day 4 records](../../docs/ONBOARDING.md#joining-a-project-in-progress)
  to reconcile Inlet test report I1, its T1 order line and the D4 accrual.
  Withhold the order reference and flag the uncertain match. Distinguish
  the issued offer R1, the B1 approvals, work performed through day 4,
  the forecast based on N1 and the proposed budget increase. With only
  the forecast and funding decision, leave entry permission, technical
  acceptance of the work and commercial entitlement open.

### Who checks the combined result?

Each carrier repeats the [accepted objective](#objectives-to-challenge)
with the stated inputs. The register's `SupportsObjectives` gives the
contributing work. A carrier brings the pieces together and checks the
observable answer. Multiple contributions to one objective do not imply
that each needs every other one.

| Objective | Carrier | What must be ready and what to compare |
| --- | --- | --- |
| OBJ-001 | Practice lead | After DEL-01-03 compare the brief, correction and permitted profile copy with the returned scope and price. With DEL-06-05 try the hosted request on copies through DEL-02-02. Inspect files and the IF-18 report. Two drafts, a stale target and refused authority each leave files alone. An authorised request creates only the named case. |
| OBJ-002 | DEL-02-06 | Use the checkout and transfer cases from DEL-02-02 and DEL-02-03. Compare current paths and the live need before and after setup. |
| OBJ-003 | DEL-02-05 | Trace DEL-02-04 findings through the two uses. Confirm certification remains open after a layout reading arrives. Verify readings against test records, then withhold an elevation comparison without a common reference (PRD line 459). |
| OBJ-004 | Planning and estimating integration lead | With DEL-02-01, DEL-03-03 and DEL-04-03 compare independent orders, capacity and totals. Vary only access from day 6 to day 7 and recover finishes 8 and 9. |
| OBJ-005 | Commercial lead | Compare the reasons and separate approvals in DEL-05-01. In the same offer sheet try P1 as a new case. Reference DEL-04-02 bookings and dates when ready, then DEL-03-03 costs without re-entry. Check Outlet on day 5, finish on day 7 and 4,900 including 400 hire. Change access to day 6. Expect day 8 and 5,000 with R1 and B1 intact. |
| OBJ-006 | Evidence lead | After DEL-05-04 give a colleague both DEL-01-04 cases, the DEL-02-06 method choices and ordinary tools. Test stale evidence, switched replies, direct recalculation and recovery on a second machine. |
| OBJ-007 | DEL-05-04 | After correcting N1, reopen both forecasts. Recover the team's original question and change reference from DEL-07-01 with each issue's own source revision. Separately hold the 5,800 forecast and DEL-05-03 charges fixed. Interrupt DEL-05-02 with an unrelated edit. Keep the note and issued report. Two copies of C1 give budgets of 4,900 on day 4 and 5,300 on day 5. A pending extension changes no deadline. Count only the granted days from their effective date. |
| OBJ-008 | DEL-06-06 | Use DEL-06-01 to DEL-06-05 outputs and the first-use orders. Compare the selected App improvement, offline Markdown round trip and delivery findings on saved copies. |
| OBJ-009 | DEL-06-06 | With DEL-06-05 replay the earlier task despite its removal from both candidates and upstream checks. In a separate update with a changed Library edition check DEL-02-06 still finds the job's edition and issue. |
| OBJ-010 | Desktop lead | Use DEL-06-03 evidence before selection, DEL-06-04 for both recoveries and DEL-06-06 to compare the saved job after each switch. |

### What the build trials need

With the [pinned inputs and tools](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tools/README.md#L14-L27)
including Node and Chromium, the build lead can try a synthetic guide
entry before the bid text or any shared manifest edit. Then try the real
example separately. Each has its own text. Both trials change the same
Project input list and use the DEL-06-01 recipe to update the
[exported web copy](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tools/assemble.mjs#L66-L111)
of `discoveryText.ts`. Check the actual writes, including any recipe
edit. Leave upstream sources, the original choices and working build intact.

From the first candidate and on every update run App's
[direct checks](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/package.json#L10-L18)
(type checking, tests, offline build and browser tests) and full frontend
checks on Project, including the composed web sources. At A, use
[`--full`](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tools/frontend.mjs#L162-L194)
for chat, right panel, command palette, Office and PDF previews and the
[restart and restore tests](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tools/frontend.mjs#L217-L252).
Record skips as missing comparisons, including the three scroll tests
when `availableParallelism()` is below eight. Run them on a suitable
host before claiming coverage. Keep the actual desktop trials separate.

For DEL-06-05 the compatibility lead derives the first set of tasks
from [App's responsibilities and active requirements](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#L222-L400)
(at A, sections 3 and 4, REQ-05 through REQ-11) and checks them against
the capabilities actually supplied. Identify a task and observable result
for each capability, including offline work. A missing task is a gap.
Keep that comparison independent of the candidate's test list. Retain
earlier tasks when App changes and cover additions in the selected revision.
If App changes the commands, check which tests the new commands run.

App's
[offline test](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tests/offline.mjs#L11-L20)
opens `dist/Chirality.html`. Compare the inventoried file byte for byte
with that test input and App's standalone output. Run the browser checks
on the inventoried file itself. DEL-06-02 identifies and tests that same
output independently. Record any missing comparison.

For an update the build lead needs another identified App revision with
a demonstrable improvement (OBJ-008) and, for OBJ-009, a build selecting
a different published Library edition. The operator supplies isolated,
matching installations for both App and T3 pairings, including a real
desktop version change for OBJ-010. Samples can test refusals. Without
the actual inputs leave the affected comparison open.

### When to repeat a comparison

- The phase 2 match can run against supplied orders. It does not need
  setup, all groupings or a pricing engine. DEL-02-04 extends that check
  before the purchase and award comparisons depend on it. Keep the same
  key and portion rules for both directions.
- DEL-04-01 checks the distinction between a logic date, an absent booking
  and a supplied booking on a small example. DEL-04-02 supplies the finite
  bookings needed by DEL-03-03. Direct labour uses supplied effort earlier.
  Neither calculation has to wait for the other's final result.
- The change lead tests DEL-07-01 against supplied records before the
  forecast is available and after each later edit to MOD-09. For
  OBJ-007 the controls lead follows the selected revision through the
  actual bookings and hire calculation. Correcting N1 adds one hire
  day. Confirming C1 instead leaves the dates and hire alone. Check
  that neither supplies the missing written access.
- For DEL-05-04 at day 14 access, follow the actual worksheet ranges
  into the saved forecast. Remove the specialist split and accrual
  evidence. The 1,500 order and 5,800 total stand. Site, incurred and
  remaining shares stay unknown through recalculation and reopening.
  Retain the 1,300 continuous hire charge or the conditional 550 return
  terms with the corresponding 5,800 or 5,050 case.
- With DEL-06-06, repeat the access correction after a wait, first
  directly and then with an authorised Workflow if available. Keep the
  latter trial open without one. A replay of day 14 must not displace
  the corrected day 15 reading or invalidate unaffected work.
- Check both outputs together during assembly. DEL-06-04 can test bundled
  recovery on the first candidate. The upgrade trial needs a second
  verified pairing. DEL-06-05 completes the hosted comparison once bundled
  recovery works. DEL-06-06 checks delivery work. Only an update
  has a last adopted version. Keep the earlier tasks even if later App
  checks omit them. Adopt only after general and delivery checks pass.
  A loss fails the update even when App also removed the capability.
  Only the Project owner can change that condition.
- When a selected source, rule, default, shared file or build changes, the
  changing lead repeats the earlier examples it can affect. The integration
  lead follows the dependent modules and repeats affected objective checks,
  including through the real caller. Compare the intended difference with
  an unchanged case. In particular recheck assignments after a scope edit,
  hire and forecast after a booking change, and both workspace outputs and
  saved work after a build change.
- The design has no coupled core. The early checks can use fixed source rows,
  bookings or evidence independently. Keep the evidence rules in one place
  and the assignment check in one place. If the native tool forces copies
  of these rules or cannot carry the required identity, revisit Q-01 before
  relying on a second route.

## Coverage & Telemetry

**Revision G3.2 · 2027-01-01 UTC · Prepared for independent audit**

| Measure | Value |
| --- | --- |
| ScopeItemCount | 70 · 58 IN, 5 OUT, 7 TBD |
| PackageCount / DeliverableCount / ObjectiveCount | 7 / 27 / 10 |
| UnassignedScopeItems / ScopeItemsWithoutDeliverableMapping (IN) / UnmappedObjectives | 0 / 0 / 0 |
| ContextEnvelopeCounts | S 5, M 22, L 0, XL 0 |
| ModuleCount / InterfaceCount | 13 (3 external, 10 accepted) / 26 (6 existing, 20 accepted) |
| ModulesWithoutSteward / InterfacesWithoutOneDefiner | None / none |
| ContendedModules | 9, detailed in [Shared edits](#shared-edits) |
| ContendedModulesWithoutTreatment | None under the accepted orders |
| OpenIssuesByType | Tools 2 (Q-01, Q-03), reliance 2 (Q-02, Q-04), build and desktop 2 (Q-05, Q-06), cost 1 (Q-07), later choices 1 (Q-08) |

## Open issues

| ID | Choice | Affected work | Who can settle it and what waits |
| --- | --- | --- | --- |
| Q-01 | Instrument | DEL-01-01, DEL-01-04, DEL-02-01, MOD-04–MOD-09 | Practitioners and owner choose the first tool and check authority before the phase 1 worksheet trial. Test labelled states, literal keys, recalculation and portability. If formulas or scale fail, compare an existing tool on the same inputs. |
| Q-02 | Records and host actions | DEL-01-02, DEL-01-03, DEL-02-02, DEL-05-02, OBJ-001 | The organisation identifies permitted recipients, references, decisions and recoverable operations. The hosted trial tests the guided route only. Control of other host writes is unproven. The owner decides access, sharing and residual risk before reliance. No permission changes are proposed. |
| Q-03 | Setup | DEL-02-03, DEL-02-06 | The product owner and maintainers decide who supplies setup and local discovery. Verify the selected edition, tooling and an unwatched source location first. Without a safe destination or a complete current selection, defer the affected operation. |
| Q-04 | Qualification | DEL-02-01, PKG-03–PKG-05 | Engineering leads compare existing labour, network, levelling, staffing and explanation behaviour with its checks before adaptation or replacement. Use independent answers or a permitted comparison under matched inputs. Resolve discrepancies before reliance. The owner decides method changes and distribution subject to rights. |
| Q-05 | Build | DEL-06-01, DEL-06-02, DEL-06-05 | Maintainers must prove repeatable isolated composition, source and output identity, applicable checks, retained tasks and rights to assets. If the guide addition or unchanged offline file fails, return the choice of adaptation and cost. |
| Q-06 | Desktop | DEL-06-03, DEL-06-04 | App's [installed desktop check](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tools/verify.mjs#L160-L182) uses a macOS application bundle and PlistBuddy. Other platforms are unverified. The operator needs independent binding evidence and matching installations. Without a prior host only bundled recovery can be shown. No installation or trust is authorised. |
| Q-07 | Examination cost | DEL-06-01, DEL-06-04–DEL-06-06 and OBJ-006 | The owner and integration lead weigh full builds, paired desktop visits, recovery, a permitted Workflow and a second practitioner. Compare the team's usual tools with the same help and evidence. Until exercised, fitness and recovery remain open. |
| Q-08 | Later choices | SOW-048–SOW-054 | The owner can revisit SOW-048–SOW-054 on evidence from use. Keep reporting practices with the team and the delivery interaction subject to its own trial and decision. |

## Decision log

**[Group 1 · PR #7](https://github.com/sgttomas/chirality-project/pull/7)**
at `b20d66ededa8196b165c74d89fff931d6708084a`. The owner said
“I accept Group 1, carry on.” This settled the basis and limits,
vocabulary, 70 scope items and their classifications, ten objectives
and grounds for dividing the software work.

**[Group 2 · PR #9](https://github.com/sgttomas/chirality-project/pull/9)**
at `39647c932df150863e8fa9633d888f7cb633462b`. The owner said
“I accept Group 2, carry on.” This settled the seven packages, 27
deliverables, product structure, allocation, examination plan, order
and treatment of shared edits. Both independent examinations preceded
the owner's requested revision giving change management its own package
in G2.4. One change can explain several forecasts. The team can use
existing cases and files without a change register, compulsory form,
Workflow or automatic action. Dedicated software for disposition,
implementation and verification stays deferred under P14.

The first worksheet check can reveal an assignment error that survives
both a total and a file comparison. The design keeps general App and
delivery checks separate, orders shared edits and keeps one implementation
of each calculation.

**Group 3.** See this revision's pull request for the independent
audit of the exact commit and the owner's decision on downstream use.
Groups 1 and 2 leave [eight questions](#open-issues) open and accept
no cost, risk or trial result. This document alone grants no authority
to start setup, implement the design, change access or release software.

## Handoff for future software setup

After Group 3 acceptance, compare the decomposition and three registers
with the audited files before and after the authorised merge. Resolve
any byte differences before handoff. Give `project-setup` the merge
commit, pull request, accepted scope and limits, open conditions and
selection authorised for setup.

- Keep [Product Structure](#product-structure), [Interface Register](#interface-register)
  and [Allocation](#allocation) together in the structure file named
  by the project's entry instructions. Retain stewards, interface
  conditions and coarse roots. Identify `tools/job/` and `tools/verify/`
  as product sources for MOD-10 and MOD-13 in the entry instructions.
  Keep development-only checks outside those two roots.
- Match each selected deliverable's ID across its register row, folder,
  `deliverable_id` in `ScopeOfWork.md` and `id` in `deliverable.yaml`.
  Carry scope and objective references, anticipated outputs and
  [planned examinations](#inputs-and-checks) into scope and verification.
  Preserve [who checks each objective](#who-checks-the-combined-result)
  and the [first integrated use](#first-use).
- Once scope exists, use `dependency-extract` for each consumer's actual
  needs. Keep each use, source, condition and trigger distinct, including
  reciprocal needs, unknown sources and holds. Carry [shared edit orders](#shared-edits)
  into the receiving declarations. Check each applicable pair and its
  phase hints. A module dependency alone creates no deliverable need.
  A need commits no supplier.

The integration lead named for DEL-06-06 coordinates the combined
examinations throughout development. The [objective carriers](#who-checks-the-combined-result)
remain responsible for their own comparisons. At setup, reference the
check by objective ID in the carrier deliverable's verification entries.
For a role, use DEL-01-03 for OBJ-001, DEL-04-03 for OBJ-004, DEL-05-01
for OBJ-005, DEL-01-04 for OBJ-006 and DEL-06-04 for OBJ-010. The
planning and estimating integration lead carries OBJ-004 across both
packages. A reference identifies where to find the check. Run each
stage when its inputs are ready and report the evidence on the PR
that exercises it. Later trials stay open after an earlier local check.

## Companion inventory

| File | Package role | Use |
| --- | --- | --- |
| [DECOMPOSITION.md](DECOMPOSITION.md) | Working surface | Accepted basis, structure, allocations, planned checks and open choices |
| [Deliverables.csv](Deliverables.csv) | Authoritative companion register | Work, responsibilities, artifacts, links, sizes and phase hints |
| [ScopeLedger.csv](ScopeLedger.csv) | Authoritative companion register | One home per scope item, its status, source and reciprocal mappings |
| [ContextBudgetQA.csv](ContextBudgetQA.csv) | Authoritative companion register | Size, risk and recommended action for each contribution |

The registers govern their respective mappings in this decomposition.
This package contains no derived publications or setup records.
