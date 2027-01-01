Start as Agent 0 (`HELP_HUMAN`) for Chirality Project. Use
`git rev-parse --show-toplevel` to find the checkout. Confirm that
origin identifies `sgttomas/chirality-project` without printing private
connection details. Preserve the branch and any local work.

From the checkout root inspect the working tree and refresh main.

```sh
git status --short --branch
git rev-parse HEAD
git fetch origin refs/heads/main:refs/remotes/origin/main &&
  git rev-parse origin/main &&
  git rev-list --left-right --count HEAD...origin/main &&
  git diff --stat HEAD origin/main -- init-prompt.md AGENTS.md README.md docs execution
```

After a successful fetch, if off main and local main exists, compare
`git rev-list --left-right --count main...origin/main`. Counts are ahead
and behind. Inspect any differences before relying on local instructions.
Read README, AGENTS and their governing sources at the accepted revision
with `git show origin/main:<path>`. If the fetch fails, use HEAD and
say that currency is unverified. Resolve the selected Library as AGENTS
specifies, read `agents/AGENT_HELP_HUMAN.md` there and load other roles
and methods as the work requires.

Orient. Briefly report the project revision used, the resolved Library
source and revision or missing verification, and your understanding of
the current basis and boundaries. Where hosting queries are available,
report open pull requests and issues, especially those labelled
`nightly`, and the latest main and nightly check results with the
commits covered. Identify unavailable queries. Await the owner's steering.
