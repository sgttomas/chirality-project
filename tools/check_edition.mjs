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
    assert(!file.startsWith(resolve("edition") + "/") || target.startsWith(resolve("edition") + "/"),
      "The build cannot depend on its preselection verifier");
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
  assert.equal(hash("sha256", original), selection.guideSha256, "App guide changed");
  assert(!original.includes(selection.example) && !original.includes(selection.start));
  const { compose, addNavigationCheck } = await import("../edition/trial.mjs");
  const web = mkdtempSync(join(tmpdir(), "project-guide-"));
  try {
    mkdirSync(join(web, "src/chirality"), { recursive: true });
    const guide = join(web, "src/chirality/discoveryText.ts");
    writeFileSync(guide, original);
    const inspect = async (version) => {
      const { discoveryText } = await import(pathToFileURL(guide).href + "?" + version);
      return discoveryText((parts) => parts.join(""));
    };
    const expected = await inspect("app");
    const engineering = expected.paths.find(([title]) => title === "Start an engineering project");
    assert.equal(engineering[1], "From source material to work that can be assigned.");
    assert.deepEqual(engineering[2].map(([id]) => id), [
      "prepare-sources-and-dbm", "project-decomp", "project-setup", "scope-of-work", "dependency-extract",
    ]);
    compose(web);
    engineering[1] = selection.start + " " + engineering[1];
    expected.paths.push(
      ["Resume an engineering project", selection.resume, engineering[2]],
      ["Try the Two gauges bid", selection.bid + " " + selection.example, engineering[2]],
    );
    assert.deepEqual(await inspect("project"), expected, "Unexpected Project guide or Skill choices");
    assert.throws(() => compose(web), /Engineering guide changed/);
    const trial = join(web, "src/chirality/Chirality.browser.test.tsx");
    writeFileSync(trial, fileAtPin("frontend/host/Chirality.browser.test.tsx"));
    addNavigationCheck(web);
    const expanded = readFileSync(trial, "utf8");
    for (const title of [engineering[0], selection.resumeTitle, selection.bidTitle]) {
      assert(expanded.includes(JSON.stringify(title)), "Missing browser exercise for " + title);
    }
    console.log("Matched App guide, five engineering choices, locks and selections at", selection.app);
  } finally {
    rmSync(web, { recursive: true, force: true });
  }
} else {
  console.log("App source comparison skipped. Set APP_SOURCE to an App Git repository.");
}
