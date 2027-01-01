import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { hash } from "node:crypto";
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { isBuiltin } from "node:module";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { SourceTextModule } from "node:vm";

const inputs = new Set(process.argv.slice(2).map((file) => resolve(file)));
assert(inputs.has(resolve("edition/trial.mjs")), "Missing Project trial entry point");
assert(inputs.has(resolve("edition/selection.json")), "Missing App selection");
for (const file of inputs) {
  const source = readFileSync(file, "utf8");
  if (file.endsWith(".md")) continue;
  if (file.endsWith(".json")) {
    JSON.parse(source);
    continue;
  }
  assert(file.endsWith(".mjs"), `No native check for ${file}`);
  const module = new SourceTextModule(source, { identifier: file });
  for (const { specifier } of module.moduleRequests) {
    if (isBuiltin(specifier)) continue;
    assert(specifier.startsWith("./") || specifier.startsWith("../"),
      `Unregistered edition input ${specifier}`);
    const target = fileURLToPath(new URL(specifier, pathToFileURL(file)));
    assert(inputs.has(target), `Import outside the edition: ${specifier}`);
  }
}

const selection = JSON.parse(readFileSync("edition/selection.json", "utf8"));
assert.match(selection.app, /^[0-9a-f]{40}$/);
if (process.env.APP_SOURCE) {
  const fileAtPin = (path) => execFileSync("git", [
    "--no-replace-objects", "-C", process.env.APP_SOURCE, "show", selection.app + ":" + path,
  ], { maxBuffer: 8 * 1024 * 1024 });
  const { version, commit, pnpmLock } = JSON.parse(fileAtPin("frontend/upstream.json"));
  const library = JSON.parse(fileAtPin("methods/library.json"));
  assert.deepEqual(selection.t3, { version, commit, pnpmLock });
  assert.deepEqual(selection.library, { tag: library.tag, commit: library.commit });
  assert.equal(hash("sha256", fileAtPin("package-lock.json")), selection.npmLock, "App lock changed");
  const original = fileAtPin("frontend/desk/discoveryText.ts").toString("utf8");
  const { compose } = await import("../edition/trial.mjs");
  const web = mkdtempSync(join(tmpdir(), "project-guide-"));
  try {
    mkdirSync(join(web, "src/chirality"), { recursive: true });
    const guide = join(web, "src/chirality/discoveryText.ts");
    writeFileSync(guide, original);
    compose(web);
    const changed = readFileSync(guide, "utf8");
    const hint = "From source material to work that can be assigned.";
    assert(original.includes(hint) && !original.includes(selection.example));
    assert(changed === original.replace(hint, () => selection.example + " " + hint),
      "Expected just the Project sample before the engineering hint");
    console.log("Exercised guide composition and matched locks and upstream selections at", selection.app);
  } finally {
    rmSync(web, { recursive: true, force: true });
  }
} else {
  console.log("App source comparison skipped. Set APP_SOURCE to an App Git repository.");
}
