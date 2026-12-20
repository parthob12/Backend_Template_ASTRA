# Backend Engineering Path & Training Guide

Use this guide as the practical path when starting a new backend project or working through a stateful, API, async, or database feature. Every step below maps directly to [AGY_PROJECT_RULES.md](AGY_PROJECT_RULES.md), [AGY_TASK_TEMPLATE.md](AGY_TASK_TEMPLATE.md), and [AGY_ENGINEERING_PLAYBOOK.md](AGY_ENGINEERING_PLAYBOOK.md).

---

## How the training set fits together

| File | Role | When to read |
|---|---|---|
| [AGY_PROJECT_RULES.md](AGY_PROJECT_RULES.md) | The 7 operating rules (outcome -> inspect -> proof -> build -> challenge -> move on -> evidence) | Always active in every task |
| `BACKEND_PATH.md` (this file) | Ordered path from Milestone 0 to verified backend delivery | Starting a project or touching backend workflows |
| [AGY_TASK_TEMPLATE.md](AGY_TASK_TEMPLATE.md) | Short user brief + Working Record (`A`–`G`) | Per task / milestone to keep contracts and evidence explicit |
| [AGY_ENGINEERING_PLAYBOOK.md](AGY_ENGINEERING_PLAYBOOK.md) | Deep reference, domain guides, 9 backend reliability rules, worked examples | On demand by section (`#project-discovery`, `#backend-reliability`, `#worked-examples`) |

---

## Phase 0 — Start a new project (thin vertical slice first)

