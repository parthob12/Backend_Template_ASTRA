# Project Agent Instructions

Follow these engineering rules and workflow on every task in this repository.

## Mandatory operating rules

1. Read and follow [the project rules](.agents/rules/agy-project-rules.md) on every task (Outcome first -> Inspect before editing -> Decide proof -> Build one behavior at a time -> Challenge the result -> Move on when verified -> Report with evidence).
2. For new-project kickoff, task planning, backend reliability, debugging, or delivery review, activate the `agy-engineering` skill (`SKILL.md` in `.agents/skills/agy-engineering/` or linked via `.agents/skills.json`) and follow the step-by-step path in [START_HERE.md](docs/templates/START_HERE.md).
3. Use [TASK_TEMPLATE.md](docs/templates/TASK_TEMPLATE.md) (`Working record A–G`) to record the outcome, acceptance checks, counterexamples, and observed evidence before implementing substantial changes.

## New project kickoff path

If this repository has just been initialized:
- Define one thin end-to-end user journey before scaffolding extra infrastructure.
- Complete Working Record Section `A` (`Understand this project`) and fill in the **Project-specific context** section below with observed tools, entry points, and verification commands.
- For APIs, shared state, concurrency, retries, streaming, queues, or databases, follow the 9-step Backend Reliability path referenced in [START_HERE.md](docs/templates/START_HERE.md).

## Project-specific context (fill during Milestone 0)

- **Purpose:** [what this system does and who uses it]
- **Tech stack & runtime:** [language, runtime version, package manager, storage]
- **Entry points:** [app/CLI/API entry files]
- **Verification commands:** [lint, unit tests, integration tests, local run command]
- **Boundaries & exclusions:** [paid APIs, external services, unverified targets]
