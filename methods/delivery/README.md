# Start an engineering project

**New job.** Copy the **New project** folder to your working location.
Name the copy for the job, read its `AGENTS.md` and open that folder in
App or T3 Code. Keep this kit separate. Tell the agent where the kit is
and which sources it may use. You can begin with a passage from a brief.

> Help me start this job. Find out who will deliver it and how we work.
> From the brief, draft the design basis, a breakdown and the questions
> worth settling first. Show me what we can already estimate or plan.
> Keep the drafts in chat.

**Already underway?** Keep your existing job and its instructions. Open
its own folder. Identify the decision, date and records to use.

> Pick up the decision from the saved work. What did we rely on, what
> changed, and what can we still stand behind? Leave the files alone.

## Choose where to begin

- [Describe your organisation](Organisation.md). Start with one example,
  bring a saved profile, or copy selected practices for another team.
  Leave procedures, standards and templates where you maintain them.
- [Work from a brief](Initiation.md). Try an enquiry with a missing plan.
  Follow one requirement through a working design basis, the division
  of work, a deliverable's scope and the inputs it needs.
- [Try a fictional bid](Start.md). Open **Two gauges** separately.
  Ask what Inlet design costs, then change the Outlet drawing date or
  mounting detail. Compare the agent's answer with the saved plan.
- [Keep a question open](Workflows.md). Two optional T3 guides can hold
  your place. The conversation and file procedures work with Workflows off.

In the Project web build these starting points appear in **Skills →
Project paths** and **Discover → Follow a project**. Choose **Start an
engineering project**, **Resume an engineering project** or **Try the
Two gauges bid**. The kit also works with the original App or T3 Code.
Extracting it makes no change to your frontend.

Ask for a particular file when you want to keep something. Include the
sources, revisions, profile or practices used, assumptions and unresolved
questions with the result. A colleague should be able to continue from
the job records without the conversation. Only the people responsible
can decide whether to issue, approve or act on the work.

**Try an estimate.** Open a copy of `Labour.xlsx`. Fill in the blue
fields for one case, check the effort and rate sources and recalculate.
Enter zero for no extra hours. A blank rate should leave hours available
and cost open. This starter handles up to ten direct labour lines in USD.
Use a separate case for a change. If a formula is lost, reopen a clean
copy. The sheet does not refresh records or calculate a selling price.

**Can the team meet the date?** [Try an estimate with a schedule](Estimate.md).
Start with a blank copy or change the access date in the separate
Two gauges P1 example. Compare the daily bookings and the cost of waiting.

## For the agent handling the job

Use the helper on a trusted local copy, with Python 3.10+, PyYAML
and a POSIX system. Check with `python3 -IB -c 'import yaml'`.
Isolated mode ignores user site packages. Some Library procedures also
need Git and zsh. Use absolute physical paths and ordinary single-link
files. Keep one writer at a time. Keep paths and reports private.

These examples start in the extracted kit. Replace the sample paths
and recipients with the ones actually agreed. Use only sources you have
permission to read. On a real job, confirm its selected edition, layout,
roles and any local adaptations before using the kit.

```sh
KIT="$(pwd -P)"
JOB="$KIT/Two gauges"
python3 -IB "$KIT/Project.pyz" methods
python3 -IB "$KIT/Project.pyz" guide "$JOB" --using Brief.md --using DBM.md
python3 -IB "$KIT/Project.pyz" guide "$JOB" --select DEL-02-01 --using Brief.md
python3 -IB "$KIT/Project.pyz" status "$JOB" --select DEL-02-01
```

- `methods` checks the five kit Skills, roles and companion files.
  Read the relevant Skill and its resources. Resolve a different method
  from the job's own instructions. A similar name cannot settle the choice.
- `guide` works from an empty job or a selection. It identifies relevant
  methods, missing records and questions to revisit. Repeat `--using`
  for named job inputs. Check changed revisions against the basis of the
  earlier answer. A missing input leaves dependent claims open. The
  scope carries its accepted references. Coverage hints in the register
  can be incomplete. Resolve any material disagreement with the team.
- `status` checks selected live scopes and declarations. It reports
  distinct uses and missing folders. Omit `--select` here only to check
  the whole register. A read error invalidates a combined answer.
  Neither command searches archives, establishes acceptance or saves state.

### Requested new files

For a requested save, preview the exact bytes on standard input. On a
disposable copy of the sample, try a new planning note.

```sh
NOTE="execution/PKG-02/DEL-02-01/Work/Access.md"
printf '%s\n' 'Trial only. Check Outlet access before booking.' |
  python3 -IB "$KIT/Project.pyz" save "$JOB" "$NOTE" --using Brief.md --recipient "Bid team"
```

Use UTF-8 Markdown, text, CSV or YAML, or an XLSX workbook. Exclude
host instructions and automatically loaded files. Review the proposed
parents too. A new file cannot replace an original or transfer ownership.

