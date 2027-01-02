import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import { hash } from "node:crypto";
import {
  chmodSync, mkdirSync, mkdtempSync, readFileSync, realpathSync, rmSync, writeFileSync,
} from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { pathToFileURL } from "node:url";
import { appRevision, retain } from "../../edition/retained.mjs";
import selection from "../../edition/selection.json" with { type: "json" };
import { checkBinding } from "../../tools/verify/project.mjs";

const project = execFileSync("git", ["rev-parse", "HEAD"], { encoding: "utf8" }).trim();
const builder = "Local test";
const sha = (bytes) => hash("sha256", bytes);

test("independent selections and both digests must agree, even with a valid replacement hash", () => {
  const offline = Buffer.from("<html>Check</html>");
  const expected = { project, app: selection.app, builder, inventory: sha("pair") };
  const record = {
    schema: "chirality-project-build/v1", project, app: selection.app, builder,
    t3: selection.t3, library: selection.library, inventorySha256: expected.inventory,
    offline: { path: "Chirality.html", sha256: sha(offline) },
  };
  const original = Buffer.from(JSON.stringify(record));
  const pins = { ...expected, binding: sha(original) };
  checkBinding(original, pins, offline);
  for (const field of Object.keys(pins)) {
    assert.throws(() => checkBinding(original, { ...pins, [field]: undefined }, offline));
  }
  for (const change of [
    { schema: "future" }, { project: "1".repeat(40) }, { app: "2".repeat(40) },
    { builder: "Other" }, { inventorySha256: sha("different") },
    { t3: { ...record.t3, version: "0.1.19" } },
    { library: { ...record.library, tag: "other" } },
    { offline: { ...record.offline, path: "other.html" } },
    { offline: { ...record.offline, sha256: sha("unrelated") } },
  ]) {
    const replacement = Buffer.from(JSON.stringify({ ...record, ...change }));
    assert.throws(() => checkBinding(replacement, pins, offline), /Binding changed/);
    assert.throws(() => checkBinding(replacement, { ...pins, binding: sha(replacement) }, offline),
      /disagrees/);
  }
  assert.throws(() => checkBinding(original, pins, Buffer.from("other")), /disagrees/);
});

