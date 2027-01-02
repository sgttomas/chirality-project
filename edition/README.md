# Try the engineering guide

In the Project web build, open **Skills → Project paths**. The same
choices appear on **Discover** under **Follow a project**. These three
paths offer App’s five engineering Skills. Choose whichever helps with the
decision in front of you.

- **Start an engineering project** with your own brief. Describe a
  similar job or bring a [team profile](../methods/delivery/Organisation.md).
  Ask for a first [design basis and breakdown](../methods/delivery/Initiation.md)
  and what you can already estimate.
- **Resume an engineering project** in its own folder. Name the decision
  and date. Ask which saved revisions apply, what changed and what can
  continue. Keep the job’s instructions.
- **Try the Two gauges bid** for a [fictional example](../methods/delivery/Start.md).
  The Inlet allowance applies to design alone. Equal effort at Outlet
  is a trial assumption.

The [local kit](../methods/delivery/README.md) travels separately. Its
`New project/AGENTS.md` gives starting instructions. Only **Two gauges**
comes with worked records. Opening a guide does not load the kit, create
a job or save a draft. Start in chat and request a specific file when
you want one. App’s standalone file keeps its original guide.

## Check the guide

From the Project root, run the short checks with Node 26. They exercise
the guide, retention and offline comparisons with synthetic examples.
Set `APP_SOURCE` to an App Git repository to include the actual source
export and browser scripts, and to compare the guide at the pinned
[selection](selection.json). Otherwise those comparisons are skipped.

```sh
node --test tests/edition/*.test.mjs
node --experimental-vm-modules tools/check_edition.mjs edition/*
```

## Build from source

Use Git, tar, Node 26.15.1 with npm, installed Chrome and a writable
`~/.cache`. On Linux x64 the selected oxlint binary uses the CPU’s
BMI2 instructions. Set absolute paths for `APP_SOURCE` (App Git repository),
`T3_SOURCE` (Git repository with tag `v0.1.18`) and `CHROME` (executable).
See App’s
[input instructions](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tools/README.md#source-selection)
for obtaining the pins. With [`CHIRALITY_LIBRARY`](../docs/DEVELOPMENT.md#verify-the-library)
pointing to the verified 5.4.0 export, run one build at a time. With
no arguments, both outputs and the test edit are disposable.

```sh
LIBRARY_SOURCE="$CHIRALITY_LIBRARY" node edition/trial.mjs
```

To retain a candidate use a clean Project Git checkout. Choose two
new absolute directory names under existing folders, outside all inputs
and working builds. Supply a public label for the builder.

```sh
LIBRARY_SOURCE="$CHIRALITY_LIBRARY" node edition/trial.mjs --retain "$OUTPUT" "$EVIDENCE" "$BUILDER"
```

The [retained route](retained.mjs) takes the recipe and selection from
the clean Project commit. Both routes export the selected App commit,
regardless of the App checkout's current branch. The [recipe](trial.mjs)
checks the export against Git's file list, contents and executable bits.
It checks the pins and runs `npm run direct`. The build downloads locked
dependencies without install hooks. The temporary frontend driver uses
App's `--full` with the new destination, or `--check` for the disposable
trial. It changes the engineering hint in the exported web
copy of `discoveryText.ts` and appends the resume and bid paths. The
disposable browser exercise visits all three, checks each hint and
the five visible Skills, and checks that the draft is still empty.

App seals the web folder, `Chirality.html` and notices in one read-only
inventory. Its verifier checks the pair before and after the
[offline exercise](offline.mjs). The supplied HTML must equal the direct
browser input byte for byte. The second offline browser run opens the
inventoried file itself. In a fresh browser context with networking off,
it also inspects **Project setup**, edits a copy, compares the entire saved
Markdown, reopens the edit and checks the supplied original again.

## Inspect a retained build

After success, keep both printed SHA-256 values independently of the
build and evidence folders. Record the Project revision, selected App
commit and builder separately. The evidence folder contains

- `binding.json` with both revisions, T3 and Library selections, builder,
  inventory digest and the exact offline path and digest.
- `inventory.sha256` with the digest of App's unmodified `inventory.json`.
- `edited.md` with the test download. Open it as a local Skill in the
  matching frontend to compare the handover question.

The digest checks cannot authenticate the builder or decide desktop
trust. Keep the logs with any failures or skips. A failed run can leave
an incomplete candidate or evidence folder. Leave it unselected and use
fresh destinations after diagnosing the failure. A disposable trial
cannot establish retained identity.

Inspect the selected revisions, test counts, skips, web guide and notice
checks, HTML digest, second browser result and final inventory check.
Record any missing comparison. App omits three timed scroll tests below
eight available CPUs and its macOS bundle test on other platforms.
Before changing the selection, compare App’s guide, build steps, tests,
pins and locks with the previous revision. Recheck any changed insertion
point and repeat the comparisons and build.

Both routes check the guide text in the compiled Skills page and its
imports, then check for its absence offline. Use the
[independent verification command](../tools/verify/README.md) before
considering selection on the desktop.

## Try an App update

Fetch the proposed App commit into a separate source repository that
also contains the present selection. Point `APP_SOURCE` at that repository.
Use the full commit and a new temporary file outside the Project checkout.

```sh
node edition/update.mjs "$APP_COMMIT" > "$PROPOSAL"
diff -u edition/selection.json "$PROPOSAL"
```

The [proposal command](update.mjs) prints the two upstream selections
and changed paths to the terminal. It derives the new lock, guide digest,
Library and desktop selections from committed files and keeps the Project
addition. A changed digest warrants inspecting the change itself.
Review the patches, licences, assets and actual tests before using the
proposal as the next `edition/selection.json` on a candidate branch.
Keep the working pair intact. Commit the candidate inputs and repeat
the build and preselection checks in new locations. The proposal and a
successful build alone leave [adoption](../docs/FRONTEND_TRIALS.md) open.
