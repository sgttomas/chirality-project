import assert from "node:assert/strict";
import { hash } from "node:crypto";
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import selection from "../../edition/selection.json" with { type: "json" };
import { compose } from "../../edition/trial.mjs";

const guide = [
  "[gt`Other guide`, gt`Original hint`, []],",
  "[gt`Start an engineering project`,",
  "      gt`Original hint`,",
  '      [["first", gt`First choice`], ["second", gt`Second choice`]]],',
].join("\n");

function assemble(t, source, expected = guide) {
  const web = mkdtempSync(join(tmpdir(), "trial-web-"));
  t.after(() => rmSync(web, { recursive: true }));
  const folder = join(web, "src/chirality");
  mkdirSync(folder, { recursive: true });
  const file = join(folder, "discoveryText.ts");
  writeFileSync(file, source);
  return {
    run: () => compose(web, { ...selection, guideSha256: hash("sha256", expected) }),
    read: () => readFileSync(file, "utf8"),
  };
}

test("only the engineering hint gains the sample and only on a fresh export", (t) => {
  const copy = assemble(t, guide);
  copy.run();
  const expected = guide.replace("      gt`Original hint", "      gt`" + selection.example + " Original hint");
  assert.equal(copy.read(), expected);
  assert.throws(copy.run, /Engineering guide changed/);
  assert.equal(copy.read(), expected);
});

test("the same heading with a changed choice stops composition before writing", (t) => {
  const changed = guide.replace('"second"', '"first"');
  const copy = assemble(t, changed);
  assert.throws(copy.run, /Engineering guide changed/);
  assert.equal(copy.read(), changed);
});

test("even a newly selected source needs one unambiguous engineering hint", (t) => {
  for (const source of [guide.replace("engineering", "different"), guide + guide]) {
    const copy = assemble(t, source, source);
    assert.throws(copy.run, /Expected one location/);
    assert.equal(copy.read(), source);
  }
});
