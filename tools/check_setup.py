"""Check the development environment and run its fast trials, or query the selected Library."""

import argparse
import ast
import csv
from fnmatch import fnmatchcase
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import time

ROOT = Path(__file__).resolve().parents[1]
EXECUTION = ROOT / "execution"
DESIGN = EXECUTION / "_Decomposition" / "DECOMPOSITION.md"
STRUCTURE = EXECUTION / "PRODUCT_STRUCTURE.md"
ARCHIVE = "chirality-library-5.4.0-source.tar.gz"
DIGEST = "5e194fdf87cebe3a8b6cd4181b1f2d4bc2f03116fe5862b1930c8d0fb421a286"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_library(folder):
    require(folder.is_dir(), "Provide the extracted Library directory")
    archive = folder.parent / ARCHIVE
    require(hashlib.sha256(archive.read_bytes()).hexdigest() == DIGEST,
            "Unexpected Library archive digest")
    expected = set()
    with tarfile.open(archive) as release:
        for member in release:
            if member.isfile():
                path = folder / member.name.split("/", 1)[1]
                require(path.is_file() and not path.is_symlink()
                        and path.read_bytes() == release.extractfile(member).read(),
                        f"Missing or changed Library file: {member.name}")
                expected.add(path)
    found = {p for p in folder.rglob("*") if p.is_file() or p.is_symlink()}
    require(found == expected, "Use a clean extraction of Library 5.4.0")
    print(f"Library 5.4.0 verified ({len(found)} files)", file=sys.stderr)


