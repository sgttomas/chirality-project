# Before selecting a Project frontend

Use a trusted copy of Project at the selected commit. You also need
the [build evidence](../../edition/README.md#inspect-a-retained-build)
and **both SHA-256 values from the builder, obtained independently**
of the folders being checked. Confirm the builder's identity and the
full Project and App revisions separately. Do not take these answers
from a candidate or a file it supplies.

## Prepare the verifier once

Use Node 26.15.1, Git, tar and npm. Set `APP_SOURCE` to the trusted
App Git repository containing the selected revision. Set `APP_VERIFIER`
to a new absolute directory outside both products and the evidence.
Use a location where you control the installed tools and their dependencies.
With `APP` set to the selected full App commit, run from Project in Bash.

```bash
(
  set -eo pipefail
  mkdir "$APP_VERIFIER"
  git --no-replace-objects -C "$APP_SOURCE" archive "$APP" | tar xf - -C "$APP_VERIFIER"
  cd "$APP_VERIFIER"
  npm ci --ignore-scripts --no-audit --no-fund
)
export APP_SOURCE APP_VERIFIER
```

Check the npm lock and dependencies before use. The
[command](project.mjs) compares the exported App sources with the Git
objects before importing App's own verifier. The separately installed
tools and npm dependencies are trusted inputs. No code from the build
is needed to inspect it.

## Check the installed pairing

Supply the two retained folders, independent digests, builder label and
selected revisions. Use the actual application bundle on the Mac.

```sh
node tools/verify/project.mjs "$OUTPUT" "$EVIDENCE" \
  --project "$PROJECT" --app "$APP" --builder "$BUILDER" \
  --inventory "$INVENTORY_SHA256" --binding "$BINDING_SHA256" \
  --desktop "/Applications/T3 Code (Beta).app"
```

The command reads the installed bundle identity and version with App's
verifier. It checks the exact inventory and all files in both directions,
including the standalone HTML, and checks the separate Project binding.
It never changes the desktop. On other systems replace the entire
`--desktop` option and its value with `--files` for an inventory check
only. That result leaves the desktop check open.

If any check fails or the evidence is missing, keep the current
frontend. A pass establishes correspondence with the supplied evidence.
It cannot authenticate the builder, rule out a later replacement or
decide whether this frontend is suitable for your work.

## The operator decides

- Inspect the resolved folder and its parents. Check owner and group
  IDs, permission bits and any extra access rules (`ls -lde` on the
  Mac). An owner, administrator or someone able to replace a parent
  directory could change the code later. T3 can reload it without
  asking again. Keep every build in a new, controlled location.
- The frontend runs in the connected T3 session. Review available
  files, server operations, provider access, approvals and sharing with
  connected devices. Inspect **Settings → General → Privacy & telemetry**
  for [usage reporting](https://github.com/pingdotgg/t3code/blob/v0.1.18/docs/user/telemetry.md).
  Existing trust in App leaves the Project decision with you.
- Decline by leaving the current selection alone. Only after a separate
  decision for this exact build, save work and use **View → Use Custom
  Frontend…** with the verified **web** folder. Compare the resolved
  location again before **Trust and Use**.
- Before changing desktop versions, save work and choose **View →
  Restore Bundled Frontend**. Restart and confirm access to the bundled
  client and saved work. Test upgrades on an isolated matching desktop.
  To return to an earlier Project build, verify it afresh against its
  matching installation. If unavailable, keep the bundled frontend.
  Switching cannot restore overwritten records or recall messages.

See the [paired trials](../../docs/FRONTEND_TRIALS.md) for the separate
recovery and adoption checks.
