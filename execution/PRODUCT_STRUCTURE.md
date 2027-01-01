# Chirality Project software structure

This is the current structure for developing Chirality Project. The
[accepted design](_Decomposition/DECOMPOSITION.md#product-structure)
identifies what remains to be built. See the
[planned examinations](_Decomposition/DECOMPOSITION.md#examination-and-integrated-path)
and [open choices](_Decomposition/DECOMPOSITION.md#open-issues).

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
