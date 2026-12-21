# Project Engineering Templates

Structured starter templates and engineering training guides for initializing new projects with a repeatable discovery, backend reliability, verification, and delivery workflow.

## Available templates

- [Autonomous orchestration](ORCHESTRATOR.md) — Portable agent team workflow, ownership, liveness oversight, restartable handoffs and verified delivery.
- [Production code quality](PRODUCTION_CODE_QUALITY.md) — Portable agent workflow for implementation, independent review, risk-based verification and restartable task/evidence/handoff records.
- [agy-engineering](agy-engineering/README.md) — Portable engineering playbook, core project rules, backend engineering path (`BACKEND_PATH.md`), reusable task working record (`AGY_TASK_TEMPLATE.md`), progressive-disclosure agent skill, and copy-ready project scaffold (`starter/`).

## Quickstart for a new project

```bash
~/templates/agy-engineering/scripts/init-project.sh /path/to/new-project
```

To verify links, file parity, rule size budgets, and the bootstrap script:

```bash
python3 /home/parth/templates/agy-engineering/scripts/check.py
```