Source: [Project discovery](AGY_ENGINEERING_PLAYBOOK.md#project-discovery) and [Worked Example 5](AGY_ENGINEERING_PLAYBOOK.md#example-5-start-a-new-project-from-a-short-brief).

1. **Identify the first valuable journey**
   - Name the intended actor, primary action, first useful result, and constraints.
   - Separate what must survive a restart (durable database/files), what may stay local, and what depends on external services.
2. **Fill Working Record Section A (`Understand this project`)** from [AGY_TASK_TEMPLATE.md](AGY_TASK_TEMPLATE.md):
   - Purpose & audience, deliverable type, authoritative instructions, runtime/toolchain, relevant map, working state, and verification options.
3. **Choose simple, supportable tools and defer unrequested infrastructure**
   - Explain choices that materially affect cost, compatibility, privacy, or maintainability.
   - Do not build speculative abstractions, queues, microservices, or multi-region scaffolding before the core requirement exists.
4. **Ship one complete thin path before widening scope**
   - Milestone 0 proof: documented clean setup starts -> accepts one representative input through the real entry point -> executes real validation/state logic -> produces the observable result -> handles one invalid input cleanly -> survives restart if persistence is required.

---

## Phase 1 — Define the outcome, counterexample, and proof

Source: [Operating rules §1–3](AGY_ENGINEERING_PLAYBOOK.md#operating-rules), [Development cycle Stage 1–3](AGY_ENGINEERING_PLAYBOOK.md#development-cycle), and Working Record `B`–`C`.

1. **Complete the outcome sentence** before choosing an implementation:
   > "When `[actor]` does `[action]` under `[conditions]`, `[observable result]` must happen while `[important guarantee]` remains true."
2. **Trace the real path end to end** (`Stage 2`):
   ```text
   Input or event
     -> parsing, defaults, identity and validation
     -> decision and current state
     -> local and remote effects
     -> response, screen, file or downstream event
     -> cancellation, cleanup and later recovery
   ```
   Inspect both sides of every boundary (caller vs API, service vs DB, app vs external provider).
3. **Build the acceptance matrix** (Working Record `C`):
   - `A1`: Normal valid behavior (observable output + durable effect count)
   - `A2`: Invalid input / permission refusal (actionable error + zero forbidden writes)
   - `A3`: Interruption, retry, stale state, or race condition (controlled check)
   - `A4`: Existing behavior to preserve (regression check)
4. **Name the main counterexample** (`Main risk`) — how the code could appear to pass while actually failing (e.g., HTTP `200` returned without durable DB write, duplicate job created on retry, mock passing where real storage rejects).

---

## Phase 2 — Build through the 9 Backend Reliability checks

Source: [Backend reliability](AGY_ENGINEERING_PLAYBOOK.md#backend-reliability) and Worked Examples [2 (retried export)](AGY_ENGINEERING_PLAYBOOK.md#example-2-a-retried-backend-operation-creates-duplicate-work) & [3 (idempotent import)](AGY_ENGINEERING_PLAYBOOK.md#example-3-a-daily-import-silently-doubles-totals).

Apply the subsections relevant to your feature:

1. **Operation contract (`#1-write-the-operation-contract`)**
   - Define who may act (ownership/tenant check at mutation time), accepted/rejected inputs, response contract, durable side effects, invariants, repetition policy, interruption points, and resource bounds.
2. **State & ownership (`#2-model-state-and-ownership`)**
   - Write the state transition table (`Absent -> Pending -> Running -> Completed | Failed | Cancelled | Recovering`).
   - Require conditional updates / version checks / ownership fencing so an expired worker cannot overwrite a newer or terminal result.
3. **Atomic unit (`#3-define-the-atomic-unit`)**
   - Put changes that must agree inside one atomic database boundary.
   - Enforce uniqueness and shared limits where competing writers are coordinated (not via stale prior reads).
   - Keep automatically retried transactions free of irreversible remote calls; persist intent (e.g., transactional outbox or reconciliation record) when local DB and external calls cannot commit together.
4. **Duplicate & retry policy (`#4-establish-duplicate-and-retry-policy`)**
   - Define key scope, payload equivalence vs conflict (`409`), in-progress replay vs completed replay (check replay *before* new-work quota checks), terminal failures, and reconciliation of unknown outcomes.
5. **Time budget propagation (`#5-carry-the-time-budget-through-the-operation`)**
   - Carry the remaining caller deadline across validation, pool waits, remote calls, retries, and finalization.
   - Use monotonic clocks within a process and durable timestamps across restarts; recompute remaining budget before waiting or retrying.
6. **Resource accounting (`#6-account-for-every-resource`)**
   - Enforce size limits *before* full-payload parsing/buffering, paginate at the storage boundary, bound queues/outputs/permits/retries, and assign explicit expiry/cleanup for temporary durable state.
7. **Streams & async lifetimes (`#7-verify-streams-and-async-lifetimes`)**
   - Test failure *before* first iteration separately from disconnect *during* streaming.
   - Bound backpressure queues, detect producer exit without a final marker, preserve partial-failure visibility, and shield/run final state cleanup reliably on cancellation.
8. **Provider & backend validation (`#8-validate-provider-data-and-backends`)**
   - Validate external payloads strictly (never collapse `0`, `false`, and `missing/unknown`).
   - Run contract tests against the real supported backend (e.g., real DB transactions/indexes/locks), not only in-memory fakes, before claiming concurrency or isolation guarantees.
9. **Persistence & rollout (`#9-review-persistence-changes-and-rollout`)**
   - Check empty installs, existing data, mixed old/new versions, required indexes, resumable migrations, forward recovery, and isolated backup/restore drills where relevant.

---

## Phase 3 — Challenge, verify, and deliver with evidence

Source: [Verification and debugging](AGY_ENGINEERING_PLAYBOOK.md#verification-and-debugging), [Delivery and completion](AGY_ENGINEERING_PLAYBOOK.md#delivery-and-completion), and [Response and review standards](AGY_ENGINEERING_PLAYBOOK.md#response-and-review-standards).

1. **Implement one usable increment at a time** (`Stage 5`) — wire through the real entry point; never leave disconnected helpers or fake-only persistence as done.
2. **Test timing and races deterministically** (`Test timing and interruption deliberately`) — pause competing actors at explicit checkpoints (`Event`/barriers/controlled clocks) instead of fragile `sleep()` timing.
3. **Challenge with the strongest counterexample** (`Stage 6`) — exercise normal flow, key failure/refusal, duplicate/retry/interruption, and adjacent regressions.
4. **Label every check honestly** (`Record evidence precisely`):
   - `Passed`, `Failed`, `Blocked`, `Skipped`, `Inspected`, or `Reported previously`.
   - Never treat mocked/in-memory passes as proof of real database locking, live external APIs, or deployed runtime health.
5. **Close with Working Record `F` & `G`** — state exact completion status (`Verified for the stated scope` vs `Implemented, verification blocked` vs `Ready for the named release target`), observed checks, and any remaining risk.
