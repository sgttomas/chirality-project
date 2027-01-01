"""Select engineering localities from an agreed register before reading any scope."""

import csv
from io import StringIO
import re

import yaml

from tools.deliverables.cli import UniqueLoader, parse
from tools.job.request import fingerprint, missing_folder


BASIS = "execution/_Decomposition/DECOMPOSITION.md"
REGISTER = "execution/_Decomposition/Deliverables.csv"
FOLDERS = ("skills", "tools", "workflows")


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
            if (matches or not creating) and (
                    matches != [part] or root.kind(f"{parent}/{part}") != "directory"):
                raise ValueError(f"Expected one current folder {parent}/{part}. Found {sorted(matches)}")
            parent += "/" + part
        paths[key] = parent
    return paths


def check_scope(text, key, package, name):
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError(f"Missing scope header in {name}")
    end = lines.index("---", 1)
    meta = yaml.load("\n".join(lines[1:end]), Loader=UniqueLoader)
    if (not isinstance(meta, dict) or meta.get("schema") != "chirality-deliverable-sow/v1"
            or meta.get("deliverable_id") != key or meta.get("package_id") != package
            or meta.get("decomposition_basis") != BASIS
            or not any(line.strip() for line in lines[end+1:])):
        raise ValueError(f"Missing scope or wrong identity in {name}")


def inspect(root, plan, selected, *, prepare_folders=True):
    def read(name):
        if root.kind(name) != "file":
            raise ValueError(f"Missing current record: {name}. An empty folder cannot restore it.")
        data = root.read(name)
        plan["inputs"][name] = fingerprint(data)
        return data.decode("utf-8-sig")

    if not read(BASIS).strip():
        raise ValueError(f"Empty project breakdown: {BASIS}")
    rows = register(read(REGISTER))
    paths = locate(root, rows, selected)
    records = []
    if prepare_folders:
        for name in FOLDERS:
            missing_folder(root, plan, name)
    for key, path in paths.items():
        row = rows[key]
        scope = f"{path}/ScopeOfWork.md"
        declaration = f"{path}/deliverable.yaml"
        check_scope(read(scope), key, row["PackageID"], scope)
        record = parse(read(declaration), declaration, expected_id=key)
        if record.get("name") != row["Name"]:
            raise ValueError(f"Name differs from the agreed register: {declaration}")
        for need in record["needs"]:
            if need["from"].startswith("DEL-") and need["from"] not in rows:
                raise ValueError(f"Unregistered supplier for {key}: {need['from']}")
        if prepare_folders:
            missing_folder(root, plan, f"{path}/Work")
        records.append({"id": key, "name": row["Name"], "canonical": row.get("CanonicalID", key),
                        "responsible": row.get("ResponsibleParty", ""), "scope": scope,
                        "declaration": declaration, "work": f"{path}/Work", "needs": record["needs"]})
    plan["selection"] = {"version": 1, "records": records}


def check_work_destination(root, plan, destination, data):
    parts = destination.split("/")
    if (parts[0].casefold() != "execution" or len(parts) < 2
            or parts[1] == "_Decomposition"):
        return
    if len(parts) == 4 and parts[3] in {"ScopeOfWork.md", "deliverable.yaml"}:
        if root.kind(REGISTER) != "file":
            raise ValueError(f"Identify the agreed deliverable in {REGISTER} first.")
        basis = root.read(BASIS)
        if not basis.strip():
            raise ValueError(f"Empty project breakdown: {BASIS}")
        plan["inputs"][BASIS] = fingerprint(basis)
        source = root.read(REGISTER)
        plan["inputs"][REGISTER] = fingerprint(source)
        rows = register(source.decode("utf-8-sig"))
        key = parts[2]
        paths = locate(root, rows, [key], creating=True)
        if paths[key] != "/".join(parts[:3]):
            raise ValueError(f"Check the selected locality against {REGISTER}")
        text = data.decode("utf-8-sig")
        if parts[3] == "ScopeOfWork.md":
            check_scope(text, key, parts[1], destination)
        elif parse(text, destination, expected_id=key).get("name") != rows[key]["Name"]:
            raise ValueError(f"Name differs from the agreed register: {destination}")
        return
    if len(parts) < 5 or parts[3] != "Work":
        raise ValueError("Select the responsible deliverable's Work folder for working material.")
    inspect(root, plan, [parts[2]], prepare_folders=False)
    record, = plan["selection"]["records"]
    if record["work"] != "/".join(parts[:4]):
        raise ValueError(f"Working destination differs from the selected deliverable: {destination}")
