# Keep a question open in T3

While you wait for a colleague, you can keep a place in the discussion
in the T3 Workflow inbox. Choose a topic. The question shows a short
message you can adapt for your agent in the job conversation. Leave the
question open while you work. Pick another topic or finish whenever
you like. An answer selects guidance only. It cannot accept a breakdown,
appoint a reviewer, send a message or save a file.

**Without Workflows**, use [Organisation](Organisation.md) and
[Initiation](Initiation.md) directly. In either route, return to the job
records to recover the work. An earlier answer in an inbox may be stale.

## For the person responsible for T3

These two **optional, manual** guides target [T3 Code 0.1.18](https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/skills/t3-workflows/SKILL.md).
They take an empty input. Keep project information out of run keys,
inputs and answer notes. T3 retains workflow history, including answers.
The guides have no triggers, file access, agent calls or external effects.

Review this source as text first. Even saving in a watched folder or
the Definitions editor can evaluate code. Only an authorised operator
who has checked the host, version, storage and access should load the
single block below as `project-guides.ts` on a Workflows-enabled host.
Keep version 1 available for unfinished runs. Use a new version for edits.

When checking a different T3 version, compare the
[injected globals](https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/apps/server/src/workflows/WorkflowRuntime.ts#L167-L189),
[question options and answer](https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/apps/server/src/workflows/workflowAgent.ts#L614-L667)
and [inbox reading of `data.body`](https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/packages/client-runtime/src/workflows.ts#L59-L79).

Select either guide in T3, or use one of these commands on that host.
Choose a fresh, non-identifying key each time you want a new run.
A reused key returns the original run.

```sh
t3 workflow start project-organisation --input '{}' --key practice-trial-1
t3 workflow start project-initiation --input '{}' --key job-trial-1
```

## Source for both guides

```ts
const { workflow, ask, stop } = T3;

function guide(name, question, topics) {
  workflow(name, { version: 1, payload: Schema.Struct({}), resumeAfter: [] },
    Effect.fn(function* () {
      const finish = "Finish guide";
      const choices = [...Object.keys(topics), finish];
      let title = question;
      let body = "Choose the question in front of you. Keep job details in your own conversation.";
      for (let visit = 1; ; visit++) {
        const pick = yield* ask("topic-" + visit, { title, data: { body }, choices });
        if (Option.isNone(pick)) return yield* stop("No topic selected.");
        const topic = pick.value.choice;
        if (topic === finish) return;
        if (!Object.hasOwn(topics, topic)) return yield* stop("Choose a listed topic.");
        title = topic;
        body = "**Try this with the agent in the job folder**\n\n> " + topics[topic] +
          "\n\nUse the team's selected Library and permitted roles. Keep drafts in chat. " +
          "On return, recheck the current records before relying on an earlier answer. " +
          "Leave this question open or choose another topic.";
      }
    }));
}

guide("project-organisation", "How would you like to describe your team?", {
  "Start with an example":
    "Ask who is doing the work and how we handled a similar decision. Draft our usual practice " +
    "and the references worth keeping. Separate this job's exceptions and unresolved questions.",
  "Reuse a profile":
    "Check which profile revision and procedures apply here. What has changed, which references " +
    "can we verify, and what needs a new appointment or decision on this job?",
  "Copy selected practices":
    "Draft a new profile in our own name. Ask what we may share and who will see it. Carry only " +
    "permitted descriptions and references. Leave records, approvals and appointments behind.",
  "Check how we work":
    "Take one output. Who checks requirements and who tests suitability for use? How do leads " +
    "report progress, costs, dates, interfaces and workload? Follow our example and terminology.",
  "Correct an interpretation":
    "Show what you took from the disputed example. Revise only the uses that the correction " +
    "affects. What belongs with the organisation, and what stays with this job?"
});

guide("project-initiation", "What can we do with the work in hand?", {
  "Read a brief":
    "Use prepare-sources-and-dbm with my selected sources. Draft a working design basis with " +
    "revisions, exclusions and assumptions. Which cost or date can we support now?",
  "Divide the work":
    "Have the WORKING_ITEMS lead use project-decomp. Show one objective through scope to a " +
    "responsible deliverable and check it both ways. Identify the next owner decision and any audit due.",
  "Check a handoff":
    "Have the WORKING_ITEMS lead check the exact accepted breakdown, audit and handoff under " +
    "project-setup. Which selected work can we prepare if requested? Leave files alone.",
  "Describe a deliverable":
    "With an eligible contributor, use scope-of-work for one selected contribution. Draft its " +
    "scope, boundaries and evidence for acceptance. Preserve any existing scope.",
  "Explain a dependency":
    "With an eligible contributor, use dependency-extract on the recipient's current scope. " +
    "What input does each use need, from whom and when? Distinguish preliminary use from issue.",
  "Resume or correct":
    "Check the saved basis and inputs against today's revisions. Identify what still stands, " +
    "what must be reconsidered, and which answer waits. Show the next useful contribution."
});
```
