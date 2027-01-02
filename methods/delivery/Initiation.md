# Start from the work you have

Open the job's own folder. A question and a few lines from a brief
are enough to begin. Try this in a new conversation.

> Ask what I need to decide and who will deliver the work. Use the
> sources I point to. Show me one useful result, what could change
> it and the next question worth asking. Leave the files alone.

Use a [team profile](Organisation.md) if one fits. Otherwise describe
how you handled a similar job. Joining a job in progress? Start with
the decision and date in question. Use the team's identifiers and
check which revisions were issued and which decisions apply.

## What can we offer?

> **Manager** — North Depot, client email N1. “Quote by Friday for
> lighting layouts in bays A and B.” We have one plan.
>
> **Agent** — Friday is the quote deadline. Which bays does the plan
> cover? What would you allow for design and checking?
>
> **Engineer** — Plan P3 covers A only. I'd allow four hours for A,
> including checking. Our labour cost is 90 USD per hour. No site visit.
>
> **Agent** — North Depot · N1 · P3 · Bay A design · internal draft.
> **4 hours × 90 USD/hour = 360 USD** in labour.
> Bay B remains unpriced. We can't promise a drawing date yet.
> Should we allow for a survey or ask the client for a plan?
>
> **Manager** — I'll ask for B's plan. Show me the basis for the bid.

Try this working **design basis memorandum (DBM)** in conversation.

> N1 requests both layouts. Quote due Friday. P3 supports A only.
> The engineer's allowance excludes a visit. The manager will ask
> for B's plan. Survey scope and drawing issue dates remain open.

Invite corrections. Preserve the original email and drawing.

## Who will produce and check the result?

Ask for a **proposed breakdown** in your terms. Trace one requirement
to a result and back. What is missing or counted twice?

| Proposed package and deliverable | Who answers for it and how to check it |
| --- | --- |
| Electrical · Lighting drawing set | The electrical lead checks each bay's sheet against its own confirmed dimensions. |
| Bid planning · Design estimate | The manager checks the estimator's coverage against N1 and flags unpriced work before quoting. |

Ask what each recipient needs from the client for B. Preliminary
dimensions might let the estimator assess effort before the bid.
The engineer needs confirmed dimensions before issuing the drawing.
Check separately what the client promised, what arrived, whether it
suffices for each use and who can release the work.

## Move from proposal to requested setup

Use the job's chosen methods. With Library 5.4.0, Agent 0
(`HELP_HUMAN`) coordinates with you. Roles apply within an assignment.

| Skill | What it helps the team do | Eligible roles |
| --- | --- | --- |
| `prepare-sources-and-dbm` | Trace the working basis and gaps to source revisions. | `HELP_HUMAN`, `HELPS_HUMANS`, `WORKING_ITEMS`, `TASK` |
| `project-decomp` | Propose the division of work and examine coverage. | `WORKING_ITEMS` |
| `project-setup` | Set up the selected work from the accepted breakdown on request. | `WORKING_ITEMS` |
| `scope-of-work` | Describe purpose, responsibility, boundaries and checks in `ScopeOfWork.md`. | `WORKING_ITEMS`, `HELPS_HUMANS`, `TASK` |
| `dependency-extract` | Record each input, supplier, use, timing and condition in the recipient's `deliverable.yaml`. | `WORKING_ITEMS`, `HELPS_HUMANS`, `TASK` |

For a new decomposition under `project-decomp`, the owner decides the
basis and division of work, then accepts or returns the independently
audited revision on a Git pull request. Check that the authorised merge
preserved the audited files before setup. If a role, review or handoff
is missing, explain where work stopped. Drafts can continue.

Wait for a setup request. The manager might choose just one
deliverable from the accepted breakdown.

> For the bid team, set up just the Design estimate. Include its
> scope, needs and work folder. Show me what you'd create first.

Follow the [setup procedure](README.md#requested-engineering-setup).
Write and check the scope before describing its needs. Before filling
the initial declaration, verify a separate recovery copy. If you ask
to save that copy in `Work/`, the save can create the folder. Check
the scope and declared needs, then use `prepare` to add any missing
folders. Preserve existing work and flag missing records or conflicts.

## Leave a colleague a useful starting point

> For the bid team, save just the Bay A estimate as a new `Bay-A.md`
> in the Design estimate's `Work/` folder. Cite N1, P3 and the engineer
> who supplied the hours and rate. Include the calculation and the
> open question about B.

Include the profile revision or practices used. Follow the
[new-file procedure](README.md#requested-new-files). Report what
changed, what stayed intact and what still needs checking. On refusal,
stale inputs or an unavailable route, keep the draft in conversation.

Try returning without the chat. Reopen the saved note with its sources.
If you only had a chat draft, recover its basis before reusing the figure.

> **Manager** — N2 adds a survey of B. Can we still use the estimate?
>
> **Agent** — The 360 USD covers A alone. Check that P3, the allowance
> and rate still apply. For B, revisit survey effort, access, who
> confirms the dimensions and the drawing date. Can we get a survey
> price before Friday?
