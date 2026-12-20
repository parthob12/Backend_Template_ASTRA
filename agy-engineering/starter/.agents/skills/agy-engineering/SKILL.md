---
name: agy-engineering
description: >-
  Follow the AGY engineering playbook, project rules, backend reliability path,
  and task working record when starting a new project, planning or implementing
  backend services, debugging failures, reviewing changes, or verifying delivery.
---

# AGY Engineering Playbook Skill

Use this skill to apply the AGY engineering workflow proportionally to the task
without loading the full playbook unnecessarily.

## Reading order (progressive disclosure)

1. **Core rules (always apply):** Read [AGY_PROJECT_RULES.md](references/AGY_PROJECT_RULES.md).
2. **Starting a new project or backend path:** Read [BACKEND_PATH.md](references/BACKEND_PATH.md),
   then read `#project-discovery` and `#example-5-start-a-new-project-from-a-short-brief`
   in [AGY_ENGINEERING_PLAYBOOK.md](references/AGY_ENGINEERING_PLAYBOOK.md).
3. **Structuring a task (`A`–`G` working record):** Use [AGY_TASK_TEMPLATE.md](references/AGY_TASK_TEMPLATE.md)
   in task context (or a project tracking doc when requested) and follow
   `#development-cycle` in [AGY_ENGINEERING_PLAYBOOK.md](references/AGY_ENGINEERING_PLAYBOOK.md).
4. **Backend APIs, state, concurrency, retries, streams, or DB changes:** Read
   `#backend-reliability` and `#worked-examples` (Examples 2 and 3) in
   [AGY_ENGINEERING_PLAYBOOK.md](references/AGY_ENGINEERING_PLAYBOOK.md).
5. **Testing, debugging, code review, and closing handoff:** Read
   `#verification-and-debugging`, `#delivery-and-completion`, and
   `#response-and-review-standards` in [AGY_ENGINEERING_PLAYBOOK.md](references/AGY_ENGINEERING_PLAYBOOK.md).

## Operating checklist

- State **Goal**, **Done when**, **Main risk**, and **Verification** before editing on substantial tasks.
- Inspect the real entry point, config, tests, and both sides of relevant boundaries before changing code.
- Keep checks honest: distinguish `Passed`, `Failed`, `Blocked`, `Skipped`, and `Inspected`.
- Update project-specific maps (`AGENTS.md` / `docs/`) when architecture, commands, or contracts change.
