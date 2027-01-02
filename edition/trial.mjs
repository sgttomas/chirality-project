import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { hash } from "node:crypto";
import {
  mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync,
} from "node:fs";
import { homedir } from "node:os";
import { delimiter, dirname, isAbsolute, join } from "node:path";
import { pathToFileURL } from "node:url";
import { appRevision, cleanProject, destinations, retain, snapshotEdition } from "./retained.mjs";
import { checkOffline } from "./offline.mjs";
import selection from "./selection.json" with { type: "json" };

const read = (path) => readFileSync(path, "utf8");
const json = (path) => JSON.parse(read(path));
const digest = (path) => hash("sha256", readFileSync(path));

function replaceOnce(text, anchor, replacement) {
  assert.equal(text.split(anchor).length, 2, `Expected one location for ${anchor}`);
  return text.replace(anchor, () => replacement);
}

function guideText({ start, resumeTitle, resume, bidTitle, bid, example }) {
  return [start, resumeTitle, resume, bidTitle, bid, example];
}

export function compose(web, inputs = selection) {
  const { guideSha256, start, resumeTitle, resume, bidTitle, bid, example } = inputs;
  const path = join(web, "src/chirality/discoveryText.ts");
  const original = read(path);
  assert.equal(hash("sha256", original), guideSha256, "Engineering guide changed");
  for (const text of guideText(inputs)) {
    assert(typeof text === "string" && text.trim() && !/[`\\$\r\n]/.test(text), "Use plain guide text");
  }
  assert(resumeTitle !== bidTitle && !original.includes(resumeTitle) && !original.includes(bidTitle),
    "Project paths need distinct titles");
  const hint = "gt`Start an engineering project`,\n      gt`";
  const updated = replaceOnce(original, hint, hint + start + " ");
  assert.equal(original.match(/\[\s*\["prepare-sources-and-dbm",/g)?.length, 1,
    "Expected one path starting with the design basis Skill");
  const end = "  return { starts, subjects, paths,";
  const additions = `  const steps = paths.find(([, , options]) => options[0]?.[0] === "prepare-sources-and-dbm")![2];
  paths.push(
    [gt\`${resumeTitle}\`, gt\`${resume}\`, steps],
    [gt\`${bidTitle}\`, gt\`${bid} ${example}\`, steps],
  );
`;
  writeFileSync(path, replaceOnce(updated, end, additions + end));
}

export function addNavigationCheck(web) {
  // Extend the disposable desk exercise at its existing Project paths visit.
  const file = join(web, "src/chirality/Chirality.browser.test.tsx");
  const next = 'await userEvent.click(button("Make it in a spreadsheet"));';
  const check = `for (const [heading, phrase] of [
      ["Start an engineering project", "team profile"],
      ["Resume an engineering project", "saved revisions"],
      ["Try the Two gauges bid", "8 hours at 75 USD"],
    ] as const) {
      await userEvent.click(button(heading));
      await expect.element(page.getByRole("heading", { name: heading, exact: true })).toBeVisible();
      const sheet = document.querySelector(".path-sheet")!;
      expect(sheet.querySelector(".hint")?.textContent).toContain(phrase);
      expect(Array.from(sheet.querySelectorAll(".result strong"), n => n.textContent)).toEqual([
        "Prepare sources and DBM", "Project decomposition", "Project setup", "Scope of work", "Dependency extract",
      ]);
      expect(readComposerDraftPrompt(destination)).toBe("");
    }
    `;
  writeFileSync(file, replaceOnce(read(file), next, check + next));
}

export function checkPair(app, result) {
  const { files } = json(join(result, "inventory.json"));
  const manifest = json(join(result, "web/.vite/manifest.json"));
  const page = manifest["src/chirality/SkillPage.tsx"];
  const scripts = [page, ...(page.imports ?? []).map((key) => manifest[key])];
  const text = guideText(selection);
  assert(scripts.some(({ file }) => {
    const source = read(join(result, "web", file));
    return text.every((part) => source.includes(part));
  }), "Project guide missing from the compiled Skills page");
  const offline = join(result, "Chirality.html");
  const html = read(offline);
  assert(!text.some((part) => html.includes(part)), "Project guide leaked into the standalone file");
  for (const file of ["LICENSE.md", "THIRD_PARTY_NOTICES.md"]) {
    assert.equal(files[file], digest(join(app, file)));
  }
  assert.equal(files["web/chirality.svg"], digest(join(app, "frontend/artwork/chirality.svg")));
  assert.equal(read(join(result, "LIBRARY-LICENSE.md")), json(join(app, "frontend/desk/catalog.json")).notice);
  console.log("Web guide and notices checked. Testing staged Chirality.html", digest(offline));
  checkOffline(app, result);
}

export function driver(source, edition) {
  const patch = "const web = patchHost(source, process.env.LIBRARY_SOURCE);";
  const verify = "const verified = verify(result, upstream.version, expected);";
  for (const tool of ["assemble", "offline", "verify"]) {
    source = replaceOnce(source, `from "./${tool}.mjs"`, `from "../tools/${tool}.mjs"`);
  }
  const checkout = source.match(/^const git = [\s\S]+?^};$/m)?.[0];
  assert(checkout?.includes('git("status", "--porcelain"') && checkout.includes('git("rev-parse", "HEAD")'),
    "Review App's revision checks before adapting the driver");
  source = replaceOnce(source, checkout,
    "const revision = () => appRevision(root, process.env.APP_SOURCE, true);");
  source = replaceOnce(source, patch, patch + "\n  compose(web);\n  addNavigationCheck(web);");
  source = replaceOnce(source, 'const revisionId = app ?? git("rev-parse", "HEAD");',
    `const revisionId = app ?? "${selection.app}";`);
  source = replaceOnce(source, verify,
    "verify(result, upstream.version, expected);\n  checkPair(root, result);\n  " + verify);
  const summary = source.match(/^  if \(check\) \{[\s\S]+?^  }$/m)?.[0];
  assert(summary?.includes("Inventory SHA-256"), "Review App's verification result");
  source = replaceOnce(source, summary,
    `  const receipt = { ...verified, output, edit: sha(readFileSync(join(root, "dist/edited.md"))) };
  writeFileSync(join(root, "dist/verified.json"), JSON.stringify(receipt), { flag: "wx" });`);
  const module = (name) => JSON.stringify(pathToFileURL(join(edition, name)).href);
  return `import { compose, addNavigationCheck, checkPair } from ${module("trial.mjs")};
import { appRevision } from ${module("retained.mjs")};
` + source;
}

function trial(work, args) {
  const { APP_SOURCE, LIBRARY_SOURCE, T3_SOURCE, CHROME } = process.env;
  for (const [name, path] of Object.entries({ APP_SOURCE, LIBRARY_SOURCE, T3_SOURCE, CHROME })) {
    assert(path && isAbsolute(path), `Set ${name} to an absolute path`);
  }
  const project = dirname(import.meta.dirname);
  const plan = destinations(args, [project, APP_SOURCE, LIBRARY_SOURCE, T3_SOURCE, work]);
  let edition = import.meta.dirname;
  if (plan) {
    plan.project = cleanProject(project);
    edition = snapshotEdition(project, plan.project, work);
  }
  const app = join(work, "app");
  mkdirSync(app);
  const env = {
    HOME: work, TMPDIR: work, CI: "true", APP_SOURCE, LIBRARY_SOURCE, T3_SOURCE, CHROME,
    PATH: dirname(process.execPath) + delimiter + process.env.PATH,
  };
  const run = (tool, ...args) => execFileSync(tool, args, { cwd: app, env, stdio: "inherit" });
  const archive = join(work, "app.tar");
  assert.match(selection.app, /^[a-f0-9]{40}$/);
  run("git", "--no-replace-objects", "-C", APP_SOURCE, "archive", "--output=" + archive, selection.app);
  run("tar", "-xf", archive);
  appRevision(app, APP_SOURCE);
  const { version, commit, pnpmLock } = json(join(app, "frontend/upstream.json"));
  const library = json(join(app, "methods/library.json"));
  assert.deepEqual({ version, commit, pnpmLock }, selection.t3);
  assert.deepEqual({ tag: library.tag, commit: library.commit }, selection.library);
  const lock = join(app, "package-lock.json");
  const guide = join(app, "frontend/desk/discoveryText.ts");
  assert.equal(digest(lock), selection.npmLock);
  assert.equal(digest(guide), selection.guideSha256);
  const script = driver(read(join(app, "tools/frontend.mjs")), edition);
  console.log(plan ? "Building Project " + plan.project : "Disposable trial", selection);
  run("npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund");
  run("npm", "run", "direct");
  writeFileSync(join(app, "dist/project-frontend.mjs"), script, { flag: "wx" });
  run(process.execPath, "dist/project-frontend.mjs", plan?.output ?? "--check", "--full");
  assert.equal(digest(lock), selection.npmLock);
  assert.equal(digest(guide), selection.guideSha256);
  const verified = json(join(app, "dist/verified.json"));
  assert.equal(verified.output, plan?.output ?? null, "Unexpected build destination");
  if (!plan) {
    console.log(`Exercised a disposable build (${verified.files} files). No desktop change.`);
    return;
  }
  appRevision(app, APP_SOURCE, true);
  assert.equal(cleanProject(project), plan.project, "Project revision changed during build");
  const hashes = retain(plan, verified, readFileSync(join(app, "dist/edited.md")));
  console.log("Retain these digests independently");
  console.log(JSON.stringify({ ...plan, ...hashes }));
}

if (import.meta.main) {
  const cache = join(homedir(), ".cache");
  mkdirSync(cache, { recursive: true });
  const work = mkdtempSync(join(cache, "project-trial-"));
  try {
    trial(work, process.argv.slice(2));
  } finally {
    rmSync(work, { recursive: true, force: true, maxRetries: 2 });
  }
}
