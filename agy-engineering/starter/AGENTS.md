# Project Agent Instructions

Follow these engineering rules and workflow on every task in this repository.

## Mandatory operating rules

1. Read and follow [the project rules](.agents/rules/agy-project-rules.md) on every task (Outcome first -> Inspect before editing -> Decide proof -> Build one behavior at a time -> Challenge the result -> Move on when verified -> Report with evidence).
2. For multi-task work, follow [ORCHESTRATOR.md](ORCHESTRATOR.md) and adapt its discovery steps to this project.
3. For implementation or quality reviews, read [PRODUCTION_CODE_QUALITY.md](PRODUCTION_CODE_QUALITY.md) on demand. Apply its risk-based quality loop, retain project-specific rules, record actual evidence and keep task/handoff notes restartable.
4. For new-project kickoff, task planning, backend reliability, debugging, or delivery review, activate the `agy-engineering` skill (`SKILL.md` in `.agents/skills/agy-engineering/` or linked via `.agents/skills.json`) and follow the step-by-step path in [START_HERE.md](docs/templates/START_HERE.md).
5. For UI, static assets, client JS/CSS, manifests, or frontend verification tasks, activate the `frontend-engineering` skill (`SKILL.md` in `.agents/skills/frontend-engineering/` or linked via `.agents/skills.json`).
6. Use [TASK_TEMPLATE.md](docs/templates/TASK_TEMPLATE.md) (`Working record A-G`) and [WORK.md](WORK.md) to record the outcome, acceptance checks, counterexamples, ownership, and observed evidence before implementing substantial changes.

## Folder structure (update during Milestone 0)

```text
.
├── AGENTS.md                        # Root instructions, folder map, and ownership
├── ORCHESTRATOR.md                  # Multi-agent orchestration workflow and handoff rules
├── PRODUCTION_CODE_QUALITY.md       # Risk-based quality loop and evidence standards
├── WORK.md                          # Active task plan, wave ownership, and status checkpoints
├── .agents/
│   ├── rules/agy-project-rules.md   # Mandatory AGY engineering rules
│   └── skills/
│       ├── agy-engineering/         # Playbook skill (`SKILL.md` + `references/`)
│       └── frontend-engineering/    # Frontend, static-mirror, and browser QA skill
└── docs/
    └── templates/                   # `START_HERE.md` and `TASK_TEMPLATE.md`
```

## New project kickoff path

If this repository has just been initialized:
- Define one thin end-to-end user journey before scaffolding extra infrastructure.
- Complete Working Record Section `A` (`Understand this project`), populate `## Folder structure` and `## Project-specific context` below, and record initial wave ownership in `WORK.md`.
- For APIs, shared state, concurrency, retries, streaming, queues, or databases, follow the 9-step Backend Reliability path referenced in [START_HERE.md](docs/templates/START_HERE.md).

## Project-specific context (fill during Milestone 0)

- **Purpose:** [what this system does and who uses it]
- **Tech stack & runtime:** [language, runtime version, package manager, storage]
- **Entry points:** [app/CLI/API entry files]
- **Verification commands:** [lint, unit tests, integration tests, local run command]
- **Boundaries & exclusions:** [paid APIs, external services, unverified targets]
