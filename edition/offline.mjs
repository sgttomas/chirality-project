import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { hash } from "node:crypto";
import { readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const name = "project-handover";
const body = "# Check the handover\n\nWhich drawing revision did the next team receive?";

export function checkEdit(markdown, header) {
  assert(header?.trim(), "Missing draft header");
  const intended = Buffer.from(`---\nname: "${name}"\n${header}---\n${body}`);
  assert(markdown.equals(intended), "Downloaded Markdown differs from the intended copy");
}

export async function exerciseMarkdown({ page, field, button, download, reload, open, original }) {
  const supplied = readFileSync(join(process.env.LIBRARY_SOURCE, "skills/project-setup/SKILL.md"), "utf8");
  await page.setViewportSize({ width: 1440, height: 920 });
  async function inspectOriginal() {
    await reload();
    const search = field("Find a skill");
    await search.fill("project-setup");
    await search.press("Enter");
    await button("Show source").click();
    assert.equal(await page.locator(".ch-reader > pre").textContent(), supplied,
      "The supplied Project setup Skill changed");
  }
  await inspectOriginal();
  await button("Edit a copy").click();
  await field("Local skill name").fill(name);
  await field("Editable skill copy").fill(body);
  const markdown = await download("Save file");
  checkEdit(markdown, original.draftHeader);
  await reload();
  await open("Open a skill file", name + ".md", markdown);
  await page.getByText("Single local file").waitFor();
  assert.equal(await page.locator(".ch-reader > pre").textContent(), markdown.toString(),
    "Reopened Markdown differs from the saved copy");
  await inspectOriginal();
  writeFileSync("dist/edited.md", markdown, { flag: "wx" });
  console.log("Offline edit, complete Markdown and original checked", hash("sha256", markdown));
}

export function offlineDriver(source, file) {
  const target = 'const file = resolve("dist/Chirality.html");';
  const end = "  assert.deepEqual(errors, []);";
  for (const anchor of [target, end]) {
    assert.equal(source.split(anchor).length, 2, "Review App's offline test at " + anchor);
  }
  const run = "  await exerciseMarkdown({ page, field, button, download, reload, open, original });";
  const script = source.replaceAll('from "./', 'from "../tests/')
    .replace(target, () => "const file = " + JSON.stringify(file) + ";")
    .replace(end, run + "\n" + end);
  return `import { exerciseMarkdown } from ${JSON.stringify(import.meta.url)};\n` + script;
}

export function checkOffline(app, result) {
  const file = join(result, "Chirality.html");
  const direct = readFileSync(join(app, "dist/Chirality.html"));
  assert(direct.equals(readFileSync(file)), "Standalone file differs from App's direct build");
  const source = readFileSync(join(app, "tests/offline.mjs"), "utf8");
  const script = join(app, "dist/project-offline.mjs");
  writeFileSync(script, offlineDriver(source, file), { flag: "wx" });
  execFileSync(process.execPath, [script], { cwd: app, stdio: "inherit" });
  assert(direct.equals(readFileSync(file)), "Standalone file changed during browser checks");
}
