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

The product owner accepted a limited basis for software decomposition
at [checkpoint B in PR #6](https://github.com/sgttomas/chirality-project/pull/6).
The sole normative source is [docs/PRD.md](https://github.com/sgttomas/chirality-project/blob/b28a3a5b4903f67372abcd4c1942d11b8613de34/docs/PRD.md)
at `b28a3a5b4903f67372abcd4c1942d11b8613de34` on `main`. The tree matches
the examined and repaired candidate `dbb72a35c37b3eb275ddaabc8e6f0b231c1cb035`.
P01–P12 and their shared conditions for use, preservation and examination
cover the delivery organisation, bid, award and a dated change assessment.
The guides, working ontology, walkthrough and gauge example illustrate
choices. They add no requirements.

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

`SourceRef` cites the pinned PRD by line and the checkpoint decision where
relevant. `IN` identifies an outcome. Ordinary tools or Skills may already
meet it. The choice of software comes later. `OUT` records exclusions
from the first scope. `TBD` leaves additional software undecided.
Profiles and jobs stay outside the product repository.

### What can we establish from the work in hand?

| ScopeItemID | InOutStatus | Statement | SourceRef |
| --- | --- | --- | --- |
| SOW-001 | IN | Use a saved profile or begin in conversation. During onboarding the agent learns relevant practices, including QA/QC, verification, validation, controls and reporting. Let the team save the description and references for reuse. | P01 95–108 |
| SOW-002 | IN | Copy only selected, permitted descriptions and references into a distinct profile. Recheck applicability and access. Leave appointments, approvals, exceptions and job records behind. | P01 110–113 |
| SOW-003 | IN | Distinguish usual practice, job facts and evidence in unfamiliar material. Let practitioners add or correct relationships in their own terms. | P01 115–124 |
| SOW-004 | IN | Revisit affected uses after a correction. Keep uncertain uses open and show which answers depend on missing or conflicting evidence. | P01 119–134 |
| SOW-005 | IN | From a brief, show supported work, exclusions, assumptions, constraints and decisions needed for an estimate or date. | P01 126–138 |
| SOW-006 | IN | Join an existing job at the date in question. Reconcile identifiers and distinguish issued, authorised, performed, forecast and proposed work. | P01 126–142 |
| SOW-007 | IN | Preserve the basis of retained work in the job root, including responsible people, source revisions and retrievable profile revision or practices used. Explain a chat-only answer's basis in chat without changing files. | 51, P01 126–134, P10 262–269, 276–279 |
| SOW-008 | IN | Support the five Skills of the selected Library edition from design basis to agreed breakdown and requested setup within their role limits. Recheck sources on return with or without a T3 Workflow. | 32–35, P01 144–148 |
| SOW-009 | IN | On request for a new engineering job, provide `Work/` beside each deliverable's `ScopeOfWork.md` and `deliverable.yaml`, plus `skills/`, `tools/` and `workflows/` at the job root. | P01 150–156 |
| SOW-010 | IN | Repeat setup to restore omitted folders, preserving local files and flagging conflicts or missing work. | P01 134, 158–159 |
| SOW-011 | IN | Exclude examples and archives from queries and checks of current work, even with matching identifiers. | P01 160–161, 382 |
| SOW-012 | IN | On a requested transfer, make the verified copy in `Work/` the sole working source. Ordinary copies, collisions and failed transfers leave the original current. | P10 265–269, 380 |
| SOW-013 | IN | Trace objectives and scope to job packages, deliverables, owners and criteria. Show gaps, overlaps and unsupported work. | P02 163–174 |
| SOW-014 | IN | Give every contribution a home in the job breakdown after setup. Retain ongoing responsibility across updates. | P02 166–170, 384 |
| SOW-015 | IN | When a question requires comparing groupings, preserve local identifiers and reasons for matches. Flag gaps before attributing work, cost or dates. | P02 176–179 |
| SOW-016 | IN | Keep each recipient's use, required input, supplier, condition and timing distinct through reordering. | P03 181–184 |
| SOW-017 | IN | Distinguish supplier undertaking, receipt, recipient's judgment of adequacy and authority to use an input. | P03 184–188 |
| SOW-018 | IN | Explain which activity waits on a need and what releases it. | P03 186–188 |
| SOW-019 | IN | Reconcile results with scope and needs. Where meaning changes, coordinate authorised revisions to the affected scope, design basis or breakdown. | P03 190–195 |

### What can we offer and what did we agree?

| ScopeItemID | InOutStatus | Statement | SourceRef |
| --- | --- | --- | --- |
| SOW-020 | IN | Price direct labour with the estimator's quantities, effort, rates and allowances. | P04 197–202, 354–358 |
| SOW-021 | IN | Include supported quotations and purchases without inventing a split or labour hours. | P04 203–204, P06 218–220 |
| SOW-022 | IN | Reconcile estimate totals to contributions, exposing units, currency, time basis, rounding, shared costs, omissions, repeats and partial coverage. | P02 173–174, P04 197–204 |
| SOW-023 | IN | Build the activity network and show dates from sequence, calendar and release conditions alone. | P05 206–211, 354–358 |
| SOW-024 | IN | Level work against available resources and priorities. Explain dates, waits, conflicts, unserved work and risks from bookings. | P05 206–211, 354–358 |
| SOW-025 | IN | Compare the effects of changing sequence and changing staffing or other capacity separately. | P05 210–211, 356–358 |
| SOW-026 | IN | Reprice duration charges over the resulting spans under the team's hire terms. | P04 198–200, P05 212 |
| SOW-027 | IN | Check assignments, amounts, units and coverage both ways between priced scope and activities, including splits and combinations. Qualify unsupported matches. | P06 214–220 |
| SOW-028 | IN | Assemble the offer's scope, exclusions, plan, resources, dates, cost, client price and premises still needing commitments. Preserve each issue. | P04 202, P07 222–225 |
| SOW-029 | IN | Help the team compare offer and award both ways through regrouping. Keep its judgments and reasons for work retained, changed, removed, added or unresolved distinct from later internal choices. | P07 225–230 |
| SOW-030 | IN | Identify budget and schedule baselines from separate approval evidence and effective dates. | P07 230–231 |

### Can a colleague check the answer and assess a change?

| ScopeItemID | InOutStatus | Statement | SourceRef |
| --- | --- | --- | --- |
| SOW-031 | IN | Offer starting methods and examples. Let teams retain adaptations and find chosen versions of Skills, tools and workflows through job instructions. Saving neither authorises nor starts execution. | 32–35, P08 237–251, 383 |
| SOW-032 | IN | Vary inputs and rules separately. Recover the prior plan and explain each case's inputs, policies, method and calculation versions and replay limits. | P08 237–244 |
| SOW-033 | IN | Reference facts without duplicate entry. Identify owner, location, revision, meaning and observed, assumed or calculated status. | P09 253–260 |
| SOW-034 | IN | Show refresh and recalculation evidence. Flag stale results, changed meanings and unverified connections even when amounts match. | P09 255–259 |
| SOW-035 | IN | Keep drafts and revisions in conversation until a file or edit is explicitly requested. Use existing App files and previews. | P10 262–274 |
| SOW-036 | IN | Resolve the target and revision before writing. Preserve originals and report actual changes and outstanding work in the owning tool. | P10 265–269, P11 294–297 |
| SOW-037 | IN | Tie even late replies to job, subject, selection, source revisions, method and case. Label chat-only trials and distinguish assumptions from saved inputs. Recheck changed context. | P10 276–284 |
| SOW-038 | IN | Let a colleague inspect, change and recalculate saved work on another machine with ordinary tools, without App, agents or a development environment. | P10 286–288, P11 295–297 |
| SOW-039 | IN | Respect authority at the point of action and recipient limits. Where authority is uncertain, confine help to permitted examination or proposals. | P11 290–297 |
| SOW-040 | IN | Resume an interrupted assessment against the budget owner's record, preserving intervening edits and leaving unconfirmed decisions open. | P11 299–304 |
| SOW-041 | IN | Count confirmed orders once from their effective dates in comparisons, preserving the baseline and earlier reports. | P11 303–306 |
| SOW-042 | IN | Trace a finding through affected scope and uses. Recalculate remaining work, capacity, dates and cost at the reporting date. | 87, P12 310–319 |
| SOW-043 | IN | Reconcile incurred charges, outstanding commitments and remaining estimate without counting any amount twice. | P12 313–315 |
| SOW-044 | IN | Compare forecast and alternatives with plan, approved budget and contract dates. Include pending effects when they are the team's best expectation, independently of permission, technical acceptance or commercial entitlement. | P12 315–319 |

### Where does the first scope stop?

| ScopeItemID | InOutStatus | Statement | SourceRef |
| --- | --- | --- | --- |
| SOW-045 | OUT | Submit or retry a budget change from Project. | P11 299–306 |
| SOW-046 | OUT | Run simulations. | 364–366 |
| SOW-047 | OUT | Optimise a roster. | 364–366 |
| SOW-055 | OUT | Impose a fixed intake, catalogue of relationships, execution path or reporting cycle. Teams may develop their own. | PR #6, Excluded portions, 68–73, P01 121–124, P08 250–251 |
| SOW-056 | OUT | Require a new editor, automated approval service, shared server or database, purchasing suite, dedicated desktop, dashboard catalogue, embedded dashboard, new App feature, live selection or live workbook state before the first job can proceed. | 46, 89–91, P10 271–274, 371–374 |
| SOW-048 | TBD | Dedicated software for recurring controls and reporting. | P13 321–331 |
| SOW-049 | TBD | Software to administer a change through disposition. | P14 333–343 |
| SOW-050 | TBD | Dedicated closure and handover software. | P15 345–350 |
| SOW-051 | TBD | A dedicated App interaction if users repeatedly lose the examined revision. | P10 271–274, 426–430 |
| SOW-052 | TBD | Additional calendars. | 431–435 |
| SOW-053 | TBD | Additional currencies. | 431–435 |
| SOW-054 | TBD | New risk models. | 431–435 |

## Objectives to challenge

Try these examples with practitioners. Ranges trace each objective to
scope items. The examples exercise selected conditions within them.

| ObjectiveID | What a practitioner should be able to demonstrate | Scope items |
| --- | --- | --- |
| OBJ-001 | Explain the 600 USD in chat without setup or file changes. Have the engineer correct which test a record covers. Revisit affected answers only. Copy a profile without transferring appointments or changing an earlier bid. | SOW-001–SOW-005, SOW-007, SOW-020, SOW-035, SOW-037 |
| OBJ-002 | Repeat requested setup after checkout. Recover empty folders and the live need despite an archived namesake. Try an ordinary copy and a transfer to an occupied destination. Both leave the original current. | SOW-008–SOW-012, SOW-036 |
| OBJ-003 | Detect unassigned scope, overlapping assignments and work without an agreed basis. Reorder two uses of one input. Show why layout can proceed while issue awaits certification. Updating a schedule leaves its continuing scope intact. | SOW-013–SOW-019 |
| OBJ-004 | Explain the gauge plan's 4,900 USD and day 7 finish. Detect reversed site orders despite equal totals. Show why adding a kit alone cannot override the sequence. | SOW-020–SOW-027 |
| OBJ-005 | Recover the offer. Identify the handover replacing the demonstration despite equal hours, the separate choice of specialist and the evidence for baseline approval. | SOW-028–SOW-030 |
| OBJ-006 | Save a local Skill, tool and workflow. A colleague finds the chosen versions through job instructions despite a namesake. Neither step starts a run. Switch hire rules, identify the earlier reply's case, reject a stale result and reproduce 5,800 versus a conditional 5,050 USD without App. | SOW-031–SOW-039 |
| OBJ-007 | Join the gauge job at day 4 and recover the interrupted assessment from records effective then. Reconcile 2,750 incurred and 3,050 remaining. Forecast day 16 against days 7 and 8 while access remains unconfirmed. Given duplicate evidence of one 400 USD increase effective day 5, compare against 4,900 on day 4 and 5,300 on day 5. | SOW-006, SOW-039–SOW-044 |

## Evidence and open choices

The first exercise uses one currency, one calendar, a fixed crew arrangement
and explicit hires (PRD lines 371–376). Compare specified staffing cases
separately. Teams can already provide controls and reports as deliverables.
The owner can reconsider SOW-048–SOW-054 with evidence from use.

- **External responsibilities** (SOW-008, SOW-035, SOW-040). App
  (`43d2b9b5`) compares saved workbooks and quotes cells. A quote proves
  neither revision nor recalculation. T3 Code hosts conversation and optional
  Workflows. The Library supplies published Skills. The manager acts in the
  budget system. Project would read its record (PRD lines 28–35, 299–306).
- **Tools** (SOW-026–SOW-027, SOW-051, SOW-056). A worksheet can price
  hire over a checked span. The team chooses which days count. Two copies
  can agree on swapped orders, so check against the orders themselves.
  SOW-056 excludes only prerequisites. Custom tools and small callable
  calculations remain options. Choose formats with practitioners and
  justify any new App interaction separately
  (PRD lines 53–62, 89–91, 426–430).
- **Setup and discovery** (SOW-008–SOW-011, SOW-031). PR #6 reports that
  Library 5.4.0 helpers omitted folders and a historical declaration
  displaced a live need. Engineering deliverables need `Work/`. Software
  and non-software projects share the need for root `workflows/`. The
  choice of who supplies setup and local method discovery remains open.
  Check that storing definitions cannot trigger execution (PRD lines 150–156, 418–421).
- **Calculation coverage** (SOW-020–SOW-027, SOW-032). No predecessor
  structure, implementation or reference results accompany the basis. Engineering
  leads should assess existing calculations with their checks before
  replacement. Compare contributions, allocations, dates, capacity,
  refusals and repeatability under identical inputs and policies. Reuse
  requires a permitted comparison or independent answers, resolved
  discrepancies and distribution rights (PRD lines 354–369).
- **Reliance** (SOW-002, SOW-034–SOW-039). Which profile storage,
  sharing, cross-machine references and native workbook and scheduling
  tools can the owner and practitioners support? Test recovery and
  recalculation against ordinary practice. The organisation judges its
  records and authority. Access, changes to reference methods, fitness
  and distribution remain owner decisions (PRD lines 400–440).

## Companion inventory

`DECOMPOSITION.md` is the group 1 working surface. There are no companions.
All objective mappings to software deliverables await a later decision.
