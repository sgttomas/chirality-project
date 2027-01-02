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

From the Project root, run the short comparison with Node 26 alone.
It exercises a synthetic guide and the earlier drawing sample. With
`APP_SOURCE` set to an App Git repository, the second command checks
the [selection](selection.json) and compares the actual guide data
before and after composition at the pinned revision.

```sh
node --test tests/edition/trial.test.mjs
node --experimental-vm-modules tools/check_edition.mjs edition/*
```

## Disposable build

Use Git, tar, Node 26.15.1 with npm, installed Chrome and a writable
`~/.cache`. On Linux x64 the selected oxlint binary uses the CPU’s
BMI2 instructions. Set absolute paths for `APP_SOURCE` (App Git repository),
`T3_SOURCE` (Git repository with tag `v0.1.18`) and `CHROME` (executable).
See App’s
[input instructions](https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tools/README.md#source-selection)
for obtaining the pins. With [`CHIRALITY_LIBRARY`](../docs/DEVELOPMENT.md#verify-the-library)
pointing to the verified 5.4.0 export, run one build at a time.

```sh
LIBRARY_SOURCE="$CHIRALITY_LIBRARY" node edition/trial.mjs
```

The [recipe](trial.mjs) exports the selected App commit, checks its
pins and runs `npm run direct`. The build downloads locked dependencies
without install hooks. A temporary copy of App’s frontend driver runs
`--check --full`. It changes the engineering hint in the exported web
copy of `discoveryText.ts` and appends the resume and bid paths. The
disposable browser exercise visits all three, checks each hint and
the five visible Skills, and checks that the draft is still empty. It uses
the archived App revision and inspects the pair before App’s final
verification. It compares the staged HTML with
the direct build byte for byte and points the browser test’s `dist`
directory at the staged pair. Both outputs are disposable. The temporary
inventory identifies the upstream App input. It cannot establish the
Project revision or serve as the binding for a retained build.

Inspect the selected revisions, test counts, skips, web guide and notice
checks, HTML digest, second browser result and final inventory check.
Record any missing comparison. App omits three timed scroll tests below
eight available CPUs and its macOS bundle test on other platforms.
Before changing the selection, compare App’s guide, build steps, tests,
pins and locks with the previous revision. Recheck any changed insertion
point and repeat the comparisons and build.

The trial checks the guide text in the compiled Skills page and its
imports, then checks for its absence offline. Trying the exchange
with a practitioner, establishing the identity of a retained build,
independent verification and installed desktop trials remain open.
