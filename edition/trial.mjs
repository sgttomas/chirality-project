import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { hash } from "node:crypto";
import {
  mkdirSync, mkdtempSync, readFileSync, renameSync, rmSync, symlinkSync, writeFileSync,
} from "node:fs";
import { homedir } from "node:os";
import { delimiter, dirname, isAbsolute, join } from "node:path";
import selection from "./selection.json" with { type: "json" };

const read = (path) => readFileSync(path, "utf8");
const json = (path) => JSON.parse(read(path));
const digest = (path) => hash("sha256", readFileSync(path));

function replaceOnce(text, anchor, replacement) {
  assert.equal(text.split(anchor).length, 2, `Expected one location for ${anchor}`);
  return text.replace(anchor, () => replacement);
}

export function compose(web, { guideSha256, example } = selection) {
  const path = join(web, "src/chirality/discoveryText.ts");
  const original = read(path);
  assert.equal(hash("sha256", original), guideSha256, "Engineering guide changed");
  assert(example.trim() && !/[`\\$\r\n]/.test(example), "Use plain example text");
  const hint = "gt`Start an engineering project`,\n      gt`";
  writeFileSync(path, replaceOnce(original, hint, hint + example + " "));
}

export function checkPair(app, result) {
  const { files } = json(join(result, "inventory.json"));
  const scripts = Object.keys(files).filter((file) => file.startsWith("web/") && file.endsWith(".js"));
  assert(scripts.some((file) => read(join(result, file)).includes(selection.example)),
    "Example absent from compiled web assets");
  const offline = join(result, "Chirality.html");
  assert(!read(offline).includes(selection.example), "Example leaked into the standalone file");
  assert(readFileSync(offline).equals(readFileSync(join(app, "dist/Chirality.html"))),
    "Standalone file differs from App's direct build");
  for (const file of ["LICENSE.md", "THIRD_PARTY_NOTICES.md"]) {
    assert.equal(files[file], digest(join(app, file)));
  }
  assert.equal(files["web/chirality.svg"], digest(join(app, "frontend/artwork/chirality.svg")));
  assert.equal(read(join(result, "LIBRARY-LICENSE.md")), json(join(app, "frontend/desk/catalog.json")).notice);
  console.log("Web example and notices checked. Testing staged Chirality.html", digest(offline));
  renameSync(join(app, "dist"), join(app, "direct"));
  symlinkSync(result, join(app, "dist"), "dir");
  execFileSync(process.execPath, ["tests/offline.mjs"], { cwd: app, stdio: "inherit" });
}

function driver(source) {
  const patch = "const web = patchHost(source, process.env.LIBRARY_SOURCE);";
  const verify = "const verified = verify(result, upstream.version, expected);";
  source = replaceOnce(source, patch, patch + "\n  compose(web);");
  source = replaceOnce(source, 'const revisionId = app ?? git("rev-parse", "HEAD");',
    `assert(check);\n  const revisionId = "${selection.app}";`);
  source = replaceOnce(source, verify, "checkPair(root, result);\n  " + verify);
  return `import { compose, checkPair } from ${JSON.stringify(import.meta.url)};\n` + source;
}

function trial(work) {
  const { APP_SOURCE, LIBRARY_SOURCE, T3_SOURCE, CHROME } = process.env;
  for (const [name, path] of Object.entries({ APP_SOURCE, LIBRARY_SOURCE, T3_SOURCE, CHROME })) {
    assert(path && isAbsolute(path), `Set ${name} to an absolute path`);
  }
  const app = join(work, "app");
  mkdirSync(app);
  const env = {
    HOME: work, TMPDIR: work, CI: "true", LIBRARY_SOURCE, T3_SOURCE, CHROME,
    PATH: dirname(process.execPath) + delimiter + process.env.PATH,
  };
  const run = (tool, ...args) => execFileSync(tool, args, { cwd: app, env, stdio: "inherit" });
  const archive = join(work, "app.tar");
  assert.match(selection.app, /^[a-f0-9]{40}$/);
  run("git", "--no-replace-objects", "-C", APP_SOURCE, "archive", "--output=" + archive, selection.app);
  run("tar", "-xf", archive);
  const { version, commit, pnpmLock } = json(join(app, "frontend/upstream.json"));
  const library = json(join(app, "methods/library.json"));
  assert.deepEqual({ version, commit, pnpmLock }, selection.t3);
  assert.deepEqual({ tag: library.tag, commit: library.commit }, selection.library);
  const lock = join(app, "package-lock.json");
  const guide = join(app, "frontend/desk/discoveryText.ts");
  assert.equal(digest(lock), selection.npmLock);
  assert.equal(digest(guide), selection.guideSha256);
  const script = driver(read(join(app, "tools/frontend.mjs")));
  console.log("Disposable trial", selection);
  run("npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund");
  run("npm", "run", "direct");
  writeFileSync(join(app, "tools/project-trial.mjs"), script, { flag: "wx" });
  run(process.execPath, "tools/project-trial.mjs", "--check", "--full");
  assert.equal(digest(lock), selection.npmLock);
  assert.equal(digest(guide), selection.guideSha256);
}

if (import.meta.main) {
  assert.equal(process.argv.length, 2, "This trial takes no output path");
  const work = mkdtempSync(join(homedir(), ".cache", "project-trial-"));
  try {
    trial(work);
  } finally {
    rmSync(work, { recursive: true, force: true, maxRetries: 2 });
  }
}
