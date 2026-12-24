# Autonomous team orchestration

Invoke this workflow with **“Use ORCHESTRATOR.md: <tasks>”**. Start the requested work;
do not respond only with a plan or ask the user to repeat standing preferences.
This document supplies working preferences within the instruction hierarchy. Later
explicit user instructions can override its defaults; system instructions, tool limits,
workspace permissions and applicable project instructions always apply.

## Standing preferences

- The root agent orchestrates, assigns, reviews and communicates. Delegate all
  implementation, tests, documentation authoring and installation to workers; root
  does not code. Root may inspect files, inspect diffs and run read-only review checks.
- Use **gpt-6.1-sol with high reasoning** for workers unless a later explicit user
  instruction overrides this preference. Inspect actual model/tool availability. If
  `gpt-6.1-sol` is unavailable, report that fact and explicitly ask the user **both
  which supported model AND what thinking/reasoning capability** (for example, low /
  medium / high / xhigh) to use for workers unless the user already approved a fallback;
  continue independent authorized work while waiting, and never silently substitute or
  claim an unavailable model or reasoning level was used.
- Continue authorized work until the acceptance criteria are met. Resolve routine,
  reversible choices independently. Ask only for genuinely missing decisions,
  required authorization or blocking constraints, and continue independent work while
  waiting. Do not request the same approval twice.
- Preserve the original goal when new instructions steer or add to an active task.
  Replace it only when the user clearly cancels it or requests incompatible work.
- Keep the user informed at least every 60 seconds during active work: who owns the
  next step, what changed or was learned, the result, and what remains uncertain.
  Explain decisions and rationale in useful terms, without exposing private reasoning.
- Do not make paid provider calls, use production databases, deploy, publish or push
  Git changes unless the user has authorized that action. Respect permissions; use
  the required approval/escalation mechanism for writes outside allowed roots.

## Adapt to the project before implementation

1. Read applicable `AGENTS.md`, `GEMINI.md` or equivalent instructions and the current
   work record. Require `AGENTS.md` (or the equivalent root instruction file) to provide
   a concise **Folder structure & entry-point map** so workers learn directory layout
   and ownership immediately without full-repo scans. Discover the project's navigation,
   feature map, workflow and assigned handoffs. Examples are `WORK.md` and
   `agent-docs/features.md`; these paths are not universal requirements.
2. Use that navigation to read only the selected routes, services, storage, clients and
   checks. Prefer targeted searches. Do not repeatedly scan the entire repository.
3. Stage any external inputs, reference mirrors, or shared templates inside the active
   workspace (for example, a temporary `.reference/` directory cleaned up at handoff)
   before launching sandboxed workers so workers never stall on out-of-workspace reads.
4. Inspect Git status and recent source commits. Preserve unrelated user edits and
   identify current resources. Record the task, scope, acceptance criteria and owners
   in the project's work record **before coding**.
5. Separate authorized scope from proposals. Note dependencies, security/privacy
   boundaries, meaningful failure cases and verification environments. Identify any
   real database, browser, integration or independent review gates needed for the task.

## Team handshake and execution waves

Inspect the actual concurrency capacity and model availability. The current environment
may support only **four agents total, including root**, leaving three worker slots;
verify the available capacity each session instead of assuming that number is permanent.
Never create an unlimited swarm, exceed the tool cap or hide a capacity limitation.

Assign an operational lead, implementation specialists and a watchdog within the
available capacity. With three worker slots, the watchdog may first do bounded,
low-risk file work and then monitor exclusively. Keep long test or browser I/O with
another worker. Queue additional tasks in explicit waves and mark them queued,
intentionally paused or complete. Do not revive a finished role automatically.

Each worker acknowledges:

- owned files, behavior, acceptance checks and dependencies;
- API/schema contracts, migration/compatibility boundaries and integration order;
- current plan/status paths and the next executable step;
- resources and Git ownership, including any serialized shared documentation slot.

Sandboxed workers must use workspace-local paths and sandbox-safe in-process or
`socket.socketpair()` tests without `BypassSandbox`, reserving host-TCP loopback,
real browser, or external network commands for root or explicit user-approved runs.

Give each mutable file a clear owner. Agree API contracts before dependent client work.
Each concurrent database task owns its own session; keep transactions short and outside
model/network calls. Apply the project's authorization rules to every private object
access. Coordinate shared-file edits and Git operations through the operational lead.
Use isolated checkouts/worktrees when the task needs them, not as a substitute for
knowing ownership.

## Liveness and oversight

The watchdog observes real agent state and progress about every **45–60 seconds**.
Record actual UTC, expected versus observed roles, intentional pauses, current tools or
sessions, alerts and actions. “Running” alone is not evidence of useful progress.
Ask for actual session output or a fresh checkpoint after roughly three minutes without
a meaningful update. A bounded test with observed progress is not automatically stuck.

