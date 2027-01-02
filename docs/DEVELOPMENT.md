# Developing Chirality Project

This checkout builds the application. Keep delivery jobs outside it.
[Start an agent](../init-prompt.md) or go directly to the
[accepted division of work](../execution/_Decomposition/DECOMPOSITION.md#packages).
[PR #11](https://github.com/sgttomas/chirality-project/pull/11) records the
independent audit and the owner's decision to use that division for setup.

## Verify the Library

Use Git, Python 3.10 or later with PyYAML and openpyxl 3.1, zsh, Node
26.15.1 and LibreOffice Calc with `libreoffice` on the command path. The
[Library edition selected by the project](../AGENTS.md) is available
from [the 5.4.0 release](https://github.com/sgttomas/chirality-library/releases/tag/library-v5.4.0).
Keep its original
`chirality-library-5.4.0-source.tar.gz` beside a clean extracted directory
outside this checkout. Set `CHIRALITY_LIBRARY` to the directory containing
`agents/`, `skills/` and `tools/`. Use the same interpreter for the checks.
Run the following commands from the repository root.

```sh
python3 -B tools/check_setup.py --verify-library
```

The helper compares the archive's SHA-256 with the pin and the extracted
files with the archive before loading Library code. It makes no downloads.
If the edition is missing or has changed, report the limitation and use
the project source documents for the remaining investigation. Avoid
substituting a similarly named installed method.

## Find the work

Suppose a quoted order covers two sites. Can it support the job total
before anyone knows the site split? Find **Count a purchase once** in the
[register](../execution/_Decomposition/Deliverables.csv). Read its
[scope](../execution/PKG-03/DEL-03-02/ScopeOfWork.md) and
[conditions of use](../execution/PKG-03/DEL-03-02/deliverable.yaml).
Follow the assignment evidence into the estimate. Check what the next
person can rely on if the split is withdrawn.

```sh
python3 -B tools/check_setup.py neighborhood DEL-03-02
python3 -B tools/check_setup.py impact DEL-03-02
python3 -B tools/check_setup.py touches main...HEAD
```

These commands run the selected Library's deliverable query with
`--project .`. They read declarations across this checkout. Use a clean
tree with a resolvable Git HEAD and both revisions for a diff. Keep
archived declarations and test copies outside the tree. The query can
return partial results on error. Discard those results and inspect the
scopes, declarations and actual callers. An unmapped change can still
affect another contributor.

A need describes what that recipient will use, on which grounds and when.
A later combined trial can need a result that the first local check
does not. Read the conditions in each direction before ordering the work.
A reference, a cycle or a successful query settles neither availability
nor suitability. Use the [shared edit rules](../execution/PRODUCT_STRUCTURE.md#shared-edits)
for contributors working on the same source. For a handwritten manifest,
compare only the actual writers of that file, in the stated order.

For example, the [offer comparison](../execution/PKG-05/DEL-05-01/ScopeOfWork.md)
starts with supplied records. The commercial lead later checks actual
bookings and costs in that same sheet. Follow the [commercial lead's
inputs](../execution/PKG-05/DEL-05-01/deliverable.yaml) for the check and
the [integration lead's inputs](../execution/PKG-06/DEL-06-06/deliverable.yaml)
for assembling the workbook.

## Build the local job kit

After verifying the Library, use a new path outside this checkout.

```sh
python3 -B tools/pack_project.py "$HOME/Downloads/Chirality Project.zip"
```

Extract into a new folder and follow its [README](../methods/delivery/README.md).
Use **New project** for your own brief and **Two gauges** for the
worked example. Both work with the existing desktop. The separate
edition build adds start, resume and sample guidance to App's web client.

The packer selects job instructions, onboarding and initiation guides,
the two-contribution extract, and four editable XLSX files recalculated
with a disposable LibreOffice profile. The job helper uses the verified
Library's declaration parser and scope document validator on selected
bytes only. It bundles both with the ID catalogue and licence, and
supplies the Library's methods, roles, tools and documentation alongside
the jobs. It never installs a Skill or enables a Workflow.
The [inbox guides](../methods/delivery/Workflows.md) are manual T3
0.1.18 question sequences delivered as Markdown. Run
`node --test tests/job/guides.test.mjs` for an isolated trace with
stand-ins. A real host trial requires separate operator permission.

In the workbooks a required label, key or unit needs some text beyond
whitespace and formatting controls. The generator uses Python's Unicode
data for separators, controls and format characters. The workbook keeps
the resulting list in the `BlankCharacters` name and recalculates the
presence check after edits. Literal comparisons use the original cells.
For example, a space alone cannot identify an order, and an extra space
inside an order number still matters.

Run `python3 -B tests/job/test_project.py -v` to build and exercise a
fresh copy outside the repository. Use Python 3.10+ with PyYAML on
a POSIX system for the helper. It assumes a trusted local tool, an
existing physical job directory, a single writer and a caller able to
verify authority and an unwatched destination. It can create new
documents, their named parents and missing work areas. It can also
fill the first needs of an unchanged Library scaffold with a verified
recovery copy. Publishing a new scope or declaration requires same-folder
hard link support. A surviving staging name stops the selected operation
for inspection. The trial compares that scaffold to the Library helpers,
checks the saved scope and reopens the job in a fresh process. General
editing, issue, transfer, control of other host writes and multi-folder
rollback remain outside the helper. Job permissions, profile
sharing, provision of setup, desktop qualification and professional
reliance remain [open](../execution/_Decomposition/DECOMPOSITION.md#open-issues).

## Recalculate the estimate and schedule

The [worksheet guide](../methods/delivery/Estimate.md) describes the
editable inputs, working calendar, equipment and staffing choices. In the
kit, the worked P1 case lives separately from the early design-only bid.
To generate the two files directly in a new location, run

```sh
python3 -B -m instruments.cost.bid "$HOME/Downloads/Estimate and schedule.xlsx"
python3 -B -m instruments.cost.bid "$HOME/Downloads/Two gauges P1.xlsx" --example
```

Recalculate after opening. The direct generator writes formulas. The
kit packer also calculates and saves the results in a disposable Calc
profile. A preview can still show an earlier saved value.

The [case](../instruments/basis/case.py) supplies labelled evidence and
an editable source comparison. The [scope](../instruments/work/scope.py)
and [release](../instruments/work/release.py) sheets check selected work,
assignments and expected or required releases. The [network](../instruments/plan/network.py)
uses successive passes over explicit finish predecessors. [Dispatch](../instruments/plan/dispatch.py)
consumes each working day's finite units in priority order. The
[estimate](../instruments/cost/estimate.py) uses those bookings, the
existing labour lines and one independent order. A rate change cannot
move a booking. Site shares cannot increase the order price.

Repeat the comparisons on disposable copies.

```sh
python3 -B tests/assignments/test_scope.py -v
python3 -B tests/cost/test_estimate.py -v
python3 -B tests/plan/test_schedule.py -v
python3 -B tests/plan/test_bid.py -v
```

The last check starts from recalculated, saved files. It exercises
[the hand calculations](TWO_GAUGES.md), then enters an unrelated
five-activity depot job in the blank copy. Two parallel panel jobs
can share a day with two crews. An inspection must still wait for the
shared lift. The expected costs use 24 paid hours at USD 50, eight
hours at zero, a USD 625 order and four or three days at USD 80.
The serial case costs USD 2,145 and the parallel case USD 2,065.

Treat these as bounded trials under [Q-01 and Q-04](../execution/_Decomposition/DECOMPOSITION.md#open-issues).
They use one literal key per activity and one purchased order.
Rounding, defaults for missing rates, capacity policies and treatment
of incomplete scope can differ between tools. Compare identical inputs,
policies, contributions, dates and refusals before claiming equivalence.
Native Excel, practitioner handover, more general networks, professional
reliance and distribution require separate evidence or decisions.

## Try the two-site workbook

From the repository root, supply a new file path in an existing folder
outside the application. For example, on a machine with a Downloads folder
run

```sh
python3 -B -m instruments.work.orders "$HOME/Downloads/Two gauges.xlsx"
```

The generator creates an editable Excel workbook with synthetic inputs.
It refuses to replace a file. Open the workbook and recalculate. The
formulas live in the workbook, so a colleague can try the following
changes without Python or a running Project instance.

1. On **Check**, compare the estimate with the two independent orders.
   Inlet needs W1 and Outlet needs W2. Both totals are 1,200 USD.
   The swapped orders give zero matches for each row.
2. Set C10 to `W1` and C11 to `W2`. Expect four counts of one.
   Change W1 to `w1` or `W*` to check that order keys are literal.
   Restore W1.
3. Copy B10:F10 into B11:F11. Each estimate row still finds an order.
   The reverse check finds two Inlet assignments and no Outlet assignment.
   Undo the copy.
4. On **Basis**, change order support in C9 to `stale`. Both lists
   lose their match counts. The estimate still totals 1,200 USD. Restore
   `current`, then try clearing F10 on Check. The estimate total stays
   open until you supply an amount. Enter `0` and the total becomes
   600 USD. Enter `=300*2` and it returns to 1,200 USD.
5. Keep the blue quantity and amount cells in General format. Paste
   values only. Logical values such as `TRUE` or `FALSE` can otherwise
   look like one or zero in Calc. The sheet checks the result even if
   a paste bypasses input validation.

This [first-use trial](../execution/_Decomposition/DECOMPOSITION.md#first-use)
covers two complete installation rows per list. Keep edits within the
blue cells. P1 identifies the plan and O2 is the synthetic order revision.
The visible source descriptions and support choices qualify the example.
They cannot refresh outside records or prove that an external source is
current. A different job, a split order or a new row needs its own check.

Both lists need complete keys and the independent orders must be
distinct before the sheet can count matches in both directions.
A missing key leaves those counts open. Each supported list can still
show its own total. Once the keys are ready, a missing amount leaves
only that total and the affected pair open. Each row shows the first
discrepancy it finds. Correct it and recalculate to see any others.

To repeat the comparison on disposable copies, run

```sh
python3 -B tests/assignments/test_recalculate.py -v
```

The check creates fresh workbooks, recalculates them with a separate
LibreOffice profile and reads the saved values and formulas. This tests
Excel file compatibility in LibreOffice. Native Excel and transfer to a
second machine remain separate trials.

## Verify a change

Run the fast checks together. A revision to a shared source can affect
more than one package. Set `APP_SOURCE` to an absolute path to a Git
repository containing the [selected App revision](../edition/selection.json).
The check reads the Git objects directly, so the working branch in
that repository need not change.

```sh
python3 -B tools/test_setup.py
python3 -B tools/check_setup.py --base main
python3 -B tools/check_setup.py check
```

Use a clean checkout and a current base. On a branch, `main` is the usual
base. To check a merge on main, supply the previous main commit. Omit
`--base` to exercise the working files while editing.

- `test_setup.py` challenges the checks with disposable examples, including
  a missing deliverable, an undeclared source and a forbidden import.
- `check_setup.py` compares all 27 contracts with the register, the
  structure and the planned examinations. It checks file ownership,
  source and test declarations, Python syntax and comments, the boundary
  around execution documents and the stated purpose of each CI command.
  With `--base` it also checks incoming commit identities and scans the
  committed diff for whitespace errors, conflict markers, known credential
  patterns and escaping links. Inspect content and provenance separately.
- The same command runs both fast trials below. Without `APP_SOURCE`
  it reports the missing App comparison and runs the synthetic cases.
- `check_setup.py check` queries the inputs, cycles and unresolved sources.
  Inspect document anchors, external evidence and reciprocal uses directly.

### What the trials exercise

**Allocation.** The [two-site examples](../tests/assignments/two_sites.json)
keep the same total even when a site is counted twice. Two Inlet rows
each match one order. Looking back from the orders gives two rows for
Inlet and none for Outlet. Check the [expected observations](../tests/assignments/test_two_sites.py)
independently of the worksheet. The [workbook test](../tests/assignments/test_recalculate.py)
uses the same 11 cases and varies the support, context and amounts
separately. It requires saved formula results even for the open cases.
The generator does not read the expected answers.

**App composition.** The [edition check](../tools/check_edition.mjs)
uses Node's module parser to examine static imports. The trial uses
Node built-ins and its own inputs. A new dependency outside that boundary
needs its own review and check. With the selected App source available,
the check compares the npm lock and T3 and Library selections against
that revision. It runs the recipe on a copy of the real guide and
checks the engineering hint and two additional paths against the
original Skill choices. The [composition tests](../tests/edition/trial.test.mjs)
also try changed and ambiguous sources, duplicate headings and a guide
that appears only in an unrelated chunk.

Run the [isolated build](../edition/README.md) to test a change to the
recipe or an upstream selection through the actual frontend and offline
application. Inspect skips and check the resulting behaviour before
relying on a build. A static import check cannot establish what a
subprocess or dynamically loaded program will do.

### Reading the phase findings

The [examination plan](../execution/_Decomposition/DECOMPOSITION.md#inputs-and-checks)
defines the phase as “the earliest planned point for the full examination”.
Run each stage when its inputs are ready. A lead may need later results
for a [combined trial](../execution/_Decomposition/DECOMPOSITION.md#who-checks-the-combined-result).
Declare each use at its consumer, even if another person assembles the
example. A later input has `gating: false` and a `when` starting with
`Combined OBJ-nnn` followed by its trigger. It remains necessary for
that trial.

Library 5.4.0 compares phase numbers alone outside cycles. Its strict
check reports three XSU-004 errors for the commercial lead's bookings
and costs and the evidence lead's method selection. To see the full
Library result, run

```sh
python3 -B "$CHIRALITY_LIBRARY/tools/validation/validate_setup_crosschecks.py" \
  execution --main-document execution/_Decomposition/DECOMPOSITION.md --strict
```

The Project check prints those findings. It checks that all 52 local
input pairs named in the examination plan have direct declarations.
It also derives six later pairs from the combined trials and the setup
handoff, including pairs in cycles. For each later pair it checks the
direct declaration, `gating: false`, the objective prefix in `when` and
a verification entry citing the objective and supplier. Only an XSU-004
at that exact input can be explained this way. Missing required pairs,
unexpected later inputs, other findings and skipped checks fail the
comparison.

Read the conditions and triggers yourself. A correct prefix can still
introduce a wrong trigger. For example, the evidence lead needs both
forecast cases before testing the handover on a second machine. Inspect
combined uses of same-phase or earlier work separately. The check does
not establish their coverage or decide when an input is fit for use.

### Limits and review

The [GitHub workflow](../.github/workflows/checks.yml) runs the fast
checks on the submitted revision of each pull request, on pushes to main
and on manual dispatch. The fast comparison has a ten-minute timeout
and no path exclusions. It obtains the public Library archive and App
revision on a fresh runner with read-only repository access.

Changes to `edition/`, its tests, `tools/verify/`, the import check or
the workflow also run the retained build in temporary storage. The
runner uses the printed digests to check the sealed pair and its binding
before discarding the build. This exercises the handoff only. The operator
needs independent evidence. Manual dispatch always includes it. The job's
45-minute limit includes setup and both comparisons. The build step can
use up to 35 minutes of the remaining time. A push without a usable base
requires a separate comparison against a known revision. A failed fetch
or skipped test leaves the affected comparison open. The workflow makes
no branch protection changes.

Entry files, guides, tests, development checks and the execution documents
sit outside the application. The [evidence sheet](../instruments/basis/labels.py)
provides named cells for the [order comparison](../instruments/work/orders.py).
The check examines their static Python imports against the module order.
The [App build](../edition/README.md) uses a separate source tree.
The [preselection check](../tools/verify/README.md) reads a separately
prepared export of the selected App and checks Project's binding. Set
`APP_VERIFIER` as described there to include the real App verifier in
local tests. With no prepared export that integration reports a skip.
The full build job prepares the export and runs the comparison explicitly.
The command checks installed bundles only on macOS. Software checks
cannot decide desktop trust.
When another module gains product files, extend the coverage with its
actual instrument or build system. Preserve the
[interface conditions](../execution/PRODUCT_STRUCTURE.md#interface-register).
The setup comparison cannot establish workbook behaviour, desktop trust,
the adequacy of an engineering method or the result of a practitioner trial.

Desktop recovery and practitioner comparisons remain separate work
under the [examination plan](../execution/_Decomposition/DECOMPOSITION.md#examination-and-integrated-path).

Branch from `main`. Use public commit aliases and GitHub no-reply email
addresses for both authors and committers. Verify the identity that the
merge method will record separately. A clean branch check cannot establish
the identity a hosting service will add. Withhold a merge if that identity
cannot be established. Review history separately before any publication.

Record the head, reasons, scope reconciliation, comparisons performed,
counterexamples, missing evidence and limits on the pull request. Have a
fresh non-author apply `conduct-independent-review` against the actual
sources. For changes to calculations, file effects, preservation or
authority, have the reviewer exercise the decisive comparison, including
how a plausible wrong answer could pass. If a change affects an interface,
check its consumers and repeat the affected objective through the actual
caller. See the [planned examinations](../execution/_Decomposition/DECOMPOSITION.md#inputs-and-checks).
A passing local check cannot close a later trial or resolve an
[open choice](../execution/_Decomposition/DECOMPOSITION.md#open-issues).
