import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { hash } from "node:crypto";
import {
  lstatSync, mkdirSync, readdirSync, readFileSync, realpathSync, writeFileSync,
} from "node:fs";
import { basename, dirname, isAbsolute, join, relative, sep } from "node:path";
import selection from "./selection.json" with { type: "json" };

const git = (cwd, ...args) => execFileSync("git", ["--no-replace-objects", ...args], {
  cwd, env: { PATH: process.env.PATH, GIT_OPTIONAL_LOCKS: "0" }, maxBuffer: 8 * 1024 * 1024,
});

export function cleanProject(project) {
  const revision = git(project, "rev-parse", "--verify", "HEAD^{commit}").toString().trim();
  assert.match(revision, /^[0-9a-f]{40}$/);
  assert.equal(git(project, "rev-parse", "--show-prefix").toString().trim(), "",
    "Run the retained recipe from the Project checkout");
  assert(!git(project, "status", "--porcelain", "--untracked-files=all").length,
    "A retained build needs a clean Project checkout");
  return revision;
}

export function snapshotEdition(project, revision, work) {
  const folder = join(work, "edition");
  mkdirSync(folder);
  for (const name of ["selection.json", "trial.mjs", "retained.mjs", "offline.mjs"]) {
    const bytes = git(project, "show", revision + ":edition/" + name);
    assert(bytes.equals(readFileSync(join(project, "edition", name))), "Project input changed: " + name);
    writeFileSync(join(folder, name), bytes, { flag: "wx" });
  }
  return folder;
}

export function appRevision(root, repository, generated = false) {
  const commit = git(repository, "rev-parse", "--verify", selection.app + "^{commit}").toString().trim();
  assert.equal(commit, selection.app, "Expected the selected App commit");
  const tree = new Map();
  for (const row of git(repository, "ls-tree", "-rz", commit).toString().split("\0")) {
    if (!row) continue;
    const entry = /^(100644|100755) blob ([a-f0-9]{40})\t(.+)$/.exec(row);
    assert(entry, "Expected only tracked App files");
    tree.set(entry[3], { executable: entry[1] === "100755", id: entry[2] });
  }
  function compare(folder) {
    for (const name of readdirSync(join(root, folder))) {
      const path = join(folder, name);
      const file = join(root, path);
      const info = lstatSync(file);
      if (generated && (path === "node_modules" || path === "dist") && info.isDirectory()) continue;
      if (info.isDirectory()) {
        compare(path);
        continue;
      }
      assert(info.isFile() && info.nlink === 1, "Unexpected link or special App file: " + path);
      if (generated && path === "frontend/desk/catalog.json") continue;
      const entry = tree.get(path);
      assert(entry, "Unexpected App source: " + path);
      const bytes = readFileSync(file);
      const blob = Buffer.concat([Buffer.from("blob " + bytes.length + "\0"), bytes]);
      assert.equal(hash("sha1", blob), entry.id, "Changed App source: " + path);
      assert.equal(Boolean(info.mode & 0o100), entry.executable, "Changed App mode: " + path);
      tree.delete(path);
    }
  }
  compare("");
  assert(!tree.size, "Missing App source: " + tree.keys().next().value);
  return commit;
}

export function destinations(args, sources) {
  if (!args.length) return null;
  const [flag, output, evidence, builder] = args;
  assert(flag === "--retain" && args.length === 4 && builder.trim() && !/[\r\n]/.test(builder),
    "Use --retain OUTPUT EVIDENCE BUILDER or no arguments for a disposable trial");
  const roots = sources.map((path) => realpathSync(path));
  const fresh = (path) => {
    assert(isAbsolute(path) && !path.split(sep).includes(".."), "Use absolute output paths");
    const target = join(realpathSync(dirname(path)), basename(path));
    assert(!lstatSync(target, { throwIfNoEntry: false }), "Destination already exists: " + path);
    for (const root of roots) {
      assert(relative(root, target).startsWith(".." + sep), "Build outside source trees: " + path);
    }
    for (let dir = dirname(target); dir !== dirname(dir); dir = dirname(dir)) {
      assert(!dir.toLowerCase().endsWith(".app"), "Build outside application bundles: " + path);
      assert(!lstatSync(join(dir, "inventory.json"), { throwIfNoEntry: false }),
        "Build outside existing inventories: " + path);
    }
    return target;
  };
  const pair = fresh(output);
  const records = fresh(evidence);
  assert.notEqual(pair, records, "Use separate build and evidence directories");
  return { output: pair, evidence: records, builder };
}

export function retain(plan, verified, markdown) {
  const { output, evidence, project, builder } = plan;
  assert.match(project, /^[0-9a-f]{40}$/);
  assert.equal(verified.output, output, "Expected this retained build");
  assert.equal(verified.edit, hash("sha256", markdown), "The saved Markdown changed");
  const inventory = readFileSync(join(output, "inventory.json"));
  const inventorySha256 = hash("sha256", inventory);
  assert.equal(inventorySha256, verified.digest, "Inventory changed after verification");
  const { app, library, upstream, files } = JSON.parse(inventory);
  assert.equal(app, selection.app, "Wrong App revision in inventory");
  assert.equal(verified.app, app);
  assert.deepEqual({ tag: library.tag, commit: library.commit }, selection.library);
  const { version, commit, pnpmLock } = upstream;
  assert.deepEqual({ version, commit, pnpmLock }, selection.t3);
  const path = "Chirality.html";
  const sha256 = hash("sha256", readFileSync(join(output, path)));
  assert.equal(files[path], sha256, "Different standalone file in inventory");
  const binding = {
    schema: "chirality-project-build/v1", project, app, t3: selection.t3, library: selection.library,
    builder, inventorySha256, offline: { path, sha256 },
  };
  const bytes = Buffer.from(JSON.stringify(binding, null, 2) + "\n");
  mkdirSync(evidence, { mode: 0o700 });
  const save = (name, data) => writeFileSync(join(evidence, name), data, { mode: 0o400, flag: "wx" });
  save("edited.md", markdown);
  save("inventory.sha256", inventorySha256 + "\n");
  save("binding.json", bytes);
  return { inventorySha256, bindingSha256: hash("sha256", bytes) };
}
