// Propose the next source selection on stdout. Never edit a working build or its pins.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { hash } from "node:crypto";
import selection from "./selection.json" with { type: "json" };

const revision = /^[a-f0-9]{40}$/;
const digest = /^[a-f0-9]{64}$/;
const git = (...args) => execFileSync("git",
  ["--no-replace-objects", "-C", process.env.APP_SOURCE, ...args], { maxBuffer: 16 * 1024 * 1024 });

export function propose(app) {
  assert(process.env.APP_SOURCE, "Set APP_SOURCE to an App Git repository");
  assert.match(app ?? "", revision, "Select a full App commit");
  assert.equal(git("cat-file", "-t", app).toString().trim(), "commit", "Select a commit");
  const read = (path) => git("show", app + ":" + path);
  const { version, commit, pnpmLock, bundleId } = JSON.parse(read("frontend/upstream.json"));
  const library = JSON.parse(read("methods/library.json"));
  assert.match(commit, revision);
  assert.match(pnpmLock, digest);
  assert.match(library.commit, revision);
  assert.match(version, /^\d+\.\d+\.\d+$/);
  assert.match(library.tag, /^library-v\d+\.\d+\.\d+$/);
  assert(bundleId, "Missing desktop identity");
  const proposed = {
    ...selection, app, npmLock: hash("sha256", read("package-lock.json")),
    t3: { version, commit, pnpmLock }, library: { tag: library.tag, commit: library.commit },
    guideSha256: hash("sha256", read("frontend/desk/discoveryText.ts")),
  };
  const prior = JSON.parse(git("show", selection.app + ":frontend/upstream.json"));
  const changed = git("diff", "--no-ext-diff", "--name-status", selection.app, app, "--").toString();
  return { proposed, changed, priorBundle: prior.bundleId, bundleId };
}

if (import.meta.main) {
  assert.equal(process.argv.length, 3, "Pass one full App commit");
  const { proposed, changed, priorBundle, bundleId } = propose(process.argv[2]);
  console.error("App", selection.app, "→", proposed.app);
  console.error("Desktop", priorBundle, selection.t3, "→", bundleId, proposed.t3);
  console.error("Library", selection.library, "→", proposed.library);
  console.error(changed || "No App file changes.");
  if (selection.t3.version !== proposed.t3.version || priorBundle !== bundleId) {
    console.error("A changed desktop requires a separate matching installation.");
  }
  console.error("Proposal only. Review the source diff, locks, rights and task coverage before rebuilding.");
  process.stdout.write(JSON.stringify(proposed, null, 2) + "\n");
}
