# Working on a job with an agent

**Proposed interaction design** · [Product requirements](PRD.md) · [Two water-level gauges](TWO_GAUGES.md)

A project manager opens the job in the Project build of Chirality App.
An engineer has priced and scheduled the work in Excel. The manager
brings the award passage and the saved plan into the conversation.
With the offer, award and checked plan available, this is the exchange
we want to support.

> **Manager** — They still want both gauges, but the demonstration has gone. What
> changed, can we still make day 8, and where can I check the answer?

> **Agent** — Two gauges · saved plan P1 · Excel check using one kit.
>
> Yes, on P1's access assumptions. Award A1 replaces
> the demonstration in offer R1 with a data handover. Testing is still
> required at both sites. P1 finishes on day 7 if access arrives as
> expected. In **Plan/P1/Gauges.xlsx**, open **Award** for
> the scope change and **Bookings** for the day we need the kit at Outlet.

The manager can open the changed scope, the engineer can follow the hours
into the plan, and either can challenge the answer. Next week a colleague
should be able to repeat the calculation without the conversation.

**The first draft stays in conversation until the person asks for a
file. The first job uses App's existing files and previews.** This
walkthrough applies those decisions to the proposed first job under
P01–P12. Throughout the example, “App” refers to the general capabilities
available in that build. File names, sheet names and dialogue are examples.
The job keeps its own names and governing systems.

In this example the team maintains a combined estimate and schedule
under one deliverable. After setup, workbook paths such as
`Plan/P1/Gauges.xlsx`, `Cases/` and `Forecasts/` are relative to that
deliverable's [`Work/` folder](ORGANISATION_AND_PROJECT.md#the-project-environment).
The document store preserves the identified revisions.

Keep the identity of a result next to the answer, including in chat.
Use the shortest wording that distinguishes the job, selection, saved
sources, method, calculation route and any trial premise. These names
refer to specific versions retained by the team. A filename or a
matching finish date alone cannot establish which version was used.

## Where each participant works

| Surface | What the person does | What the agent gets or returns |
| --- | --- | --- |
| Conversation in App | Point to a passage, cell range, file or saved case. Explain the decision and ask for an investigation or a draft. | The message and supplied context, plus whatever authorised operations can actually read. Answer with the case, consequence, grounds and a route back to the work. |
| Project files in App | Find the relevant record. Inspect a saved version, compare workbook saves or quote a selection. | Refer to the exact record examined. A selected tab or moving cursor alone gives the agent no reliable target. |
| The job workspace on the selected T3 Code machine | Keep the job's files, methods and decisions where the team can reopen them. | Through permitted tools, read named files or run a calculation without changing the job. Write only a requested file or edit, then report what actually changed. |
| Word, Excel or the team's planning tool | Edit the document, formula, schedule or rule directly. Recalculate and save a distinct case. | Work from a retrievable saved version or a supplied extract. State what remains unverified. No access to unsaved edits is assumed. |
| The organisation's systems | Issue the offer, confirm access, record the award, approve the budget or authorise a change. | Use permitted evidence of those acts in the assessment. The responsible people and systems retain each decision. |

The manager's laptop and the machine running an agent may be different.
A path or an attachment in a message does not establish that both can
open the same working file. If the workspace has only an extract, name it,
limit the answer to that extract and return a proposed change the person
can use in the owning tool. Do not silently create another master.

### What a request changes

| Request in ordinary language | Where the result goes |
| --- | --- |
| “Revise the execution plan.” | Show the proposed replacement passage and its consequences in chat. |
| “Change the sequence again.” | Revise that conversational draft. No job file has changed. |
| “Save this as a new Word file called Field sequence.” | Create only the requested copy if supported and permitted. Return its location and identify the draft it contains. |
| “Replace the sequence in my working plan with this one.” | Check the intended file, section and version. If a colleague has edited it, show the difference before proceeding. Preserve unrelated edits and a way to recover the prior version. |

A request for a file can come in the opening message. Establish the
job, machine, destination and source revision from the request and the
team's agreed locations. Ask about any ambiguity. If the requested
name is already in use, report the collision and leave the existing
file untouched. Wait for a new name or an explicit instruction before
writing anything. Do not silently save a renamed copy.

An in-place edit needs an explicit request and a recoverable version.
The agent cannot infer from a saved file whether someone has unsaved
work. Establish that other edits have been saved or set aside and
that the file is closed for the update, then recheck the starting
revision. If a safe edit cannot be established, leave the file alone.
Offer text the person can apply or suggest a new copy. Wait for a file
request before creating that copy. Issuing or approving work remains a
separate decision in the responsible system.

