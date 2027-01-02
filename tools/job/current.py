"""Select engineering localities from an agreed register before reading any scope."""

import csv
from importlib.resources import files
from io import StringIO
import json
from pathlib import Path
import re

from tools.deliverables.cli import parse
from tools.job.request import fingerprint, missing_folder
from tools.scope_of_work.common import load_catalog, parse_sow_text, validate_document


BASIS = "execution/_Decomposition/DECOMPOSITION.md"
REGISTER = "execution/_Decomposition/Deliverables.csv"
FOLDERS = ("skills", "tools", "workflows")
CATALOG = load_catalog(files("tools.scope_of_work").joinpath("id_catalog.json"))


def register(text):
    rows = csv.DictReader(StringIO(text, newline=""), strict=True)
    header = rows.fieldnames or []
    if (len(header) != len(set(header)) or
            not {"DeliverableID", "PackageID", "Name"}.issubset(header)):
        raise ValueError(f"Check the headers in {REGISTER}")
    entries = {}
    for row in rows:
        key = row["DeliverableID"]
        if (None in row or None in row.values() or not re.fullmatch(r"DEL-[0-9]{2}-[0-9]{2}", key)
                or key in entries or row["PackageID"] != "PKG-" + key[4:6]
                or not row["Name"].strip()):
            raise ValueError(f"Invalid or duplicate identity, parent or name at {REGISTER}:{rows.line_num}")
        canonical = row.get("CanonicalID", key)
        if not re.fullmatch(key + r"(?:_[^/\\\s]+)?", canonical):
            raise ValueError(f"Check the canonical ID for {key}")
        entries[key] = row
    if not entries:
        raise ValueError(f"No deliverables in {REGISTER}")
    return entries


def locate(root, rows, selected, *, creating=False):
    paths = {}
    names = {}
    for key in selected or rows:
        if key not in rows or key in paths:
            raise ValueError(f"Unknown or repeated selection: {key}")
        parent = "execution"
        for part in (rows[key]["PackageID"], key):
            if parent not in names:
                names[parent] = [] if creating and root.kind(parent) == "missing" else root.names(parent)
            matches = [n for n in names[parent] if re.fullmatch(part + r"(?:[ _-].*)?", n, re.I)]
            if not matches and not creating:
                raise ValueError(f"Missing current folder {parent}/{part}. Check the agreed selection. "
                                 "For a partially set up job use --select with the intended deliverable ID.")
            if matches and (matches != [part] or root.kind(f"{parent}/{part}") != "directory"):
                raise ValueError(f"Expected one current folder {parent}/{part}. Found {sorted(matches)}")
            parent += "/" + part
        if root.kind(parent) == "directory":
            pending = [n for n in root.names(parent) if re.fullmatch(r"\.(?:deliverable|needs)-[0-9a-f]{32}", n)]
            if pending:
                raise ValueError(f"Possible interrupted setup in {parent}: {pending}. "
                                 "Inspect the declaration and recovery copy before retrying.")
        paths[key] = parent
    return paths


def check_scope(text, key, row, name):
    # Validate the selected bytes, without letting a path-based reader search the job.
    # Coverage hints in the register are best-effort. The scope carries its own refs.
    doc = parse_sow_text(Path(name), text, CATALOG)
    meta = doc.frontmatter
    if (meta.get("deliverable_id") != key or meta.get("package_id") != row["PackageID"]
            or meta.get("decomposition_basis") != BASIS):
        raise ValueError(f"Wrong scope identity or basis in {name}")
    issues = validate_document(doc, CATALOG)
    if issues:
        raise ValueError(f"Check {name} before use: " + "; ".join(issues))
    return {field: meta[field] for field in ("project_scope_refs", "package_objective_refs")}


def read_record(root, plan, name):
    if root.kind(name) != "file":
        raise ValueError(f"Missing current record: {name}. An empty folder cannot restore it.")
    data = root.read(name)
    plan["inputs"][name] = fingerprint(data)
    return data.decode("utf-8-sig")


def breakdown(root, plan):
    if not read_record(root, plan, BASIS).strip():
        raise ValueError(f"Empty project breakdown: {BASIS}")
    return register(read_record(root, plan, REGISTER))


def declaration(text, path, key, rows):
    record = parse(text, path, expected_id=key)
    if record.get("name") != rows[key]["Name"]:
        raise ValueError(f"Name differs from the agreed register: {path}")
    for need in record["needs"]:
        if need["from"].startswith("DEL-") and need["from"] not in rows:
            raise ValueError(f"Unregistered supplier for {key}: {need['from']}")
    # The selection and its preview must be able to show every proposed use.
    json.dumps(record["needs"], allow_nan=False)
    return record


def check_proposed_needs(plan, record):
    seen = set()
    for need in record["needs"]:
        identity = json.dumps(need, sort_keys=True, allow_nan=False)
        if identity in seen:
            raise ValueError("Repeated identical need. Keep distinct uses and conditions separate.")
        seen.add(identity)
        if need["from"] == record["id"]:
            plan["review"] = "Self-reference. Check which earlier result the same deliverable needs and when."


def inspect(root, plan, selected, *, prepare_folders=True):
    rows = breakdown(root, plan)
    paths = locate(root, rows, selected)
    records = []
    if prepare_folders:
        for name in FOLDERS:
            missing_folder(root, plan, name)
    for key, path in paths.items():
        row = rows[key]
        scope = f"{path}/ScopeOfWork.md"
        source = f"{path}/deliverable.yaml"
        check_scope(read_record(root, plan, scope), key, row, scope)
        record = declaration(read_record(root, plan, source), source, key, rows)
        if prepare_folders:
            missing_folder(root, plan, f"{path}/Work")
        records.append({"id": key, "name": row["Name"], "canonical": row.get("CanonicalID", key),
                        "responsible": row.get("ResponsibleParty", ""), "scope": scope,
                        "declaration": source, "work": f"{path}/Work", "needs": record["needs"]})
    plan["selection"] = {"version": 1, "records": records}


def check_work_destination(root, plan, destination, data):
    parts = destination.split("/")
    if (parts[0].casefold() != "execution" or len(parts) < 2
            or parts[1] == "_Decomposition"):
        return
    if len(parts) == 4 and parts[3] in {"ScopeOfWork.md", "deliverable.yaml"}:
        if root.kind(REGISTER) != "file":
            raise ValueError(f"Identify the agreed deliverable in {REGISTER} first.")
        rows = breakdown(root, plan)
        key = parts[2]
        paths = locate(root, rows, [key], creating=True)
        if paths[key] != "/".join(parts[:3]):
            raise ValueError(f"Check the selected locality against {REGISTER}")
        text = data.decode("utf-8")
        if parts[3] == "ScopeOfWork.md":
            if text.startswith("\ufeff"):
                raise ValueError("Save the proposed ScopeOfWork.md as UTF-8 without a byte order mark. "
                                 "The Library expects the opening --- at the first byte.")
            check_scope(text, key, rows[key], destination)
        else:
            record = declaration(text, destination, key, rows)
            check_proposed_needs(plan, record)
            if record["needs"]:
                scope = f"{paths[key]}/ScopeOfWork.md"
                check_scope(read_record(root, plan, scope), key, rows[key], scope)
        return
    if len(parts) < 5 or parts[3] != "Work":
        raise ValueError("Select the responsible deliverable's Work folder for working material.")
    inspect(root, plan, [parts[2]], prepare_folders=False)
    record, = plan["selection"]["records"]
    if record["work"] != "/".join(parts[:4]):
        raise ValueError(f"Working destination differs from the selected deliverable: {destination}")