const { APP_SOURCE, APP_VERIFIER } = process.env;
test("operator command uses the selected App verifier, reads both outputs and leaves the desktop alone",
  { skip: !(APP_SOURCE && APP_VERIFIER) && "Set APP_SOURCE and APP_VERIFIER for App integration" },
  async (t) => {
    const trusted = realpathSync(APP_VERIFIER);
    appRevision(trusted, APP_SOURCE, true);
    const { stage, removeDisposable } = await import(pathToFileURL(join(trusted, "tools/verify.mjs")));
    const root = mkdtempSync(join(realpathSync(tmpdir()), "selection-"));
    const output = join(root, "check");
    const evidence = join(root, "evidence");
    const web = join(root, "source");
    t.after(() => removeDisposable(root));
    mkdirSync(join(web, ".vite"), { recursive: true });
    const manifest = {
      "index.html": { isEntry: true, file: "boot.js", dynamicImports: ["src/main.tsx"] },
      "src/main.tsx": { file: "main.js", dynamicImports: ["src/chirality/SkillPage.tsx"] },
      "src/chirality/SkillPage.tsx": { file: "skills.js" },
    };
    for (const [name, content] of Object.entries({
      "index.html": '<script src="/boot.js"></script>',
      "boot.js": 'throw Error("Never load main.js")',
      "main.js": "const entry={APP_VERSION:`" + selection.t3.version + "`}",
      "skills.js": 'throw Error("Never import the candidate")',
      "third-party-licenses.json": "[]", "chirality.svg": "<svg/>",
      ".vite/manifest.json": JSON.stringify(manifest),
    })) writeFileSync(join(web, name), content);
    const digest = stage(output, web, selection.app, "<html>Standalone</html>", "Notice");
    const saved = Buffer.from("Offline exercise");
    const { bindingSha256 } = retain({ output, evidence, project, builder },
      { output, app: selection.app, digest, edit: sha(saved) }, saved);
    const pins = { project, app: selection.app, inventory: digest, binding: bindingSha256, builder };
    function run(changes = {}, desktop, candidate = output) {
      const inputs = Object.entries({ ...pins, ...changes }).flatMap(([key, value]) =>
        value === undefined ? [] : ["--" + key, value]);
      const result = spawnSync(process.execPath, ["tools/verify/project.mjs", candidate, evidence,
        ...inputs, ...(desktop ? ["--desktop", desktop] : ["--files"])], { encoding: "utf8" });
      assert.equal(result.signal, null);
      return result;
    }
    function reject(change, reason, desktop) {
      const r = run(change, desktop);
      assert.equal(r.status, 1, r.stdout + r.stderr);
      assert.match(r.stderr, reason);
      assert.equal(r.stdout, "");
    }
    const clean = run();
    assert.equal(clean.status, 0, clean.stderr);
    assert.match(clean.stdout, /Files only.*Do not select/);
    reject({ inventory: undefined }, /independent inventory/);
    reject({ binding: undefined }, /independent binding/);
    reject({ app: "0".repeat(40) }, /Different selected App/);
    reject({ project: "0".repeat(40) }, /binding disagrees/);
    const tree = execFileSync("git", ["rev-parse", "HEAD^{tree}"], { encoding: "utf8" }).trim();
    const bindingFile = join(evidence, "binding.json");
    const originalBinding = readFileSync(bindingFile);
    const changed = JSON.stringify({ ...JSON.parse(originalBinding), project: tree });
    chmodSync(bindingFile, 0o600);
    writeFileSync(bindingFile, changed);
    reject({ project: tree, binding: sha(changed) }, /Select a Project commit/);
    writeFileSync(bindingFile, originalBinding);
    chmodSync(bindingFile, 0o400);
    for (const [path, reason] of [
      [join(output, "web/skills.js"), /Inventory mismatch/],
      [join(output, "Chirality.html"), /binding disagrees/],
      [join(output, "inventory.json"), /Inventory changed/],
      [join(evidence, "binding.json"), /Binding changed/],
      [join(evidence, "inventory.sha256"), /Retained inventory digest/],
    ]) {
      const original = readFileSync(path);
      const replace = (bytes) => {
        chmodSync(path, 0o600);
        writeFileSync(path, bytes);
        chmodSync(path, 0o400);
      };
      replace(Buffer.concat([original, Buffer.from(" ")]));
      reject({}, reason);
      replace(original);
    }
    const desktop = join(root, "Sample.app");
    if (process.platform === "darwin") {
      const contents = join(desktop, "Contents");
      mkdirSync(contents, { recursive: true });
      const bundle = (id, version) => writeFileSync(join(contents, "Info.plist"),
        '<?xml version="1.0" encoding="UTF-8"?><plist version="1.0"><dict>' +
        "<key>CFBundleIdentifier</key><string>" + id + "</string>" +
        "<key>CFBundleShortVersionString</key><string>" + version + "</string></dict></plist>");
      const version = selection.t3.version;
      bundle("other", version);
      reject({}, /Different desktop application/, desktop);
      bundle("com.t3tools.t3code", "0.0.1");
      reject({}, /Desktop changed/, desktop);
      bundle("com.t3tools.t3code", version);
      const matching = run({}, desktop + "/");
      assert.equal(matching.status, 0, matching.stderr);
      assert.match(matching.stdout, /No frontend was loaded or selected/);
      const nested = join(contents, "check");
      try {
        assert.equal(stage(nested, web, selection.app, "<html>Standalone</html>", "Notice"), digest);
        const refused = run({}, desktop, nested);
        assert.equal(refused.status, 1);
        assert.match(refused.stderr, /outside the build/);
      } finally {
        removeDisposable(contents);
      }
    } else {
      reject({}, /requires macOS/, desktop);
    }
    rmSync(join(evidence, "binding.json"));
    reject({}, /binding.json/);
  });
