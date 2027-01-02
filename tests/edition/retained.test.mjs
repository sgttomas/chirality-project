import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { hash } from "node:crypto";
import {
  existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, realpathSync, rmSync,
  symlinkSync, writeFileSync,
} from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { appRevision, cleanProject, destinations, retain, snapshotEdition } from "../../edition/retained.mjs";
import selection from "../../edition/selection.json" with { type: "json" };
import { driver } from "../../edition/trial.mjs";

function scratch(t) {
  const folder = mkdtempSync(join(realpathSync(tmpdir()), "project-retained-"));
  t.after(() => rmSync(folder, { recursive: true, force: true }));
  return folder;
}

test("preserve the trial and refuse existing, aliased or nested destinations before building", (t) => {
  const folder = scratch(t);
  const sources = join(folder, "inputs");
  const output = join(folder, "pair");
  const evidence = join(folder, "evidence");
  const previous = join(folder, "previous");
  mkdirSync(sources);
  mkdirSync(previous);
  mkdirSync(join(folder, "Desktop.app/Contents"), { recursive: true });
  writeFileSync(join(previous, "inventory.json"), "prior");
  symlinkSync(sources, join(folder, "alias"), "dir");
  symlinkSync(output, join(folder, "dangling"), "dir");
  const locate = (out, records = evidence, builder = "test") =>
    destinations(["--retain", out, records, builder], [sources]);
  assert.equal(destinations([], [sources]), null);
  assert.deepEqual(locate(output), { output, evidence, builder: "test" });
  for (const path of ["pair", sources, join(folder, "Desktop.app/Contents/build"),
    join(folder, "dangling"), join(sources, "new"),
    join(folder, "alias/new"), join(previous, "next")]) {
    assert.throws(() => locate(path));
    assert.throws(() => locate(output, path));
  }
  assert.throws(() => locate(output, output), /separate/);
  assert.throws(() => locate(output, evidence, "  "), /BUILDER/);
  assert.throws(() => destinations([output], [sources]), /--retain/);
  assert(!existsSync(output) && !existsSync(evidence));
  assert.equal(readFileSync(join(previous, "inventory.json"), "utf8"), "prior");
});

test("only a clean Project commit can supply the retained recipe", (t) => {
  const folder = scratch(t);
  const project = join(folder, "checkout");
  const snapshot = join(folder, "snapshot");
  mkdirSync(project);
  mkdirSync(snapshot);
  const head = execFileSync("git", ["rev-parse", "HEAD"], { encoding: "utf8" }).trim();
  const git = (...args) => execFileSync("git", ["-C", project, ...args]);
  git("init", "-q");
  git("fetch", "-q", "--depth=1", "--no-tags", process.cwd(), head);
  git("checkout", "-q", "--detach", head);
  assert.equal(cleanProject(project), head);
  const recipe = join(project, "edition/trial.mjs");
  const copy = snapshotEdition(project, head, snapshot);
  assert.deepEqual(readFileSync(join(copy, "trial.mjs")), readFileSync(recipe));
  writeFileSync(join(project, "unexpected"), "untracked");
  assert.throws(() => cleanProject(project), /clean Project/);
  writeFileSync(recipe, "// changed");
  assert.throws(() => snapshotEdition(project, head, folder), /input changed/);
});

function fixture(t) {
  const folder = scratch(t);
  const output = join(folder, "pair");
  const evidence = join(folder, "evidence");
  const plan = { output, evidence, project: "a".repeat(40), builder: "Test builder" };
  const markdown = Buffer.from("# Example edit\n");
  const offline = Buffer.from("<html>Offline</html>");
  const record = {
    app: selection.app, upstream: selection.t3, library: selection.library,
    files: { "Chirality.html": hash("sha256", offline), "web/index.html": hash("sha256", "Web") },
  };
  mkdirSync(join(output, "web"), { recursive: true });
  writeFileSync(join(output, "web/index.html"), "Web");
  writeFileSync(join(output, "Chirality.html"), offline);
  const inventory = join(output, "inventory.json");
  writeFileSync(inventory, JSON.stringify(record));
  const verified = { output, app: record.app, digest: hash("sha256", readFileSync(inventory)),
    edit: hash("sha256", markdown) };
  return { plan, verified, record, markdown, inventory };
}

