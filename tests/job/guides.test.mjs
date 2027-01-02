import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { runInNewContext } from "node:vm";

// Trace the published prompts with inert stand-ins. Never import into a T3 host.
const text = readFileSync(new URL("../../methods/delivery/Workflows.md", import.meta.url), "utf8");
const blocks = [...text.matchAll(/```ts\n([\s\S]*?)\n```/g)];
assert.equal(blocks.length, 1);
const guides = new Map();
const T3 = {
  workflow(name, options, body) {
    assert(!guides.has(name));
    assert.deepEqual(JSON.parse(JSON.stringify(options)), { version: 1, payload: {}, resumeAfter: [] });
    guides.set(name, body);
  },
  *ask(name, options) {
    assert.deepEqual(Object.keys(options).sort(), ["choices", "data", "title"]);
    assert.equal(typeof options.data.body, "string");
    assert(options.data.body.trim() && options.title.trim());
    assert.equal(new Set(options.choices).size, options.choices.length);
    return yield { name, ...options };
  },
  *stop(reason) {
    throw new Error(reason);
  },
};
runInNewContext(blocks[0][1], {
  T3, Effect: { fn: (f) => f }, Schema: { Struct: (v) => v }, Option: { isNone: (v) => !v },
}, { timeout: 1000 });
assert.deepEqual([...guides.keys()], ["project-organisation", "project-initiation"]);

function visit(name, topics) {
  const run = guides.get(name)({});
  let turn = run.next();
  const bodies = [];
  for (const [index, choice] of topics.entries()) {
    assert.equal(turn.value.name, "topic-" + (index + 1));
    assert(turn.value.choices.includes(choice));
    turn = run.next({ value: { choice } });
    const { title, data, name: key } = turn.value;
    assert.equal(key, "topic-" + (index + 2));
    assert.equal(title, choice);
    assert.match(data.body, /drafts in chat.*recheck the current records/i);
    bodies.push(data.body);
  }
  assert(turn.value.choices.includes("Finish guide"));
  assert(run.next({ value: { choice: "Finish guide" } }).done);
  return bodies;
}

test("an organisation can choose, correct, revisit or stop without inheriting a job", () => {
  const name = "project-organisation";
  const topics = ["Reuse a profile", "Check how we work", "Correct an interpretation", "Reuse a profile"];
  const result = visit(name, topics);
  assert.match(result[0], /appointment/);
  assert.match(result[1], /suitability.*workload/);
  assert.equal(result[0], result[3]);
  assert.deepEqual(result, visit(name, topics));
  assert.match(visit(name, ["Start with an example", "Copy selected practices"])[1], /permitted/);
  assert.deepEqual(visit(name, []), []);
});

test("initiation can start with a return, then go back to the relevant skill", () => {
  const name = "project-initiation";
  const topics = ["Resume or correct", "Read a brief", "Divide the work",
    "Check a handoff", "Describe a deliverable", "Explain a dependency"];
  const result = visit(name, topics);
  assert.match(result[0], /today's revisions/);
  for (const [i, skill] of ["prepare-sources-and-dbm", "project-decomp",
    "project-setup", "scope-of-work", "dependency-extract"].entries()) {
    assert(result[i + 1].includes(skill));
  }
  assert.match(result[2], /WORKING_ITEMS/);
  assert.match(result[3], /WORKING_ITEMS.*accepted.*Leave files alone/);
  const interrupted = guides.get(name)({});
  interrupted.next();
  assert.throws(() => interrupted.next(null), /No topic selected/);
});
