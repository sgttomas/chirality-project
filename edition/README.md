# Try the engineering guide

The [selection](selection.json) pins App, its dependency locks, T3 and
the Library. Its [bid question](../methods/delivery/Start.md) goes at
the start of the web hint under **Start an engineering project**.
The five choices stay in order. The standalone file keeps App’s original
hint. The short test also retains the earlier sample drawing trial.

From the Project root, run the short comparison with Node 26 alone.
It uses a synthetic guide, changes a choice while keeping the heading
and checks that the recipe refuses to write.

```sh
node --test tests/edition/trial.test.mjs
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
`--check --full`. It adds the bid question after App exports the web sources,
uses the archive selection in place of checkout HEAD and inspects the
pair before App’s final verification. It compares the staged HTML with
the direct build byte for byte and points the browser test’s `dist`
directory at the staged pair. Both outputs are disposable. The temporary
inventory identifies the upstream App input. It cannot establish the
Project revision or serve as the binding for a retained build.

Inspect the selected revisions, test counts, skips, web sample and notice
checks, HTML digest, second browser result and final inventory check.
Record any missing comparison. App omits three timed scroll tests below
eight available CPUs and its macOS bundle test on other platforms.
Before changing the selection, compare App’s guide, build steps, tests,
pins and locks with the previous revision. Recheck any changed insertion
point and run both commands again.

The trial checks the bid text in the web build. Trying the exchange
with a practitioner, establishing the identity of a retained build,
independent verification and installed desktop trials remain open.
