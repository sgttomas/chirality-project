import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { hash } from "node:crypto";
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import selection from "../../edition/selection.json" with { type: "json" };
import { propose } from "../../edition/update.mjs";

test("re-derive upstream references while keeping the Project choices and current selection intact",
  { skip: !process.env.APP_SOURCE && "Set APP_SOURCE to compare upstream inputs" }, (t) => {
    const before = readFileSync("edition/selection.json");
    const current = propose(selection.app);
    assert.deepEqual(current.proposed, selection);
    assert.equal(current.changed, "");
    assert.throws(() => propose("HEAD"), /full App commit/);
    const root = mkdtempSync(join(tmpdir(), "update-"));
    t.after(() => rmSync(root, { recursive: true, force: true }));
    const git = (...args) => execFileSync("git", ["-C", root, ...args], { encoding: "utf8" }).trim();
    git("init", "--quiet");
    git("fetch", "--quiet", "--no-tags", "--depth=1", process.env.APP_SOURCE, selection.app);
    git("checkout", "--quiet", "--detach", selection.app);
    const set = (path, value) => writeFileSync(join(root, path), value);
    set("frontend/upstream.json", JSON.stringify({
      version: "0.2.0", commit: "1".repeat(40), pnpmLock: "2".repeat(64), bundleId: "test",
    }));
    set("methods/library.json", JSON.stringify({ tag: "library-v9.9.9", commit: "3".repeat(40) }));
    set("frontend/desk/discoveryText.ts", "A changed guide");
    set("package-lock.json", "A changed lock");
    git("add", "--update");
    git("-c", "user.name=sgttomas", "-c", "user.email=15331132+sgttomas@users.noreply.github.com",
      "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", "commit", "-qm", "Trial inputs");
    const app = git("rev-parse", "HEAD");
    set("frontend/desk/discoveryText.ts", "Uncommitted edits");
    const result = execFileSync(process.execPath, ["edition/update.mjs", app],
      { env: { ...process.env, APP_SOURCE: root }, stdio: ["ignore", "pipe", "pipe"] });
    assert.deepEqual(JSON.parse(result), {
      ...selection, app, npmLock: hash("sha256", "A changed lock"),
      guideSha256: hash("sha256", "A changed guide"),
      t3: { version: "0.2.0", commit: "1".repeat(40), pnpmLock: "2".repeat(64) },
      library: { tag: "library-v9.9.9", commit: "3".repeat(40) },
    });
    assert.deepEqual(readFileSync("edition/selection.json"), before);
    assert.equal(readFileSync(join(root, "frontend/desk/discoveryText.ts"), "utf8"), "Uncommitted edits");
  });
