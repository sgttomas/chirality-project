"""Build a local trial of the job tools, selected Library and editable examples."""

import argparse
import hashlib
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

from check_setup import ROOT, verify_library


GUIDES = ROOT / "methods/delivery"
EXAMPLE = GUIDES / "example"
METHODS = ("prepare-sources-and-dbm", "project-decomp", "project-setup",
           "scope-of-work", "dependency-extract")
EXAMPLE_RECORDS = (
    "Brief.md", "DBM.md", "execution/_Decomposition/DECOMPOSITION.md",
    "execution/_Decomposition/Deliverables.csv", "execution/PKG-02/DEL-02-01/Work/Design-plan.md",
    *(f"execution/PKG-{n}/DEL-{n}-01/{file}.example"
      for n in ("01", "02") for file in ("ScopeOfWork.md", "deliverable.yaml")),
)


def launcher(library):
    selection = json.loads((ROOT / "edition/selection.json").read_text(encoding="utf8"))
    index = json.loads((library / "skills/index.json").read_text(encoding="utf8"))
    entries = {row["name"]: row for row in index["methods"]}
    files = ["skills/index.json", "LICENSE.md", "agents/registry.json",
             "tools/scaffolding/current_locality.py", "tools/deliverables/cli.py",
             "tools/deliverables/graph.py", "tools/scope_of_work/common.py",
             "tools/scope_of_work/id_catalog.json", "tools/scope_of_work/derive_review_checklist.py",
             "tools/scope_of_work/validate_scope_of_work.py",
             "tools/validation/check_min_viable_fileset.sh"]
    methods = []
    for name in METHODS:
        method = entries[name]
        files.extend(f"skills/{name}/{item}" for item in method["resources"])
        methods.append({"method": method["path"], "roles": method["executionRoleIds"],
                        "companions": method["resources"]})
    sources = {"edition": selection["library"], "methods": methods,
               "files": {n: hashlib.sha256((library / n).read_bytes()).hexdigest() for n in files}}
    buffer = BytesIO()
    with ZipFile(buffer, "w", compression=ZIP_DEFLATED) as package:
        package.writestr("__main__.py", "from tools.job.project import main\nraise SystemExit(main())\n")
        for folder in ("tools", "tools/job", "tools/deliverables", "tools/scope_of_work"):
            package.writestr(f"{folder}/__init__.py", "")
        for file in ("current.py", "request.py", "files.py", "initiation.py", "project.py"):
            package.write(ROOT / "tools/job" / file, f"tools/job/{file}")
        for file in ("tools/deliverables/cli.py", "tools/deliverables/graph.py",
                     "tools/scope_of_work/common.py", "tools/scope_of_work/id_catalog.json", "LICENSE.md"):
            package.write(library / file, file)
        package.writestr("sources.json", json.dumps(sources))
    return buffer.getvalue()


def estimates(folder):
    workbooks = [
        ("labour", "Labour.xlsx", False), ("labour", "Inlet.xlsx", True),
        ("bid", "Estimate and schedule.xlsx", False), ("bid", "Two gauges P1.xlsx", True),
    ]
    sources = []
    for module, name, example in workbooks:
        target = folder / name
        subprocess.run([sys.executable, "-B", "-m", f"instruments.cost.{module}", target,
                        *(["--example"] if example else [])], cwd=ROOT, check=True)
        sources.append(target)
    output = folder / "calculated"
    output.mkdir()
    subprocess.run(["libreoffice", f"-env:UserInstallation={(folder / 'profile').as_uri()}",
                    "--headless", "--convert-to", "xlsx", "--outdir", output,
                    *sources], check=True, timeout=90)
    if {p.name for p in output.iterdir()} != {p.name for p in sources}:
        raise ValueError("Check the recalculation output before packaging the workbooks")
    return output


def pack(library, destination):
    verify_library(library)
    if destination.suffix.lower() != ".zip" or destination.resolve().is_relative_to(ROOT):
        raise ValueError("Use a new .zip path outside the Project source tree")
    if os.path.lexists(destination):
        raise FileExistsError(f"Destination already exists: {destination}")
    if not destination.parent.is_dir():
        raise NotADirectoryError(f"Choose an existing folder: {destination.parent}")
    with TemporaryDirectory() as scratch:
        work = Path(scratch).resolve()
        output = estimates(work)
        with ZipFile(work / "trial.zip", "w", compression=ZIP_DEFLATED) as bundle:
            bundle.writestr("Project.pyz", launcher(library))
            for name in ("README.md", "Start.md", "Organisation.md", "Initiation.md", "Workflows.md", "Estimate.md"):
                bundle.write(GUIDES / name, name)
            for job in ("New project", "Two gauges"):
                bundle.write(GUIDES / "Job.md", f"{job}/AGENTS.md")
            for name in EXAMPLE_RECORDS:
                bundle.write(EXAMPLE / name, "Two gauges/" + name.removesuffix(".example"))
            bundle.write(output / "Labour.xlsx", "Labour.xlsx")
            bundle.write(output / "Estimate and schedule.xlsx", "Estimate and schedule.xlsx")
            bundle.write(output / "Two gauges P1.xlsx", "Examples/Two gauges P1.xlsx")
            bundle.write(output / "Inlet.xlsx", "Two gauges/execution/PKG-02/DEL-02-01/Work/Inlet.xlsx")
            for path in sorted(library.rglob("*")):
                relative = path.relative_to(library)
                if path.is_file() and relative.parts[0] in {
                        "LICENSE.md", "README.md", "skills", "tools", "agents", "docs"}:
                    bundle.write(path, "Library/" + relative.as_posix())
        with destination.open("xb") as stream:
            stream.write((work / "trial.zip").read_bytes())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        pack(Path(os.environ["CHIRALITY_LIBRARY"]).resolve(), args.destination)
    except (ImportError, KeyError, OSError, ValueError, subprocess.SubprocessError) as error:
        parser.error(str(error))
