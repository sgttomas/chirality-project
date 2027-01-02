# Chirality Project

Chirality Project is being developed to help project managers, engineers
and their agents develop their own project delivery systems as they
take work from proposal through completion.

First establish who will deliver the work and how they work together.
A saved organisation profile describes the team and points to the
materials it maintains elsewhere. The team can reuse it on later jobs.
On each job the question is whether the team can deliver the proposed scope
with the people, money and time available. At award, the team needs to
identify what changed, which parts of the proposal still apply and which
commitments it can make. Later, the same work should explain a forecast
or the consequences of a change.

Project builds on [Chirality App](https://github.com/sgttomas/chirality-app),
a custom frontend for T3 Code. The Project build adds starting points for
engineering work. Each update must preserve App's general capabilities
in full. A practitioner should be able to develop an instrument, use
it on a bid and keep working in their usual tools after closing Project.
See [how Project will take App updates](docs/PRD.md#taking-an-app-update).

This repository is for developing the application. Each delivery project
has its own root folder for its decomposition, work and decisions.
There is no product release yet.

## Onboard a team and start a project

Use the [local development kit](docs/DEVELOPMENT.md#build-the-local-job-kit)
with your existing App or T3 Code workspace. Follow the
[starting guide](methods/delivery/README.md) in the extracted kit.

- [Describe how you work](methods/delivery/Organisation.md). Bring an
  example, reuse a saved profile or copy selected practices for a new team.
- [Start with your brief](methods/delivery/Initiation.md). Draft a design
  basis and breakdown. From the accepted work, request setup for just the
  deliverables you want. A colleague can resume from the saved records.
- [Try a fictional bid](methods/delivery/Start.md). The two-gauge example
  includes a working basis, two scopes, an editable estimate and a plan.
  Ask what changes if the second drawing is late or the mounting differs.
- [Estimate and schedule selected work](methods/delivery/Estimate.md).
  Change site access, priority, crews or hire terms. The kit includes a
  blank workbook and a worked plan you can recalculate with Project closed.

Keep drafts in conversation until you request a file. Two
[optional T3 guides](methods/delivery/Workflows.md) can keep a question
open between conversations. They ship as text and require no host changes
to read.

Start with [the delivery organisation and its first project](docs/ORGANISATION_AND_PROJECT.md).
Explore [what to bring to a new bid or a job in progress](docs/ONBOARDING.md).
The [project ontology](docs/PROJECT_ONTOLOGY.md) describes the common
ground. The [project environment](docs/ORGANISATION_AND_PROJECT.md#the-project-environment)
gives each deliverable a place to work and the team a place to keep
Skills, tools and workflows it develops along the way.

[Follow the manager and engineer](docs/WORKING_TOGETHER.md) in App and
their own files, read the [product requirements](docs/PRD.md)
with the [accepted scope and limits](execution/_Decomposition/DECOMPOSITION.md#basis-and-limits)
or check the [two-gauge calculations](docs/TWO_GAUGES.md).

## Developing the application

Start with the [accepted software decomposition](execution/_Decomposition/DECOMPOSITION.md)
and the [software structure](execution/PRODUCT_STRUCTURE.md). The
[development guide](docs/DEVELOPMENT.md) shows how to find a contribution,
check its inputs and run the development checks.

Two sites each need a 600 USD installation. Swap their order numbers.
The total is still 1,200 USD. [Try the Excel workbook](docs/DEVELOPMENT.md#try-the-two-site-workbook)
to see which site was assigned the wrong order. Correct the entries,
then duplicate a row to see why the comparison needs both directions.

You can [build the Project frontend](edition/README.md) alongside a working
installation and [check both outputs](tools/verify/README.md) before
deciding whether to use it. The operator chooses what to trust. The
[update comparison](docs/FRONTEND_TRIALS.md) covers both App and
Project work.