### What the right panel shows

Use the current file list and previews. For example, open the saved
`Gauges.xlsx`, select the Outlet access cell, and choose **Add to message**.
The person can inspect the quotation and add a question before sending.
**Compare** lists other workbooks in the same workspace folder.
**Choose a file…** opens a local picker. If the plan and forecast
are in different folders on a remote machine, use their identified
records in the owning tool when the picker cannot reach them.

For “Show the days we pay for the kit but cannot use it”, the first
answer might be a nine-row table in chat. On request, a filter in a
worksheet can keep that view useful next week. A team can also develop
its own separate tools. No Project-specific tabs, dashboard catalogue
or new editor are required. If a second planner repeatedly opens the
wrong saved case, record which decision failed and try clearer references
before proposing a panel change.

## Follow one job

### Start with the delivery organisation · P01

**Manager, in conversation.** Name the organisation and point to its
saved profile if it has one. For example, “Use Field Team A's profile
for this offer. Here's the file.” If the agent cannot read the file,
provide a permitted extract and identify its source. For a new
organisation, [start with the agent's questions](ORGANISATION_AND_PROJECT.md)
or ask for a draft based on another profile. Review the description
and references in conversation, then ask to save the profile for reuse.

**Agent, in conversation.** Identify which methods the team normally
uses and where it maintains them. For example, the profile may point
to the estimating procedure. Establish which revision applies, then
ask where the rates for this offer come from. A missing rate leaves
the affected cost open. The team can still examine scope.

When the manager asks to save the job basis, include the profile
revision the team can retrieve or describe the practices used for this
offer. Keep the source revisions alongside them. A later edit to the
profile must leave that basis intact. Keep the client's request,
bid rates and job decisions with the job.

**Manager** — We also use a register you haven't asked about.

**Agent** — What do you use it to decide? Show me one entry and the
work it refers to. I can suggest where it fits and what else it affects.

See [onboarding a new bid or a job in progress](ONBOARDING.md) for
examples of placing a new input, correcting the agent's interpretation
and tracing an order across work and cost records.

### 1. Prepare the offer · P01–P04

**Manager, in App.** Open the job folder. Quote the request for two
sites and the required date from the brief. Add the passage to a draft message,
review the context and send the request.

> Draft the offer and execution plan. Keep the costing internal.
> Show where we depend on access by others.

**Agent, in the job workspace.** Identify the applicable sources and
existing records. Start with the earliest missing contribution. Use
the team's chosen methods for the design basis, scope and dependencies.
Return draft wording and an estimate table in the conversation.
Show exclusions, assumptions and unanswered questions beside the work
they affect. Preserve the incoming brief.

> **Agent** — Two gauges · offer draft in chat · calculated from the
> brief and your allowances. I get 4,600 USD. Design, installation
> and testing each take 16 hours across the two sites. The demonstration
> adds eight. That's 56 hours at 75 USD plus four hire days at 100 USD.
> I still need access dates to check the finish. No files have changed.

**Engineer, in the working files.** Confirm the proposed sequence,
quantities and rates. Check separately what lets the team design a
site and what permits entry. A drawing may answer the first question.
The site authority's written permission answers the second. The manager
can iterate in the conversation, then request selected files.

> **Manager** — In the job's Drafts folder on our project machine,
> create Offer.docx, Execution plan.docx and Gauges.xlsx from this
> draft. Put the estimate and schedule in the workbook. Leave the
> client brief alone.

This request covers two documents and a workbook during initial
definition. It leaves registers and scopes alone. Suppose the team
then accepts the decomposition and requests setup. It identifies the
deliverable responsible for each draft and asks to copy the agreed
revision into that deliverable's `Work/` folder for all further edits.

For each file, check the copy against the agreed revision and identify
the file in `Work/` to the team as the sole working source. Retain the
original in `Drafts/` unchanged with its revision history. If the copy
fails, cannot be verified or would overwrite an existing file, the
original remains current. Report the problem and wait for direction.

| Contribution in this example | Editable home and review surface |
| --- | --- |
| Basis, offer and execution plan | `Basis.md`, `Offer.docx` and `Execution plan.docx`. Review text in App or the document editor. Edit Word documents in Word. Keep one working source for each document. |
| Packages, deliverables and scope coverage | A Markdown decomposition with `Deliverables.csv` and `ScopeLedger.csv` where tabular registers help. Inspect in a table viewer or spreadsheet. Preserve identifiers as text. |
| A particular deliverable | In `PKG-nn/DEL-nn-nn/`, `ScopeOfWork.md` describes the intended result and `deliverable.yaml` records what the receiver needs and when. `Work/` holds the materials developed for that result. |
| Quantities, rates, cost and resource bookings | `Gauges.xlsx` in Excel. The engineer owns the inputs and formulas. In this small job a dated table in the workbook is the working schedule. |

The agent can draft wording or formulas in the conversation if it
cannot edit the chosen format safely. The practitioner puts the edit
into the document or workbook, checks it and saves. To check a new
formula, the engineer can enter an independently worked example and
compare the calculated result in Excel.

Use one authoritative home per fact. If a planning application already
owns the schedule, identify that plan and the dated export used by
the workbook. Revise dates in the plan and refresh the export.
Keep a source link or permitted snapshot of
the version used for each issued result.

**Return to the manager.** Link the files actually saved and identify
assumptions needing a decision. The estimate is 4,600 USD.
The manager chooses the offered 6,000 USD price and day 8 commitment.
The authorised issuer checks the outward material and issues R1
through the team's usual procedure. Nothing in the request to draft
sends the offer or discloses the internal workbook.

### 2. Carry the offer into execution · P03–P07

The manager opens signed award A1 in the document viewer and quotes
the new handover requirement. The agent compares that passage with
R1 and checks the rest of the agreed scope where available. If only
a passage is available, the reconciliation remains partial.

The agent first shows the comparison in the conversation. A useful row
names the offer item, applicable award clause or decision, work taking
it forward, treatment and unresolved differences.

| What the manager sees | What the engineer checks |
| --- | --- |
| Both designs remain. One offer item now serves two site packages. | Eight hours for Inlet and eight for Outlet. Check each site against its work order. |
| The client dropped the demonstration and added data handover. | Remove the former eight hours. Add eight hours after both tests. The total alone cannot distinguish the two obligations. |
| Both tests remain. The team chose a specialist. | Remove 16 internal hours and count one 1,500 USD order covering two tests. Retain dates and access needs for both. |

The manager requests a new working copy based on R1, with the comparison
on **Award** and the revised schedule on **Bookings**. The engineer
recalculates and checks it in Excel. The team retains the checked
`Plan/P1/Gauges.xlsx` and its sources as the P1 revision in its
document store. Subsequent forecasts get their own revisions.
The opening exchange takes place against P1.

The planner checks the **Bookings** sheet. On day 4 the kit is in use
at Inlet. Even if Outlet access is available that morning, installation
waits until day 5. Compare the earliest finish from precedence and access
alone, day 6, with the feasible day 7 finish after applying the kit
and sequencing rules.

The manager can now distinguish the awarded price of 6,200 from the
4,900 cost plan P1. The day 7 planned finish leaves one working day
before the contractual deadline. The manager separately obtains budget
and schedule approval B1. Preserve the issued R1, the signed A1, the
plan used and the approval evidence. A revised workbook cannot stand
in for any of those acts.

### 3. Ask about a change · P08–P12

It is the end of day 4. The team's saved progress return D4 records
both designs and the Inlet field work complete at planned cost.
The engineer has typed 14 in an open Excel copy. The saved P1 workbook
still says 4.

> **Engineer** — What if Outlet access moves to day 14? Compare keeping
> the kit with returning it. Leave the plan alone.

**Before calculating.** The agent can use 14 as an explicit hypothetical
input. It cannot claim to have read the unsaved cell. If the request
were only “explain this change” with an older quote, the agent should
identify the saved value and ask for the changed value or a recalculated
save. Preserve a colleague's concurrent edit. If the working file has
changed since it was read, compare again before proposing an edit.
If the engineer still has unsaved work, let them save or set it aside
in Excel before any requested change to that file.

**What the agent can return.** If the user supplies only the number
14, the agent can explain the premise. A priced answer also requires
the work, dates, rates and calculation rules. If the hire terms are
missing, return any supported dates and leave the price open. If a
quote and the saved plan disagree, show both versions.

**During the comparison.** Use the same saved P1, day 4 actuals and
selected Outlet work in both cases. Apply the alternative rules in
isolation. A person can recalculate in Excel on copies. An agent with
an authorised calculation tool can run the same cases on the workspace
machine. Either route must identify what it calculated and check the
returned result against the selected work.

| On the job's workbook | What to examine |
| --- | --- |
| **Inputs** | Outlet access, working day, kit availability and the two hire rules. Distinguish the day 14 trial from the saved day 4 premise. |
| **Bookings** | Installation on day 14, test on day 15, handover on day 16. Trace the kit to its assigned site on each active day. |
| **Hire** | Continuous hire from day 3 through day 15 costs 1,300. Four active days and one remobilisation cost 550. |
| **Forecast** | Compare each hire cost plus 4,500 of other costs with the 4,900 approved budget. |

If neither route can recompute a result, say what was last saved and
what cannot be verified. A larger job can use an external scheduler.
Check the input revision and returned run before relying on its dates.

**An answer in App might read**

> **Agent** — Two gauges · Outlet trial in chat · P1 and D4 · local
> calculation of continuous hire and return with remobilisation.
>
> I used day 14 from your question. P1 still says day 4.
> Both cases finish on day 16 if written access arrives
> then. That's eight working days late. The job costs 5,800 with
> continuous hire, or 5,050 if the supplier agrees to take the kit
> back and return it immediately when needed. The 750 saving comes
> entirely from hire. P1 and B1 are unchanged.

To check the saving, the engineer can inspect nine idle days on
**Hire**. Avoiding 900 of hire incurs 150 for remobilisation. The
handover date stays fixed because both cases use the same bookings.

### 4. Decide what to keep · P07–P12

The date on screen can have several meanings. The manager's request
determines the target. The agent should name the target and any
unsatisfied condition before a consequential change.

| The person says | What changes and where |
| --- | --- |
| “Try day 14.” | Return a comparison in conversation. Leave saved working records untouched. A transient answer has no promise of replay. |
| “Save both cases as separate Excel files in the job's Cases folder.” | Create `Cases/Keep.xlsx` and `Cases/Return.xlsx` as new trials. Retain P1 and D4 as sources, day 14 as a message assumption, each hire rule and the calculation status. Leave the working forecast unchanged. |
| “Revise the forecast using the notice.” | Check the notice, case and reporting date. Show the changed inputs, cost and finish in chat. Leave the workbook alone. |
| “Save the continuous-hire forecast as a new F1 workbook in Forecasts.” | Create `Forecasts/F1.xlsx` from the checked P1 and D4 records, citing notice N1 for the access expectation. Keep P1 and both trials intact. Identify the new file and what remains to be checked. |
| “Prepare a change assessment.” | Draft the affected work, forecast, alternatives and outstanding decisions in chat. Only “Save the assessment in Access assessment.md” or an equivalent file request creates a document. No external submission follows. |
| “Has the extra budget been approved?” | Check the permitted record in the responsible system or its supplied evidence. If unavailable, say so. Only a confirmed decision counts, once, from its effective date. |

Here the manager receives site notice N1 before preparing the forecast.
It supports an expectation of day 14 access. It grants no entry, price
increase or extension. The supplier still needs to agree to alternative
hire. A manager adopting a working forecast does not change B1 or
the contract.

**If the person switches cases.** The manager asks about revision K1
of `Cases/Keep.xlsx` and opens `Cases/Return.xlsx` before the answer
arrives. Both finish on day 16. Suppose the team retained K1 and its
Excel calculation check in the job's document store.

> **Agent** — Two gauges · Outlet · continuous-hire trial ·
> `Cases/Keep.xlsx` revision K1 · recalculated and checked in Excel.
> With P1, D4 and your day 14 assumption, the 13 hire days cost 1,300.

If someone has since saved K2 at the same path, the answer and check
still belong to K1. Mark K2 unverified until it has its own check.
If the reply lacks its basis, reopen the intended revision and check
again. If the case cannot be established, withhold the conclusion.
Do not infer the case from matching numbers.

**Check a generated workbook.** Creation establishes only that the
file exists. Mark its results unverified until Excel or a calculation
tool qualified for the method has refreshed the relevant inputs,
recalculated and checked the results, and the checked revision has
been saved. If this step needs the engineer, say exactly what to do
and leave the calculation open. Apply this to the original estimate,
both saved trials and the working forecast.

### 5. Reopen the work without the conversation · P08–P12

A colleague opens the checked `Forecasts/F1.xlsx` in Excel. One
**Result** sheet can provide the following information. These entries illustrate a
checked working forecast following the notice. In a job, the references
must resolve to the actual saved records.

| Field | What the colleague sees |
| --- | --- |
| Subject | Two gauges · Outlet access · end of day 4 · working forecast F1 |
| Source and comparison | Site notice N1, expected access day 14. Progress return D4 through day 4. Compare with the retained P1 schedule, B1 budget and A1 deadline. |
| Selection | Outlet installation W2, specialist test, shared kit hire and final data handover. Inlet work W1 is complete. |
| Method | Inlet first, one kit, consecutive working days. Continuous hire at 100 USD per day from day 3 through the last test, inclusive. |
| Result | 2,750 incurred + 3,050 remaining = 5,800 USD. Day 16 finish. Nine days later than P1, eight later than A1. |
| Limits | Written access outstanding. An alternative hire arrangement has no supplier agreement. |
| Calculation evidence | Identify the saved workbook and method revision, inputs refreshed, host or tool that ran and the results checked. Mark any missing evidence beside the affected result. |

Keep links to the source rows, formulas, dated bookings and evidence
with the result. Where the team cannot retain a source, say what can
still be established. A resumed Workflow may return a stored result.
Opening a workbook may trigger calculation. Neither observation by
itself proves that the intended calculation ran on current inputs.

**Direct check.** In a copy of F1, change only expected access to
day 15. Recalculate and inspect the bookings. Installation moves to
day 15, the specialist test to day 16 and handover to day 17.
Continuous hire now covers 14 days. The forecast rises to 5,900.
The colleague can recover F1 unchanged and explain the extra 100
without opening App. If a saved result still says 5,800, inspect
the refresh and calculation before relying on it.

## Try the interaction before building more

| Try this with a second person | What to look for |
| --- | --- |
| Ask for two revisions and inspect the job after each. Then ask for one new case file. | The draft stays in chat. Only the requested file appears. The original and the unrequested case stay untouched. |
| Repeat the new-file request with the same name. | The agent reports the occupied name and waits. The original is unchanged and no second file appears. |
| Start in a new conversation with a saved workbook and a passage from the award. | Can the engineer identify the revision, see what the agent received and find what still needs confirmation? |
| Switch from Keep to Return and save K2 at the Keep path while the K1 answer is pending. | The reply identifies the job, case, revision and check. Neither K2 nor Return inherits the K1 verification. |
| Reverse W1 and W2 on two equal-cost installation rows. Compare two copies with the same error. | The workbook comparison alone can show no difference. The work orders identify the wrong sites. Have the practitioner correct the mapping and check the effect. |
| Interrupt the local check for order C1. Save an unrelated note. Reopen with no confirmation, then with duplicate copies of the same confirmed 400 increase effective day 5. | The note remains. The unconfirmed outcome stays open. The day 4 report retains 4,900. The day 5 comparison uses 5,300 once. Project sends no budget update. |
| Hand over the saved cases and permitted records without the original conversation. | Can the recipient change the assumption and the method separately, reproduce the old answer, and explain which records they were unable to verify? |

## Scope of the proposal

The walkthrough assumes a [Project build that keeps pace with App](PRD.md#taking-an-app-update).
It illustrates the intended experience. No such build has been qualified yet.

The [App revision examined](https://github.com/sgttomas/chirality-app/tree/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/frontend)
has no store or picker for delivery organisation profiles. This proposal
uses conversation and existing file views. [Profile storage, sharing and
references across machines](PRD.md#decisions-still-open) remain open.

[App's workbook and document interactions](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/README.md#ask-about-a-workbook)
support quoting saved selections into a message for the person to send.
A quote omits the job revision. The viewer normally shows saved values.
It may calculate when results were never saved or the workbook requests
calculation on opening. Neither route establishes Excel recalculation.
The previous save available in **Compare** lasts only until reload.
For a workbook too large to display in full, quoting and comparison
are unavailable. PDF quotation needs the desktop viewer and selectable
text. If a selection cannot be shared, identify the gap and use an
authorised passage or extract with its source.

A Skill can help an agent ask the right questions. A calculation tool
must supply the results it claims. A Workflow may coordinate repeated
steps when enabled. No run status settles a project decision.

The [Library's project register conventions](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/project-decomp/resources/contract.md#register-bindings)
and [separate uses of a supplier](https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/dependency-extract/SKILL.md#refresh-by-meaning)
inform the example. Existing jobs keep their own arrangements. The
project-specific checks and the experiences above are design proposals.
They have not been demonstrated in a deployed integration.

The first draft and panel choices are settled. The examples leave open
which native formats can be safely written on the selected host. Qualify
each file operation, recalculation route, access boundary and recovery
procedure before relying on it in live work.
