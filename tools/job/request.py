"""Preview a specific creation and bind it to its inputs at the time of use."""

from hashlib import sha256
import json
from pathlib import PurePosixPath


ENTRY_FILES = {
    "agent.md", "agents.md", "agents.override.md", "claude.md", "claude.local.md",
    "gemini.md", "init-prompt.md", "qwen.md",
}


def fingerprint(data):
    return sha256(data).hexdigest()


def preview(root, args):
    revisions = {}
    for name in args.using:
        if root.kind(name) != "file":
            raise ValueError(f"Missing requested input: {name}")
        revisions[name] = fingerprint(root.read(name))
    return {"job": args.job, "directory_id": root.identity, "operation": args.action,
            "inputs": revisions, "new_folders": []}


def missing_folder(root, plan, name):
    kind = root.kind(name)
    if kind == "file":
        raise ValueError(f"A file occupies a requested folder: {name}")
    if kind == "missing" and name not in plan["new_folders"]:
        plan["new_folders"].append(name)


def new_file(root, plan, name, data):
    path = PurePosixPath(name)
    if (path.is_absolute() or path.as_posix() != name or not data
            or any(part.startswith(".") for part in path.parts)
            or path.suffix.lower() not in {".md", ".txt", ".csv", ".yaml", ".xlsx"}
            or path.name.casefold() in ENTRY_FILES
            or any(part.casefold() in {"skills", "tools", "workflows"} for part in path.parts)):
        raise ValueError("Use a new job document or workbook with nonempty contents.")
    if path.suffix.lower() != ".xlsx":
        try:
            data.decode("utf-8")
        except UnicodeDecodeError as error:
            raise ValueError(f"Expected UTF-8 text for {name}") from error
    if root.kind(name) != "missing":
        raise ValueError(f"Destination occupied: {name}")
    for parent in reversed(path.parents):
        if parent.parts:
            missing_folder(root, plan, str(parent))
    plan["new_file"] = {"path": name, "sha256": fingerprint(data), "bytes": len(data)}


def perform(root, plan, args, data, created):
    plan["recipient"] = args.recipient
    if not args.recipient.strip():
        raise ValueError("Identify the permitted recipients for this request.")
    key = fingerprint(json.dumps(plan, sort_keys=True, allow_nan=False).encode())
    if args.apply is None:
        return {"preview": plan, "confirmation": key, "created": []}
    if not args.authorised or not args.unwatched:
        raise ValueError("Confirm current authority, recipients, material and an unwatched destination.")
    if key != args.apply:
        raise ValueError("Request or inputs changed. Compare the job, paths, recipient and file "
                         "fingerprints with a fresh preview before proceeding.")
    for name in plan["new_folders"]:
        root.mkdir(name)
        created.append(name + "/")
    if "new_file" in plan:
        name = plan["new_file"]["path"]
        root.create(name, data)
        created.append(name)
        if root.read(name) != data:
            raise ValueError(f"Saved bytes could not be verified. Inspect {name} before use.")
    return {"request": plan, "created": created,
            "next": "Check new content in the owning tool. Existing files were not replaced."}