**Apply a preview.** Check the actual request, source revisions,
permitted material, recipients, paths and whether the destination has
any automatic loaders. If authorised at that moment, repeat the same
command and input with `--apply CONFIRMATION --authorised --unwatched`,
using the returned confirmation. These flags record the caller's judgment.
They cannot verify permissions or detect watchers. On a refusal or
changed input, keep the draft and reassess. Inspect actual effects after
any interruption. Folder creation has no batch rollback.

### Save or reuse a profile

For a requested profile, use `save` with the team's chosen existing
profile folder as the root and a new filename. Send only the approved
description and references. Use a distinct name and revision for a copy.
For example, if the team has identified `OFFICE` and profile A1, check
its revision with the job or preview a selective copy to B1.

```sh
python3 -IB "$KIT/Project.pyz" guide "$JOB" --profile "$OFFICE/A1.md"
printf '%s\n' 'B1. Plan the design and checking hours together. Confirm guide Q4.' |
  python3 -IB "$KIT/Project.pyz" save "$OFFICE" B1.md --profile "$OFFICE/A1.md" --recipient "Team B"
```

Use `--profile` on each operation relying on that profile. It checks
the selected file's fingerprint without copying its contents. Separately
check the permitted selection, access to referenced materials and fit
for the new use. A profile change cannot revise an earlier job's basis.

### Requested engineering setup

Check the accepted breakdown and handoff described in
[Initiation](Initiation.md). Preserve existing arrangements. For a new
job the helper uses `execution/_Decomposition/DECOMPOSITION.md` and
`Deliverables.csv`. The examples below show **individual previews**
for a selected contribution. Substitute its numeric ID and actual
paths. Only apply a requested operation as described above, then inspect
its effect before continuing. Never replace a missing original with
an empty declaration.

1. Use `guide` on the selected work. For a new contribution,
   `scaffold` prepares its numeric folders and initial declaration using
   the registered name and the Library 5.4.0 format. Existing records
   stay intact. An empty list of needs means none have been declared yet.
2. Have an eligible contributor author the actual scope. Use `save`
   for the requested new `ScopeOfWork.md`. Start it with `---` in UTF-8
   without a byte order mark. Check the saved scope with
   the Library and against the agreed work. The helper checks the
   selected document's structure. A placeholder cannot support authoring
   needs. The team checks that the scope actually describes the result.
3. Examine the recipient's actual uses and inputs. For the first needs
   of a pristine scaffold, verify a separate, permitted recovery copy
   of its exact original bytes. In the example below the separately
   requested `save` of `Work/Initial.txt` can create `Work/` first.
   Check the proposed parent folder in the preview and the saved bytes
   before editing. The edit takes just the `needs:` section on
   standard input. Keep distinct uses and omit exact duplicates. Examine
   any flagged self-reference before applying. If there are no needs,
   leave the empty list intact.
4. Check the scope and declared needs with `status`, then preview
   `prepare` for the selected work. It adds any missing `Work/`,
   `skills/`, `tools/` and `workflows/` folders and preserves the
   recovery copy. Check expected files separately with `--using`.

```sh
D="execution/PKG-02/DEL-02-01"
python3 -IB "$KIT/Project.pyz" scaffold "$JOB" DEL-02-01 --recipient "Bid team"
python3 -IB "$KIT/Project.pyz" save "$JOB" "$D/ScopeOfWork.md" --recipient "Bid team" < "$SCOPE"
python3 -B "$KIT/Library/tools/scope_of_work/validate_scope_of_work.py" "$JOB/$D/ScopeOfWork.md" --require-verification-kind
python3 -IB "$KIT/Project.pyz" save "$JOB" "$D/Work/Initial.txt" --using "$D/deliverable.yaml" --recipient "Bid team" < "$JOB/$D/deliverable.yaml"
python3 -IB "$KIT/Project.pyz" initial-needs "$JOB" DEL-02-01 --recovery "$D/Work/Initial.txt" --recipient "Bid team" < "$NEEDS"
python3 -IB "$KIT/Project.pyz" status "$JOB" --select DEL-02-01
python3 -IB "$KIT/Project.pyz" prepare "$JOB" --select DEL-02-01 --recipient "Bid team"
```

Here `SCOPE` and `NEEDS` refer to permitted draft files if available.
The agent can supply the same bytes directly. Include any other inputs
relied on with `--using`. Repeat setup only for the affected work.
For later edits, nonstandard layouts, transfers or unavailable operations,
return a draft and identify the remaining action in the owning tool.

### If setup stops partway

Inspect the selected folder, including hidden files, before retrying.
An interrupted write can leave a temporary `.deliverable-` or `.needs-`
file. The helper names it and stops. Compare it with the intended content,
the current target and any recovery copy. Keep the last usable revision.
Have the person responsible resolve the interrupted write before a fresh
preview. Never treat a temporary file as current or replace a partially
written original on the strength of its name.
