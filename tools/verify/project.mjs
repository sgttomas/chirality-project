// Check a sealed build without loading it. Use the operator's own inputs and tools.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { hash } from "node:crypto";
import { lstatSync, readFileSync, realpathSync } from "node:fs";
import { dirname, isAbsolute, join, relative, resolve, sep } from "node:path";
import { pathToFileURL } from "node:url";
import { parseArgs } from "node:util";
import { appRevision } from "../../edition/retained.mjs";
import selection from "../../edition/selection.json" with { type: "json" };

const source = realpathSync(resolve(import.meta.dirname, "../.."));
const sha = (bytes) => hash("sha256", bytes);
const oid = /^[a-f0-9]{40}$/;
const digest = /^[a-f0-9]{64}$/;

function independent(path, root) {
  const diff = relative(root, path);
  assert(diff.startsWith(".." + sep), "Keep evidence and trusted tools outside the build");
}

function read(path) {
  const info = lstatSync(path);
  assert(info.isFile() && info.nlink === 1, "Expected a separate regular file");
  return readFileSync(path);
}

export function checkBinding(bytes, pins, offline) {
  const { project, app, builder, inventory, binding } = pins;
  assert.match(project ?? "", oid, "Supply the full Project revision");
  assert.equal(app, selection.app, "Different selected App revision");
  assert(builder?.trim() && !/[\r\n]/.test(builder), "Supply the expected builder");
  assert.match(inventory ?? "", digest, "Supply the independent inventory digest");
  assert.match(binding ?? "", digest, "Supply the independent binding digest");
  assert.equal(sha(bytes), binding, "Binding changed");
  assert.deepEqual(JSON.parse(bytes), {
    schema: "chirality-project-build/v1", project, app, builder,
    library: selection.library, t3: selection.t3, inventorySha256: inventory,
    offline: { path: "Chirality.html", sha256: sha(offline) },
  }, "Project binding disagrees with the selected sources, builder or outputs");
}

export async function inspect(output, evidence, pins, desktop) {
  const { APP_SOURCE, APP_VERIFIER } = process.env;
  assert(APP_SOURCE && APP_VERIFIER, "Set APP_SOURCE and APP_VERIFIER to trusted App inputs");
  const folder = realpathSync(output);
  const records = realpathSync(evidence);
  const tools = realpathSync(APP_VERIFIER);
  for (const path of [records, tools, source, realpathSync(APP_SOURCE)]) {
    independent(path, folder);
    independent(folder, path);
  }
  const bytes = read(join(records, "binding.json"));
  checkBinding(bytes, pins, read(join(folder, "Chirality.html")));
  assert.equal(read(join(records, "inventory.sha256")).toString(), pins.inventory + "\n",
    "Retained inventory digest differs");
  const git = (...args) => execFileSync("git", ["--no-replace-objects", "-C", source, ...args],
    { env: { PATH: process.env.PATH } });
  assert.equal(git("cat-file", "-t", pins.project).toString().trim(), "commit",
    "Select a Project commit");
  const chosen = git("show", pins.project + ":edition/selection.json");
  assert.deepEqual(JSON.parse(chosen), selection, "Use the Project selection for this build");
  const inventory = read(join(folder, "inventory.json"));
  assert.equal(sha(inventory), pins.inventory, "Inventory changed");
  assert.equal(JSON.parse(inventory).app, pins.app, "Wrong App revision in inventory");
  // Only the separately prepared App export is executable. Its locked npm
  // installation, the Git repositories and this tool must be trusted independently.
  assert.equal(appRevision(tools, APP_SOURCE, true), pins.app);
  const { installedVersion, verify } = await import(pathToFileURL(join(tools, "tools/verify.mjs")));
  const upstream = JSON.parse(read(join(tools, "frontend/upstream.json")));
  const { version, commit, pnpmLock } = upstream;
  assert.deepEqual({ version, commit, pnpmLock }, selection.t3, "Check the selected T3 pin");
  const { tag, commit: libraryCommit } = JSON.parse(read(join(tools, "methods/library.json")));
  assert.deepEqual({ tag, commit: libraryCommit }, selection.library, "Check the selected Library");
  let installed;
  if (desktop !== undefined) {
    assert(process.platform === "darwin", "Installed desktop verification requires macOS");
    assert(isAbsolute(desktop), "Supply an absolute installed .app path");
    const path = realpathSync(desktop);
    assert(path.endsWith(".app"), "Supply an installed .app bundle");
    independent(path, folder);
    independent(folder, path);
    independent(records, path);
    installed = { path, bundle: upstream.bundleId, version: installedVersion(path) };
  }
  const checked = verify(folder, installed ? installed.version : version, pins.inventory);
  assert.equal(checked.app, pins.app, "Different verified App revision");
  return { ...pins, folder, files: checked.files, installed };
}

function report(result) {
  const { folder, builder, project, app, installed, files, inventory, binding } = result;
  console.log("Verified", files, "inventoried files and the separate Project binding.");
  console.log("Project", project, "\nApp", app, "\nBuilder label", builder);
  console.log("Inventory SHA-256", inventory, "\nBinding SHA-256", binding);
  console.log("Library", selection.library.tag, selection.library.commit);
  console.log("T3 Code", selection.t3.version, selection.t3.commit);
  console.log("Standalone file", join(folder, "Chirality.html"));
  if (!installed) {
    console.log("Files only. Installed desktop compatibility remains unverified. Do not select.");
    return;
  }
  console.log("Installed desktop", installed.path, installed.bundle, installed.version);
  console.log("Resolved web folder", join(folder, "web"));
  for (let path = join(folder, "web"); ; path = dirname(path)) {
    const { uid, gid, mode } = lstatSync(path);
    console.log(path, "owner", uid, "group", gid, "mode", (mode & 0o7777).toString(8));
    if (dirname(path) === path) break;
  }
  console.log("No frontend was loaded or selected. You can decline.");
  console.log("This check cannot authenticate the builder. Verify the source of both digests.");
  console.log("A trusted frontend can access the connected T3 session and its permitted operations.");
  console.log("Owners, administrators or anyone able to replace a parent folder can change what loads.");
  console.log("Inspect folder ACLs, Settings → General → Privacy & telemetry and sharing before trust.");
  console.log("Review server access, providers and approvals. T3 can reload a changed frontend.");
}

if (import.meta.main) {
  try {
    const options = Object.fromEntries(["project", "app", "builder", "inventory", "binding", "desktop"]
      .map((name) => [name, { type: "string" }]));
    const { values, positionals } = parseArgs({
      options: { ...options, files: { type: "boolean" } }, allowPositionals: true,
    });
    const { desktop, files, ...pins } = values;
    assert(positionals.length === 2 && Boolean(files) !== Boolean(desktop),
      "Supply OUTPUT EVIDENCE and either --desktop PATH or --files");
    report(await inspect(...positionals, pins, desktop));
  } catch (error) {
    console.error("Verification refused. Leave the current frontend in place.", error.message);
    process.exitCode = 1;
  }
}
