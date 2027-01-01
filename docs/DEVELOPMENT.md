# Developing Chirality Project

This checkout builds the application. Keep delivery jobs outside it.
[Start an agent](../init-prompt.md) or go directly to the
[accepted division of work](../execution/_Decomposition/DECOMPOSITION.md#packages).
[PR #11](https://github.com/sgttomas/chirality-project/pull/11) records the
independent audit and the owner's decision to use that division for setup.

## Verify the Library

Use Git, Python 3.10 or later with PyYAML, and zsh. The current setup uses the
[Library edition selected by the project](../AGENTS.md). Keep its original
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

## Verify a change

For the initial software setup, use the complete local comparison on
each candidate. It costs little to check every scope together and an edit
to a shared rule can affect more than one package.

```sh
python3 -B tools/test_setup.py
python3 -B tools/check_setup.py --base main
python3 -B tools/check_setup.py check
```

Use a clean checkout and a known current base. The first command
challenges the checks with disposable examples. The second compares the working files with the
register, the initial software structure with the accepted handoff and
each contract with the Library's format, verification, scope and order
checks. It flags unallocated paths, checks tracked execution files for
runnable sources and checks Python comment hygiene. With `--base` it
checks incoming author and committer metadata against this project's
public alias and GitHub service identity. It also checks the committed
diff for whitespace errors, conflict markers, known credential patterns
and escaping links. Review content and provenance separately. Omit
`--base` while editing to check just the working files.
The third command shows the inputs, references, cycles
and unresolved sources for judgment. Inspect document anchors, external
evidence, and the meaning of reciprocal needs directly.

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

The setup comparison covers the initial source layout. Entry files,
guides, development checks and the execution documents sit outside the
application. When product files first enter a module, extend verification
using the actual instrument or build system. A directory assignment alone
cannot check runtime dependencies. Preserve the
[interface conditions](../execution/PRODUCT_STRUCTURE.md#interface-register).
The setup comparison cannot establish workbook behaviour, desktop trust,
the adequacy of an engineering method or the result of a practitioner trial.

These local commands cover the current setup. No hosted or nightly
suite is configured. Build, desktop recovery and practitioner comparisons
remain separate work under the [examination plan](../execution/_Decomposition/DECOMPOSITION.md#examination-and-integrated-path).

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