def run(*args):
    p = subprocess.run(args, cwd=ROOT, capture_output=True, text=True,
                       env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHON": sys.executable})
    if p.returncode:
        raise ValueError(f"{p.stderr.strip()}\n{p.stdout.strip()}")
    return p.stdout


def check_identities(commits):
    for line in commits.splitlines():
        sha, author, email, committer, address = line.split("\t")
        require((author, email) == ("sgttomas", "15331132+sgttomas@users.noreply.github.com")
                and (committer, address) in {(author, email), ("GitHub", "noreply@github.com")},
                f"Review author or committer metadata at {sha} before sharing")


def commit_check(base, library):
    start = run("git", "rev-parse", "--verify", "--end-of-options", base + "^{commit}").strip()
    commits = run("git", "log", "--no-show-signature",
                  "--format=%h%x09%an%x09%ae%x09%cn%x09%ce", start + "..HEAD")
    check_identities(commits)
    common = run("git", "merge-base", start, "HEAD").strip()
    run("git", "diff", "--check", common, "HEAD")
    scan = library / "tools" / "validation" / "validate_run_record_leaks.py"
    report = run(sys.executable, "-B", scan, "--base", common)
    print(report.strip())
    require(not run("git", "status", "--porcelain", "--untracked-files=all"),
            "Use a clean tree with --base. Omit --base to check working files.")
    print(f"Checked {len(commits.splitlines())} incoming commits against {start[:12]}")


def inventory(rows, directory):
    expected = {}
    for row in rows:
        key = row["DeliverableID"]
        package = row["PackageID"]
        require(re.fullmatch(r"DEL-\d\d-\d\d", key) and package == "PKG-" + key[4:6]
                and key not in expected, f"Invalid register identity: {key}")
        expected[key] = directory / package / key
    require(expected, "Empty deliverable register")
    for name in ("ScopeOfWork.md", "deliverable.yaml"):
        wanted = {p / name for p in expected.values()}
        actual = set(directory.rglob(name))
        require(wanted == actual, f"Missing or unexpected {name}: {sorted(wanted ^ actual)}")
    return expected


def check_files(paths, root):
    for path in paths:
        file = root / path
        require(file.is_file() and file.resolve() == file,
                f"Missing file or indirect path: {path}")


def structure_check(design, structure):
    start = "## Product Structure\n"
    end = "## Examination and Integrated Path\n"
    require(start in design and end in design and start in structure,
            "Missing software structure or examination section")
    accepted = design.split(start, 1)[1].split(end, 1)[0].strip()
    require(accepted and structure.split(start, 1)[1].strip() == accepted,
            "Initial product structure differs from the accepted handoff")


def module_layout(document, reader):
    rows, _ = reader.read_blocks(reader.read_section(document, "Product Structure"))
    dependencies, roots = {}, {}
    for entry in rows:
        row = dict(zip(entry["header"], entry["cells"]))
        key = row["ModuleID"]
        deps = set(re.findall(r"MOD-\d+", row["DependsOn"]))
        require(key not in dependencies and deps <= dependencies.keys(), f"Invalid module order at {key}")
        dependencies[key] = deps
        if row["Standing"] == "external":
            continue
        root = Path(row["Locations"])
        require(root.parts and not root.is_absolute() and ".." not in root.parts,
                f"Invalid product root for {key}")
        for previous in roots:
            require(not root.is_relative_to(previous) and not previous.is_relative_to(root),
                    f"Overlapping product roots: {previous} and {root}")
        roots[root] = key
    require(roots, "No product module roots")
    return roots, dependencies


def check_paths(paths, roots):
    outside = {"AGENTS.md", "CLAUDE.md", "README.md", "init-prompt.md",
               "tools/check_setup.py", "tools/test_setup.py", "tools/check_edition.mjs", "tools/pack_project.py",
               ".github/workflows/checks.yml",
               "skills/README.md", "workflows/README.md"}
    product = {}
    for path in paths:
        shared = path.as_posix() in outside or path.parts[0] in {"docs", "execution", "tests"}
        owners = [key for folder, key in roots.items() if path.is_relative_to(folder)]
        require(int(shared) + len(owners) == 1, f"Ambiguous or unallocated path: {path}")
        if owners:
            require(owners[0] in {"MOD-04", "MOD-05", "MOD-06", "MOD-07", "MOD-10", "MOD-11", "MOD-12", "MOD-13"},
                    f"{path} enters {owners[0]}: add native product checks")
            product[path] = owners[0]
    return product


def check_bindings(files, product, docs, allocation):
    sources, tests = set(), set()
    for key, doc in docs.items():
        for field, covered in (("code_paths", sources), ("checks", tests)):
            for reference in doc.get(field, []):
                pattern = reference.split("::")[0].split("#")[0]
                matches = {p for p in files if fnmatchcase(p.as_posix(), pattern)}
                require(matches, f"{key} has a missing {field} reference: {reference}")
                if field == "code_paths":
                    for path in matches:
                        require(product.get(path) in allocation[key],
                                f"{key} is not allocated {path}")
                covered.update(matches)
        require(not doc.get("code_paths") or doc.get("checks"), f"No checks declared at {key}")
    missing = (product.keys() - sources) | {p for p in files if p.parts[0] == "tests" and p not in tests}
    require(not missing, f"Source or test missing from a declaration: {sorted(missing)}")


def check_instrument_imports(product, dependencies):
    for path, owner in product.items():
        if owner == "MOD-11":
            require(path.suffix in {".md", ".csv"} or path.name in
                    {"ScopeOfWork.md.example", "deliverable.yaml.example"},
                    f"Expected a delivery guide or example: {path}")
            continue
        if owner in {"MOD-12", "MOD-13"} or path.suffix == ".md":
            continue
        require(path.suffix == ".py", f"No source check for instrument input {path}")
        tree = ast.parse((ROOT / path).read_text(encoding="utf8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                require(not node.level, f"Use absolute instrument imports at {path}:{node.lineno}")
                names = [node.module]
            else:
                continue
            for name in names:
                if name.split(".")[0] in sys.stdlib_module_names:
                    continue
                if owner == "MOD-10" and name in {"yaml", "tools.deliverables.cli", "tools.scope_of_work.common"}:
                    continue
                if path.parts[0] == "instruments" and name.split(".")[0] == "openpyxl":
                    continue
                provider = product.get(Path(*name.split(".")).with_suffix(".py"))
                require(provider == owner or provider in dependencies[owner],
                        f"Unallocated import of {name} at {path}:{node.lineno}")


def check_trials(product, files):
    inputs = sorted(path for path, owner in product.items() if owner in {"MOD-12", "MOD-13"})
    print(run("node", "--experimental-vm-modules", "tools/check_edition.mjs", *inputs).strip())
    tests = {p for p in files if p.parts[0] == "tests"}
    python = sorted(p for p in tests if p.match("test_*.py"))
    node = sorted(p for p in tests if p.match("*.test.mjs"))
    require(Path("tests/assignments/test_two_sites.py") in python, "Missing assignment check")
    require(Path("tests/assignments/test_recalculate.py") in python, "Missing workbook recalculation")
    require(Path("tests/assignments/test_scope.py") in python, "Missing scope and release check")
    require(Path("tests/job/test_files.py") in python, "Missing local file checks")
    require(Path("tests/job/test_project.py") in python, "Missing packaged project check")
    require(Path("tests/cost/test_labour.py") in python, "Missing labour estimate check")
    require(Path("tests/cost/test_estimate.py") in python, "Missing order and hire check")
    require(Path("tests/plan/test_schedule.py") in python, "Missing scheduling check")
    require(Path("tests/plan/test_bid.py") in python, "Missing combined workbook check")
    require(Path("tests/edition/trial.test.mjs") in node, "Missing composition check")
    require(Path("tests/edition/verify.test.mjs") in node, "Missing preselection check")
    print("Fast checks on every change:", *python, *node, flush=True)
    for test in python:
        subprocess.run([sys.executable, "-B", test, "-v"], cwd=ROOT, check=True)
    subprocess.run(["node", "--test", *node], cwd=ROOT, check=True)


def examination_plan(design, reader, phases):
    def section(title):
        lines = reader.read_section(design, title)
        require(lines, f"Missing examination basis: {title}")
        return lines

    local = set()
    inputs, _ = reader.read_blocks(section("Inputs and checks"))
    require({row["cells"][0] for row in inputs} == phases.keys() and len(inputs) == len(phases),
            "Examination list differs from the register")
    for row in inputs:
        consumer, phase, sources = row["cells"][:3]
        require(int(phase) == phases[consumer], f"Examination phase mismatch at {consumer}")
        for supplier in re.findall(r"\bDEL-\d\d-\d\d\b", sources):
            require(phases[supplier] <= int(phase), f"Late local input at {consumer}: {supplier}")
            local.add((consumer, supplier))

    handoff = "\n".join(line for _, line in section("Handoff for future software setup"))
    roles = re.findall(r"(DEL-\d\d-\d\d)\s+for\s+(OBJ-\d{3})", handoff)
    homes = {objective: key for key, objective in roles}
    combined, _ = reader.read_blocks(section("Who checks the combined result?"))
    require(homes.keys() == {row["cells"][0] for row in combined if not row["cells"][1].startswith("DEL-")},
            "Objective roles differ from the setup handoff")
    later = {}
    for row in combined:
        objective, carrier, comparison = row["cells"]
        consumer = homes.get(objective, carrier)
        require(consumer in phases, f"Missing carrier for {objective}")
        for supplier in re.findall(r"\bDEL-\d\d-\d\d\b", comparison):
            if phases[supplier] > phases[consumer]:
                later[consumer, supplier] = objective
    require(local and later, "Incomplete local or combined examination plan")
    return local, later


def check_examinations(needs, phases, local, later, scopes):
    direct = set()
    staged = {}
    for need in needs:
        consumer, supplier = need["consumer"], need["from"]
        if not supplier.startswith("DEL-"):
            continue
        pair = consumer, supplier
        if phases[supplier] <= phases[consumer]:
            direct.add(pair)
            continue
        objective = later.get(pair)
        require(objective and pair not in staged and need.get("gating") is False
                and need.get("when", "").startswith(f"Combined {objective} "),
                f"Unexplained or gating later input: {need['source']}")
        require(any(line.startswith("- **VER-") and objective in line and supplier in line
                    for line in scopes[consumer].splitlines()),
                f"Missing {objective} verification with {supplier} at {consumer}")
        staged[pair] = need["source"].removeprefix("execution/")
    require(local <= direct, f"Missing direct local inputs: {sorted(local - direct)}")
    require(later.keys() == staged.keys(), f"Missing combined inputs: {sorted(later.keys() - staged.keys())}")
    return {path: later[pair] for pair, path in staged.items()}


def check_findings(report, staged):
    require(not report["skipped"], f"Skipped Library checks: {report['skipped']}")
    for finding in report["findings"]:
        objective = staged.get(finding["path"])
        require(finding["code"] == "XSU-004" and objective, str(finding))
        print(f"Library XSU-004 ERROR: {finding['detail']}. Combined trial: {objective}.",
              file=sys.stderr)


def check_setup(library):
    for tool, label in (("node", "Node 26.15.1"), ("libreoffice", "LibreOffice Calc"), ("zsh", "zsh")):
        require(shutil.which(tool), f"Install {label} for the development checks ({tool} missing from PATH)")
    from tools.validation import validate_decomposition_registers as registers
    from tools.validation import validate_setup_crosschecks as setup
    from tools.deliverables import cli

    with DESIGN.with_name("Deliverables.csv").open(encoding="utf8", newline="") as src:
        rows = list(csv.DictReader(src))
    paths = inventory(rows, EXECUTION)
    tracked = run("git", "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    files = [Path(name) for name in tracked.split("\0") if name]
    check_files(files, ROOT)
    structure = STRUCTURE.read_text(encoding="utf8")
    design = DESIGN.read_text(encoding="utf8")
    structure_check(design, structure)
    roots, dependencies = module_layout(structure, registers)
    product = check_paths(files, roots)
    check_instrument_imports(product, dependencies)
    validation = library / "tools" / "validation"
    run(sys.executable, "-B", validation / "validate_ci_warrants.py", "--repo", ROOT,
        ".github/workflows/checks.yml")
    run(sys.executable, "-B", validation / "check_execution_boundary.py", "--root", ROOT)
    run(sys.executable, "-B", validation / "validate_python_comments.py", "--paths",
        *(p for p in files if p.suffix == ".py"))
    check_findings(registers.run(EXECUTION, ("XRG", "STR"), main_document=DESIGN), {})
    crosscheck = setup.run(EXECUTION, main_document=DESIGN)
    summary = crosscheck["summary"]
    require(summary["scopes_read"] == summary["deliverable_yaml_read"] == len(paths)
            and not summary["order_pairs_without_deliverable_yaml"]
            and not summary["deliverable_needs_not_compared"], f"Incomplete comparisons: {summary}")
    scope_tools = library / "tools" / "scope_of_work"
    for row in rows:
        key = row["DeliverableID"]
        folder = paths[key]
        run("zsh", validation / "check_min_viable_fileset.sh", "--current", folder, key)
        run(sys.executable, "-B", scope_tools / "validate_scope_of_work.py",
            folder, "--require-verification-kind")
        raw = (folder / "deliverable.yaml").read_text(encoding="utf8")
        declaration = cli.parse(raw, str(folder), expected_id=key)
        require(declaration["name"] == row["Name"], f"Unrecognised name at {key}")
        require(declaration["needs"], f"No inputs declared for {key} in the initial setup")
    run(sys.executable, "-B", scope_tools / "check_boundary_owner_resolution.py", EXECUTION)
    docs, errors = cli.load(ROOT, ROOT)
    require(not errors and docs.keys() == paths.keys(), f"Incomplete query: {errors}")
    allocations, _ = registers.read_blocks(registers.read_section(structure, "Allocation"))
    modules = {row["cells"][0]: set(re.findall(r"MOD-\d+", row["cells"][2]))
               for row in allocations if row["cells"][0] in docs}
    check_bindings(files, product, docs, modules)
    needs = cli.needs(docs, ROOT)
    for need in needs:
        if need["from"].startswith(("DEL-", "doc:")):
            require(need["supplier"]["state"] == "observed", f"Unresolved input at {need['source']}")
    phases = {row["DeliverableID"]: int(row["PhaseHint"].split()[0]) for row in rows}
    local, later = examination_plan(design, registers, phases)
    scopes = {key: (folder / "ScopeOfWork.md").read_text(encoding="utf8") for key, folder in paths.items()}
    staged = check_examinations(needs, phases, local, later, scopes)
    check_findings(crosscheck, staged)
    check_trials(product, files)
    print(f"{len(local)} local and {len(staged)} later examination pairs checked. "
          f"Library phase findings: {crosscheck['error_count']}.")
    print(f"{len(paths)} scopes and declarations, {len(needs)} inputs, "
          f"{summary['order_pairs_checked']} order pairs. Inspect conditional writes separately.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--library", type=Path, default=os.environ.get("CHIRALITY_LIBRARY"))
    parser.add_argument("--base", help="Check a clean revision and scan its changes from this base")
    parser.add_argument("--verify-library", action="store_true")
    parser.add_argument("query", nargs=argparse.REMAINDER, help="Library query and arguments")
    args = parser.parse_args()
    if not args.library:
        parser.error("Set CHIRALITY_LIBRARY to the extracted release directory")
    if sum((args.verify_library, args.base is not None, bool(args.query))) > 1:
        parser.error("Use --verify-library, --base or a query separately")
    library = args.library.resolve()
    start = time.monotonic()
    verify_library(library)
    if args.verify_library:
        return
    sys.path.insert(0, str(library))
    if args.query:
        from tools.deliverables import cli
        os.chdir(ROOT)
        sys.exit(cli.main(["--project", ".", *args.query]))
    if args.base is not None:
        commit_check(args.base, library)
    check_setup(library)
    limit = "" if os.environ.get("APP_SOURCE") else " (App source comparison skipped)"
    print(f"Project setup checks passed in {time.monotonic() - start:.1f}s{limit}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, ImportError, tarfile.TarError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Setup check failed: {exc}")