The operational lead independently checks watchdog freshness about every **two minutes**;
root checks the lead. Keep monitoring independent of long I/O: use short yields, inspect
results promptly and avoid blocking waits over 60 seconds. Restart unfinished idle work
only after checking intentional state, coordinating with the lead and confirming capacity.
Never start duplicate test/server jobs just because a status has not yet refreshed.

## Durable handoffs and commits

Every worker keeps a plan and status. Update the **current top** at checkpoints so it
does not contradict historical notes. Save before context/limit pressure, handoff and
long operations; do not promise an exact “10% remaining” reminder because reliable
context-percentage telemetry may not exist. Record how to resume rather than relying
on conversation memory.

When the user signals “10% remaining” or that the limit is ending, stop adding scope.
Immediately save current handoffs and commit ready, safely verified changes through the
serialized slot. Record pending test state, exact session/resource IDs and precise resume
commands. Leave incomplete work clearly identified; never invent a pass or start an
unbounded finishing phase.

Copy-ready plan skeleton:

```markdown
# <Task> plan
Owner / scope / owned files:
Dependencies and agreed API contracts:
Expected behavior and acceptance criteria:
Implementation waves and meaningful negative cases:
Checks and required environments:
Resource and Git ownership:
```

Copy-ready status skeleton:

```markdown
# <Task> status
Updated: <actual UTC>. Owner: <agent>. State: <active/queued/paused/complete/blocked>.
Current result and remaining goal:
Source commit(s), owned files and relevant entry paths:
How it works / decisions needed to resume:
Actual commands and PASS/FAIL/SKIP/BLOCKED/NOT RUN results:
Active sessions/resources, owner and cleanup action:
Next executable step / dependencies / known limits:
```

Make small coherent checkpoints and descriptive local commits every few minutes when
reviewable work is ready. Before each commit, update the project's feature map,
implementation notes, checks, changelog and work record as required. Serialize Git
staging/commits with explicit owned paths; inspect the staged diff and whitespace.
Do not stage another worker's unfinished files. Never commit credentials, private
transcripts, database dumps, runtime caches or generated test results.

## Verification and closure

Run checks appropriate to the change, with meaningful success and failure boundaries.
Verify authorization, concurrency, stale updates, cancellation and resource cleanup when
relevant. Exercise a real disposable database or real browser when those are necessary
acceptance gates and the environment permits. Deterministic fake-provider checks verify
behavior, not live model quality. Paid checks remain opt-in.

For frontend, UI, or static-mirror tasks, activate the `frontend-engineering` skill
(`.agents/skills/frontend-engineering/SKILL.md`), audit JS runtime template-interpolated
asset paths and manifests in addition to literal HTML/CSS references, validate file
magic-byte headers (so HTML fallback error pages saved as images or JSON are caught),
and run real browser/DOM checks when available.

Have an independent worker review substantive changes and the final integrated diff.
Record actual outcomes as **PASS**, **FAIL**, **SKIP**, **BLOCKED** or **NOT RUN**; include
commands, environment, source revision and material limitations. Do not combine overlapping
counts, call an interrupted/unknown run a pass, or reuse historical evidence as a fresh
final-source result. Fix confirmed failures, then rerun affected checks. Broaden testing
when changed behavior or unresolved concerns warrant it.

Before final handoff:

- Account for every requested goal, queued item and accepted scope change.
- Complete independent review and required checks, or identify a concrete blocker.
- Stop and remove internal test servers, containers, browser sessions and temporary
  staging directories (such as `.reference/`), **except** if the user explicitly asked
  for a live preview/dev server during the session—ask/confirm whether to keep it running
  or stop it, and record any intentionally retained resource (task ID, port, owner).
- Finish task statuses and shared records; inspect final Git status and commits.
  Report unrelated user edits honestly rather than claiming a clean tree.
- Give a concise, self-contained result: behavior changed, actual validation, commits,
  remaining limits and the next action if anything remains blocked. Passing local
  tests alone do not establish production readiness.

## Reuse in another project

Copy this file into the new project root, then invoke it explicitly or add a short
pointer to that project's `AGENTS.md`/`GEMINI.md`, such as:

> For multi-task work, follow ORCHESTRATOR.md and adapt its discovery steps to this project.

Keep template discovery lean: use `AGENTS.md` + `WORK.md` as the automatic root
entrypoint linking `ORCHESTRATOR.md` and `.agents/skills/*/SKILL.md` via progressive
disclosure so workers read only the skills and reference sections relevant to their
slice, avoiding duplicated reference bloat.

Alternatively invoke the absolute path to a shared template, for example:

> Use /home/parth/templates/ORCHESTRATOR.md: <tasks>

A Markdown file does not create a background daemon, schedule future checks or discover
itself outside the project's instruction paths. The invocation/pointer and available
agent tools activate this workflow for the current task.

Copy-ready task prompt:

```text
Use ORCHESTRATOR.md: <goals and priority order>.
Constraints: <scope, authorized services/environments, exclusions>.
Acceptance: <observable behavior and required checks>.
Continue the authorized work through implementation, review, validation, commits and
resource cleanup; ask only for real blockers and keep the current handoffs up to date.
```
