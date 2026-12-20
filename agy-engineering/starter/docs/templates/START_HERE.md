# New Project Kickoff & Backend Path

This project uses the **AGY Engineering Template** as its structured guide and training set.

## Files in this template

| File | Purpose |
|---|---|
| [AGENTS.md](../../AGENTS.md) | Root discovery file read automatically by coding agents |
| [agy-project-rules.md](../../.agents/rules/agy-project-rules.md) | The 7 standing operating rules (always active) |
| [SKILL.md](../../.agents/skills/agy-engineering/SKILL.md) | Progressive-disclosure skill routing to playbook sections |
| [BACKEND_PATH.md](../../.agents/skills/agy-engineering/references/BACKEND_PATH.md) | Step-by-step path for new systems and the 9 backend reliability checks |
| [TASK_TEMPLATE.md](TASK_TEMPLATE.md) | Reusable Working Record (`A`–`G`) and short user request template |
| [AGY_ENGINEERING_PLAYBOOK.md](../../.agents/skills/agy-engineering/references/AGY_ENGINEERING_PLAYBOOK.md) | Complete engineering playbook, domain guides, and worked examples |

## First prompt when starting a new backend project

```text
Apply .agents/rules/agy-project-rules.md and the agy-engineering skill.

Start Milestone 0 using BACKEND_PATH.md and Working Record A–C in docs/templates/TASK_TEMPLATE.md:
1. Inspect the workspace and establish the single thinnest end-to-end journey.
2. State Goal, Done when, Main risk, and Verification before editing.
3. Build one working vertical slice through the real entry point with one invalid-input check.
4. Update AGENTS.md with real entry points and verification commands, then report evidence.
```
