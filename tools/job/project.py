"""Inspect an engineering job or preview a specific creation in its folder."""

import argparse
import csv
import json
from pathlib import Path
import sys
from zipfile import ZipFile

import yaml

from tools.job.current import BASIS, REGISTER, check_work_destination, inspect
from tools.job.files import Root
from tools.job.request import fingerprint, new_file, perform, preview


def methods():
    application = Path(sys.argv[0]).absolute()
    with ZipFile(application) as package:
        sources = json.loads(package.read("sources.json"))
    library = application.parent / "Library"
    with Root(library) as root:
        for name, digest in sources["files"].items():
            if fingerprint(root.read(name)) != digest:
                raise ValueError(f"Library file differs from the selected edition: {name}")
    return {"edition": sources["edition"], "location": str(library), "methods": sources["methods"]}


def arguments():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    actions = parser.add_subparsers(required=True, dest="action")
    actions.add_parser("methods", help="Check the supplied Library edition and show the five project methods")
    for verb, description in [
        ("status", "Read the current scopes and needs, or identify an early brief"),
        ("prepare", "Add missing Work and project method folders after scope setup"),
        ("save", "Create one new document from standard input and any listed parent folders"),
    ]:
        cmd = actions.add_parser(verb, help=description, allow_abbrev=False)
        cmd.add_argument("job", help="Absolute path to the existing engineering job root")
        cmd.add_argument("--using", action="append", default=[], metavar="PATH",
                         help="Check a named input relative to the job and include its revision. Repeat as needed.")
        if verb == "save":
            cmd.add_argument("destination", help="New file relative to the job")
        else:
            cmd.add_argument("--select", action="append", metavar="DEL-ID",
                             help="Only inspect this numeric deliverable ID. Repeat to select more.")
        if verb != "status":
            cmd.add_argument("--recipient", required=True, help="Who can receive the material here")
            cmd.add_argument("--apply", metavar="CONFIRMATION", help="Apply an unchanged preview")
            cmd.add_argument("--authorised", action="store_true",
                             help="Current request, revision, material and recipients are authorised")
            cmd.add_argument("--unwatched", action="store_true",
                             help="The intended destination has no automatic loader or execution")
    return parser.parse_args()


def run(args, created):
    if args.action == "methods":
        return methods()
    data = sys.stdin.buffer.read() if args.action == "save" else None
    with Root(args.job) as root:
        plan = preview(root, args)
        if args.action == "save":
            new_file(root, plan, args.destination, data)
            check_work_destination(root, plan, args.destination, data)
        else:
            if (args.action == "status" and not args.select
                    and root.kind(REGISTER) == root.kind(BASIS) == "missing"):
                return {"job": args.job, "inputs": plan["inputs"],
                        "coverage": "No current register or breakdown at the standard paths. "
                                    "Check the team's layout or start from the brief."}
            inspect(root, plan, args.select)
            if args.action == "status":
                plan["missing_folders"] = plan.pop("new_folders")
                return plan
            plan["library"] = methods()["edition"]
        return perform(root, plan, args, data, created)


def main():
    args = arguments()
    created = []
    try:
        print(json.dumps(run(args, created), indent=2, ensure_ascii=False, allow_nan=False))
    except (OSError, ValueError, TypeError, csv.Error, yaml.YAMLError, RecursionError) as error:
        report = {"error": str(error), "created_before_error": created}
        if isinstance(error, OSError) and getattr(args, "apply", None):
            report["next"] = "Inspect the proposed destinations for partial effects before retrying."
        print(json.dumps(report, ensure_ascii=False), file=sys.stderr)
        return 1
    return 0