test("evidence names both revisions, the sealed inventory and the exact offline file separately", (t) => {
  const { plan, verified, markdown, inventory } = fixture(t);
  const before = readFileSync(inventory);
  const hashes = retain(plan, verified, markdown);
  const read = (name) => readFileSync(join(plan.evidence, name));
  assert.deepEqual(readFileSync(inventory), before);
  assert.deepEqual(readdirSync(plan.output).sort(), ["Chirality.html", "inventory.json", "web"]);
  const binding = read("binding.json");
  assert.deepEqual(JSON.parse(binding), {
    schema: "chirality-project-build/v1", project: plan.project, app: selection.app,
    t3: selection.t3, library: selection.library, builder: plan.builder,
    inventorySha256: hash("sha256", before),
    offline: { path: "Chirality.html", sha256: hash("sha256", "<html>Offline</html>") },
  });
  assert.equal(hashes.bindingSha256, hash("sha256", binding));
  assert.equal(read("inventory.sha256").toString(), hashes.inventorySha256 + "\n");
  assert.deepEqual(read("edited.md"), markdown);
  assert.throws(() => retain(plan, verified, markdown), /EEXIST/);
  assert.deepEqual(read("binding.json"), binding);
});

test("a check copy, changed edit, unrelated inventory or replaced standalone cannot earn evidence", (t) => {
  const { plan, verified, record, markdown, inventory } = fixture(t);
  const save = (changes) => retain(plan, { ...verified, ...changes }, markdown);
  assert.throws(() => save({ output: null }), /retained build/);
  assert.throws(() => save({ output: plan.output + "-other" }), /retained build/);
  assert.throws(() => save({ edit: hash("sha256", "Another edit") }), /Markdown changed/);
  assert.throws(() => save({ digest: "0".repeat(64) }), /Inventory changed/);
  for (const change of [
    { app: "b".repeat(40) }, { library: { ...record.library, tag: "other" } },
    { upstream: { ...record.upstream, version: "0.0.1" } },
  ]) {
    const wrong = JSON.stringify({ ...record, ...change });
    writeFileSync(inventory, wrong);
    assert.throws(() => save({ digest: hash("sha256", wrong) }));
  }
  writeFileSync(inventory, JSON.stringify(record));
  writeFileSync(join(plan.output, "Chirality.html"), "same name, different bytes");
  assert.throws(() => save(), /standalone file/);
  assert(!existsSync(plan.evidence));
});

test("the selected App export and driver stay tied to the clean pinned sources",
  { skip: !process.env.APP_SOURCE && "Set APP_SOURCE for the Git export comparison" }, (t) => {
    const source = process.env.APP_SOURCE;
    const folder = scratch(t);
    const app = join(folder, "app");
    const tar = join(folder, "app.tar");
    mkdirSync(app);
    execFileSync("git", ["--no-replace-objects", "-C", source, "archive", "--output=" + tar, selection.app]);
    execFileSync("tar", ["-xf", tar], { cwd: app });
    const compare = () => appRevision(app, source);
    assert.equal(compare(), selection.app);
    const path = join(app, "tools/frontend.mjs");
    const original = readFileSync(path, "utf8");
    const script = driver(original, join(folder, "edition"));
    execFileSync(process.execPath, ["--check", "--input-type=module"], { input: script });
    for (const step of ["compose(web)", "addNavigationCheck(web)", "checkWebTypes(web, env)",
      "verify-built-boot.ts", "workflow-restart", "frontend-restore", "checkPair(root, result)",
      "const verified = verify(result, upstream.version, expected)"]) {
      assert(script.includes(step), step);
    }
    assert.throws(() => driver(original.replace("patchHost(source,", "other(source,"), folder));
    mkdirSync(join(app, "dist"));
    writeFileSync(join(app, "dist/project-frontend.mjs"), script);
    assert.equal(appRevision(app, source, true), selection.app);
    writeFileSync(path, original + "\n");
    assert.throws(() => appRevision(app, source, true), /Changed App source/);
    writeFileSync(path, original);
    writeFileSync(join(app, "other.mjs"), "unexpected");
    assert.throws(compare, /Unexpected App source/);
  });
