import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { checkEdit, checkOffline, offlineDriver } from "../../edition/offline.mjs";
import selection from "../../edition/selection.json" with { type: "json" };

test("compare the complete saved Markdown including ancestry, local name and final byte", () => {
  const header = "description: Trial\nmetadata:\n  chirality-status: local-draft\n";
  const expected = '---\nname: "project-handover"\n' + header +
    "---\n# Check the handover\n\nWhich drawing revision did the next team receive?";
  checkEdit(Buffer.from(expected), header);
  for (const altered of [expected + "\n", expected.slice(0, -1), expected.replace("draft", "copy"),
    expected.replace("project-handover", "project-setup"), expected.replace("drawing", "other")]) {
    assert.throws(() => checkEdit(Buffer.from(altered), header), /intended copy/);
  }
});

test("a different HTML file at the expected name fails before launching a browser", (t) => {
  const app = mkdtempSync(join(tmpdir(), "project-offline-"));
  t.after(() => rmSync(app, { recursive: true, force: true }));
  mkdirSync(join(app, "dist"));
  const output = join(app, "pair");
  mkdirSync(output);
  writeFileSync(join(app, "dist/Chirality.html"), "direct");
  writeFileSync(join(output, "Chirality.html"), "other");
  assert.throws(() => checkOffline(app, output), /differs from App's direct build/);
});

test("the selected offline suite opens the exact supplied path and also checks the saved edit",
  { skip: !process.env.APP_SOURCE && "Set APP_SOURCE for the selected browser script" }, () => {
    const original = execFileSync("git", ["--no-replace-objects", "-C", process.env.APP_SOURCE,
      "show", selection.app + ":tests/offline.mjs"], { encoding: "utf8" });
    const file = join(tmpdir(), "test $& folder", "Chirality.html");
    const script = offlineDriver(original, file);
    execFileSync(process.execPath, ["--check", "--input-type=module"], { input: script });
    assert(script.includes("const file = " + JSON.stringify(file) + ";"));
    assert(!script.includes('resolve("dist/Chirality.html")'));
    assert(script.includes("offline: true"));
    assert(script.includes("await page.goto(url)"));
    assert(script.includes("await exerciseMarkdown("));
    assert.equal(script.split("assert.").length, original.split("assert.").length);
    assert.throws(() => offlineDriver(original.replace("dist/Chirality.html", "other"), file),
      /Review App's offline test/);
    assert.throws(() => offlineDriver(original + original, file), /Review App's offline test/);
  });
