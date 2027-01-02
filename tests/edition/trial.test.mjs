import assert from "node:assert/strict";
import { hash } from "node:crypto";
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { pathToFileURL } from "node:url";
import selection from "../../edition/selection.json" with { type: "json" };
import { checkPair, compose } from "../../edition/trial.mjs";

const guide = [
  "export function discoveryText(gt) {",
  "  const starts = [], subjects = [];",
  "  const paths = [",
  "[gt`Other guide`, gt`Original hint`, []],",
  "[gt`Start an engineering project`,",
  "      gt`Original hint`,",
  '      [["prepare-sources-and-dbm", gt`First choice`], ["second", gt`Second choice`]]],',
  "  ];",
  "  return { starts, subjects, paths, closestMatches: gt`Other` };",
  "}",
].join("\n");

function assemble(t, source, expected = guide) {
  const web = mkdtempSync(join(tmpdir(), "trial-web-"));
  t.after(() => rmSync(web, { recursive: true }));
  const folder = join(web, "src/chirality");
  mkdirSync(folder, { recursive: true });
  const file = join(folder, "discoveryText.ts");
  writeFileSync(file, source);
  return {
    run: (changes) => compose(web, { ...selection, ...changes, guideSha256: hash("sha256", expected) }),
    paths: async () => (await import(pathToFileURL(file))).discoveryText((parts) => parts.join("")).paths,
    read: () => readFileSync(file, "utf8"),
  };
}

test("start, resume and the fictional bid appear separately with the original choices", async (t) => {
  const copy = assemble(t, guide);
  copy.run();
  const choices = [["prepare-sources-and-dbm", "First choice"], ["second", "Second choice"]];
  const paths = await copy.paths();
  assert.deepEqual(paths, [
    ["Other guide", "Original hint", []],
    ["Start an engineering project", selection.start + " Original hint", choices],
    ["Resume an engineering project", selection.resume, choices],
    ["Try the Two gauges bid", selection.bid + " " + selection.example, choices],
  ]);
  assert.match(selection.start, /profile.*brief.*chat.*request/i);
  assert.match(selection.resume, /decision.*date.*revisions.*chat.*save/i);
  for (const file of ["Organisation.md", "Initiation.md", "New project/AGENTS.md", "README.md", "Start.md"]) {
    assert(paths.some(([, hint]) => hint.includes(file)), file);
  }
  for (const [, hint] of paths.slice(1, 3)) assert.doesNotMatch(hint, /Inlet|Outlet|75 USD/);
  assert.match(selection.example, /Inlet.*8 hours at 75 USD.*Outlet/);
});

test("a fresh copy can still exercise the earlier drawing sample exactly once", async (t) => {
  const copy = assemble(t, guide);
  copy.run({ start: selection.sample });
  assert.equal((await copy.paths())[1][1], selection.sample + " Original hint");
  const changed = copy.read();
  assert.throws(copy.run, /Engineering guide changed/);
  assert.equal(copy.read(), changed);
});

test("the same heading with a changed choice stops composition before writing", (t) => {
  const changed = guide.replace('"second"', '"prepare-sources-and-dbm"');
  const copy = assemble(t, changed);
  assert.throws(copy.run, /Engineering guide changed/);
  assert.equal(copy.read(), changed);
});

test("even a newly selected source needs one engineering hint and one insertion point", (t) => {
  for (const source of [
    guide.replace("engineering", "different"), guide + guide, guide.replace("return", "yield"),
    guide.replace("prepare-sources-and-dbm", "another-skill"),
    guide.replace("[]],", '[["prepare-sources-and-dbm", gt`Unrelated`]]],'),
  ]) {
    const copy = assemble(t, source, source);
    assert.throws(copy.run, /Expected one/);
    assert.equal(copy.read(), source);
  }
});

test("missing text, template expressions and duplicate path titles leave the export untouched", (t) => {
  const copy = assemble(t, guide);
  for (const changes of [{ start: "" }, { example: "a`b" }, { resume: "${unknown}" },
    { bid: "two\nlines" }, { resumeTitle: selection.bidTitle }, { bidTitle: "Other guide" }]) {
    assert.throws(() => copy.run(changes), /plain guide text|distinct titles/);
    assert.equal(copy.read(), guide);
  }
});

test("isolated text in another chunk cannot stand in for the Skills page or leak offline", (t) => {
  const result = mkdtempSync(join(tmpdir(), "trial-pair-"));
  t.after(() => rmSync(result, { recursive: true }));
  mkdirSync(join(result, "web/.vite"), { recursive: true });
  const text = [selection.start, selection.resumeTitle, selection.resume, selection.bidTitle,
    selection.bid, selection.example].join(" ");
  writeFileSync(join(result, "inventory.json"), JSON.stringify({ files: { "web/other.js": "unused" } }));
  writeFileSync(join(result, "web/.vite/manifest.json"), JSON.stringify({
    "src/chirality/SkillPage.tsx": { file: "page.js", imports: ["desk"] },
    desk: { file: "desk.js" },
  }));
  writeFileSync(join(result, "web/other.js"), text);
  writeFileSync(join(result, "web/page.js"), "");
  writeFileSync(join(result, "web/desk.js"), text.replace(selection.resume, ""));
  assert.throws(() => checkPair(result, result), /missing from the compiled Skills page/);
  writeFileSync(join(result, "web/desk.js"), text);
  writeFileSync(join(result, "Chirality.html"), selection.resumeTitle);
  assert.throws(() => checkPair(result, result), /leaked into the standalone file/);
});
