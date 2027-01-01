# Start an engineering project

Open **one job folder** in T3 Code. Keep the other folders alongside
the job or in a separate location the agent can read. The supplied
Library, tools and examples live outside your job.

**Try the example.** Open **Two gauges**. In a new conversation say

> Read AGENTS.md, Brief.md and DBM.md. What can we price now? What
> happens to our estimate and proposed sequence if the Outlet drawing
> arrives on day 3? Leave the files alone.

Look for 600 USD for Inlet design. The two-site allowance of 1,200 USD
assumes equal effort. A late drawing alone moves work to day 3.
Now say the mounting detail differs. The team needs a new allowance
for Outlet. The Inlet estimate should still stand. In **Two gauges**,
open `Design-plan.md` and `Inlet.xlsx` in
`execution/PKG-02/DEL-02-01/Work/` to check the answer.

**Begin your own job.** Copy **New project** to your working location
and name the copy for the job. It contains only reading instructions.
Review them before opening it. For an existing job, retain its entry
instructions and use this guide separately. Identify the kit location
and share only the files and passages you intend the agent to examine.

> Start from our brief. Find out how we deliver work, then draft a
> design basis, an initial breakdown and the important open questions.
> Show me what we can already estimate or plan. Keep the draft here.

Use [Start](Start.md) for an example of two drafts and
[Organisation](Organisation.md) to develop your own description.
Bring your procedures and plans by reference. There is no intake form.
In App, use **Skills → Start an engineering project** and the existing
files and previews. Ask for a specific file when you want to keep it.
Recover decisions from saved records on return. Unsaved conversation
alone won't let a new participant recover the work.

**Try an estimate.** Open a copy of `Labour.xlsx` from the extracted kit.
Fill in the blue fields for one case, check the effort and rate sources
and recalculate. Enter zero for no extra hours. A blank rate should
leave the hours available and the cost open. This starter handles up
to ten direct labour lines in USD. Use a separate case for a change.
Edit only the blue cells. If a formula is lost, reopen a clean copy.
The sheet does not refresh your records or calculate a selling price.

## For the agent handling the job

Use the commands below only on a trusted local copy. The practitioner
can work in conversation and ordinary files without running them.
The helper needs Python 3.10+ with PyYAML on a POSIX system.
Check with `python3 -IB -c 'import yaml'`. Isolated mode ignores user
site packages. Use an interpreter or virtual environment that provides
PyYAML. The supplied Library methods may also use Git and zsh. Use
absolute physical paths and single-link files. A hard-linked checkout
needs a separate ordinary copy.
Here `KIT` is the extracted folder with this README and `JOB` is the
chosen job. Keep the two separate. This example starts in the kit folder.

```sh
KIT="$(pwd -P)"
JOB="$KIT/Two gauges"
python3 -IB "$KIT/Project.pyz" methods
python3 -IB "$KIT/Project.pyz" status "$JOB" --select DEL-02-01 --using Brief.md --using DBM.md
```

The first command checks the five published methods and their companions.
Follow the job's selected edition and roles. The second reads only the
selected live scope and declaration, names the work area and preserves
distinct uses of an input. Omit `--select` to check the whole register.
Repeat `--using` for expected files, including work from an earlier session.
Keep their fingerprints with a saved case if needed. Recheck changes
against the earlier basis. A matching file alone cannot prove adequacy.

### Requested new files

For a requested save, preview the exact bytes on standard input.
For example, on a disposable copy of the sample, try a new planning
note in the responsible deliverable.

```sh
NOTE="execution/PKG-02/DEL-02-01/Work/Access.md"
printf '%s\n' 'Trial only. Check Outlet access before booking.' |
  python3 -IB "$KIT/Project.pyz" save "$JOB" "$NOTE" --using Brief.md --recipient "Bid team"
```

The preview lists every missing parent it would create. Use only
permitted UTF-8 documents (Markdown, text, CSV or YAML) or XLSX workbooks.
Keep host instructions and automatically loaded files out of this
route even if their names happen to be accepted. Keep original
records intact. Save a separate revision if requested. A copy cannot
change which working source is current.

### Requested engineering setup

After agreement, use the Library's current project convention. Keep
`DECOMPOSITION.md` and `Deliverables.csv` in `execution/_Decomposition/`.
Keep each numeric ID under its agreed package. The team authors
`ScopeOfWork.md` and `deliverable.yaml` through the selected methods.
Use the new-file procedure for each requested document. Then preview
the missing `Work/` folders and root `skills/`, `tools/` and `workflows/`.

```sh
python3 -IB "$KIT/Project.pyz" prepare "$JOB" --recipient "Bid team"
```

**To apply either preview**, check the actual request and all proposed
paths. Only when authorised at that moment, repeat the same command and
input with `--apply CONFIRMATION --authorised --unwatched`, substituting
the returned confirmation. Confirm that intended recipients may receive
the material and the destination has no automatic loaders. These flags
record the caller's judgment. They cannot verify permissions or detect
watchers. Recheck if anything changed. If uncertain, keep a draft.

Work with one writer at a time. Inspect the effect report and actual
files, especially after interruption. Creation is exclusive, without
overwrite or batch rollback. Repeating preparation restores empty folders
after checkout. It cannot recover missing files. Check for those separately.
If one contribution is missing its scope or declaration, use `--select`
to prepare just the agreed contributions that have both records.
No command installs a frontend, runs a workflow or changes host access.
