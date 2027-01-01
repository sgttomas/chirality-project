# What should Chirality Project help a team do?

**Group 1 proposal · Awaiting the owner's decision.**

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
OBJ identifiers below describe the software proposal. A job keeps its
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

## Companion inventory

`DECOMPOSITION.md` is the group 1 working surface. There are no companions.
All objective mappings to software deliverables await a later decision.
