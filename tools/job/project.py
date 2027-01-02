"""Start or resume an engineering job and preview requested file operations."""

import argparse
import csv
import json
from pathlib import Path
import sys
from zipfile import ZipFile

import yaml

from tools.job.current import BASIS, REGISTER, check_work_destination, inspect
from tools.job.files import Root
from tools.job.initiation import first_needs, guide, scaffold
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
        ("guide", "Find a useful starting point from selected inputs without changing the job"),
        ("status", "Read the current scopes and needs, or identify an early brief"),
        ("scaffold", "Prepare one new declaration from the agreed register"),
        ("initial-needs", "Fill only an untouched prepared declaration from standard input"),
        ("prepare", "Add missing Work and project method folders after scope setup"),
        ("save", "Create one new document from standard input and any listed parent folders"),
    ]:
        cmd = actions.add_parser(verb, help=description, allow_abbrev=False)
        cmd.add_argument("job", help="Absolute path to the existing engineering job root")
        cmd.add_argument("--using", action="append", default=[], metavar="PATH",
                         help="Check a named input relative to the job and include its revision. Repeat as needed.")
        cmd.add_argument("--profile", metavar="FILE",
                         help="Include the revision of this explicitly selected absolute organisation profile")
        if verb == "save":
            cmd.add_argument("destination", help="New file relative to the job")
        elif verb in {"scaffold", "initial-needs"}:
            cmd.add_argument("deliverable", metavar="DEL-ID", help="One numeric deliverable ID")
            if verb == "initial-needs":
                cmd.add_argument("--recovery", required=True, metavar="PATH",
                                 help="Existing job-relative .txt copy of the original empty declaration")
        else:
            cmd.add_argument("--select", action="append", metavar="DEL-ID",
                             help="Only inspect this numeric deliverable ID. Repeat to select more.")
        if verb not in {"status", "guide"}:
            cmd.add_argument("--recipient", required=True, help="Who can receive the material here")
            cmd.add_argument("--apply", metavar="CONFIRMATION", help="Apply an unchanged preview")
            cmd.add_argument("--authorised", action="store_true",
                             help="Current request, revision, material and recipients are authorised")
            cmd.add_argument("--unwatched", action="store_true",
                             help="The intended destination has no automatic loader or execution")
    return parser.parse_args()


def run(args, created, edited):
    if args.action == "methods":
        return methods()
    data = sys.stdin.buffer.read() if args.action in {"save", "initial-needs"} else None
    original = None
    with Root(args.job) as root:
        plan = preview(root, args)
        if args.action == "guide":
            return guide(root, plan, args.select, methods())
        if args.action in {"scaffold", "initial-needs"}:
            plan["library"] = methods()["edition"]
            if args.action == "scaffold":
                data = scaffold(root, plan, args.deliverable)
            else:
                original, data = first_needs(root, plan, args.deliverable, args.recovery, data)
        elif args.action == "save":
            new_file(root, plan, args.destination, data)
            check_work_destination(root, plan, args.destination, data)
        else:
            if (args.action == "status" and not args.select
                    and root.kind(REGISTER) == root.kind(BASIS) == "missing"):
                plan.pop("new_folders")
                plan["coverage"] = ("No current register or breakdown at the standard paths. "
                                    "Check the team's layout or start from the brief.")
                return plan
            inspect(root, plan, args.select)
            if args.action == "status":
                plan["missing_folders"] = plan.pop("new_folders")
                return plan
            plan["library"] = methods()["edition"]
        return perform(root, plan, args, data, created, edited, original=original)


def main():
    args = arguments()
    created = []
    edited = []
    try:
        print(json.dumps(run(args, created, edited), indent=2, ensure_ascii=False, allow_nan=False))
    except (OSError, ValueError, TypeError, csv.Error, yaml.YAMLError, RecursionError) as error:
        report = {"error": str(error), "created_before_error": created, "edited_before_error": edited}
        if getattr(args, "apply", None) and (isinstance(error, OSError) or args.action == "initial-needs"):
            report["next"] = "Inspect the proposed destinations for partial effects before retrying."
        print(json.dumps(report, ensure_ascii=False), file=sys.stderr)
        return 1
    return 0
