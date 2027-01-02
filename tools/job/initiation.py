"""Guide an engineering start from the team's selected records and requested work."""

import yaml

from tools.job.current import (
    BASIS, REGISTER, FOLDERS, breakdown, check_proposed_needs, check_scope, declaration, locate, read_record,
)
from tools.job.request import fingerprint, new_file


def guide(root, plan, selected, library):
    """Look only at the standard breakdown and the contributions the person names."""
    plan.pop("new_folders")
    plan["library"] = library["location"]
    plan["edition"] = library["edition"]
    plan["choices"] = [
        "Confirm this job's adopted edition and roles before using these kit methods. "
        "Keep drafts in conversation until a specific file operation is requested.",
        ("Check which practices in the selected profile still apply. Keep appointments and "
         "exceptions with their own job." if "profile" in plan else
         "If the team is unfamiliar, ask who will do the work. Start with an example, reuse a saved profile or "
         "select permitted practices to copy. See Organisation.md."),
        "Use Initiation.md to examine the request, revisions and first decision. "
        "Recheck changed sources before carrying any answer forward.",
    ]
    if plan.get("missing_inputs"):
        plan["choices"].append("Identify which uses need the missing inputs. Continue supported work.")
    routes = {m["method"].split("/")[1]: m for m in library["methods"]}
    plan["methods"] = [routes["prepare-sources-and-dbm"]]
    missing = []
    for name in (BASIS, REGISTER):
        kind = root.kind(name)
        if kind == "directory":
            raise ValueError(f"Expected a file at {name}")
        if kind == "missing":
            missing.append(name)
    if missing:
        if selected:
            raise ValueError(f"Cannot locate selected work without {', '.join(missing)}")
        if len(missing) == 2:
            plan["choices"].append(
                "No standard breakdown here yet. For a new brief, draft a working design basis and "
                "propose the breakdown. For an existing job, check its layout and recover prior work.")
            plan["methods"].append(routes["project-decomp"])
        else:
            plan["missing_records"] = missing
            plan["choices"].append(
                "Recover the missing part of the breakdown. Do not recreate it from a surviving file.")
        return plan

    rows = breakdown(root, plan)
    plan["choices"].append("Confirm the accepted revision and selected work with the team. "
                           "A register alone cannot establish acceptance or a request for setup.")
    if not selected:
        plan["choices"].append(f"Choose a contribution from {REGISTER} and repeat with --select DEL-nn-nn.")
        plan["registered"] = len(rows)
        return plan

    plan["methods"].extend(routes[n] for n in ("project-setup", "scope-of-work", "dependency-extract"))
    plan["contributions"] = []
    for key, path in locate(root, rows, selected, creating=True).items():
        row = rows[key]
        scope, source = f"{path}/ScopeOfWork.md", f"{path}/deliverable.yaml"
        item = {"id": key, "name": row["Name"], "responsible": row.get("ResponsibleParty", ""),
                "scope": scope, "declaration": source}
        gaps = [p for p in (scope, source) if root.kind(p) == "missing"]
        if scope not in gaps:
            item.update(check_scope(read_record(root, plan, scope), key, row, scope))
        if source not in gaps:
            record = declaration(read_record(root, plan, source), source, key, rows)
            item["needs"] = record["needs"]
        if gaps:
            item["missing"] = gaps
            item["next"] = ("Check for missing work before creating anything. "
                            "Use project-setup for a new contribution." if source in gaps else
                            "Recover the scope or author it with scope-of-work before examining needs.")
        elif not item["needs"]:
            item["next"] = ("No needs declared. Examine the scope and recipients with dependency-extract. "
                            "An empty list cannot establish independence.")
        else:
            item["next"] = ("Check the selected uses against their actual inputs. "
                            "Draft the next contribution or identify what still waits.")
        item["missing_folders"] = []
        for folder in (*FOLDERS, f"{path}/Work"):
            kind = root.kind(folder)
            if kind == "file":
                raise ValueError(f"A file occupies a requested folder: {folder}")
            if kind == "missing":
                item["missing_folders"].append(folder)
        plan["contributions"].append(item)
    return plan


def skeleton(key, name):
    """Match the selected Library's --current scaffold, including its quoting."""
    return yaml.safe_dump({"id": key, "name": name, "needs": []}, sort_keys=False).encode()


def scaffold(root, plan, key):
    rows = breakdown(root, plan)
    path = locate(root, rows, [key], creating=True)[key]
    if root.kind(path) == "directory" and root.names(path):
        raise ValueError(f"Check existing work at {path} before preparing a new deliverable.")
    data = skeleton(key, rows[key]["Name"])
    new_file(root, plan, f"{path}/deliverable.yaml", data)
    plan["identity"] = {"id": key, "name": rows[key]["Name"]}
    return data


def first_needs(root, plan, key, recovery, data):
    """Only finish a pristine Library declaration after its scope has been authored."""
    rows = breakdown(root, plan)
    path = locate(root, rows, [key])[key]
    scope, source = f"{path}/ScopeOfWork.md", f"{path}/deliverable.yaml"
    check_scope(read_record(root, plan, scope), key, rows[key], scope)
    original = root.read(source)
    if original != skeleton(key, rows[key]["Name"]):
        raise ValueError(f"Only an unchanged initial declaration can be filled: {source}")
    if not recovery.endswith(".txt") or root.read(recovery) != original:
        raise ValueError("Identify a separate, identical recovery copy of the prepared file (.txt).")
    plan["inputs"][source] = plan["inputs"][recovery] = fingerprint(original)
    if not data.startswith(b"needs:"):
        raise ValueError("Supply only the needs list, starting with 'needs:'.")
    updated = original.removesuffix(b"needs: []\n") + data
    record = declaration(updated.decode("utf8"), source, key, rows)
    if set(record) != {"id", "name", "needs"} or not record["needs"]:
        raise ValueError("Only a nonempty list of initial needs can be added.")
    check_proposed_needs(plan, record)
    plan["initial_needs"] = {"path": source, "recovery": recovery, "sha256": fingerprint(updated),
                             "count": len(record["needs"])}
    return original, updated
