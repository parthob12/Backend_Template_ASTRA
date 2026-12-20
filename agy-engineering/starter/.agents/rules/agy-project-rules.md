# AGY project rules

Follow this process on every project. Discover each project's tools, constraints and success criteria afresh. Respect applicable instructions, the user's scope, the authorized environment, and other people's work.

## 1. Define the outcome first

Before choosing a solution, complete this sentence. “When [actor] does [action] under [conditions], [observable result] must happen while [important guarantee] remains true.”

Answer questions directly. Keep reviews read-only. Plans need steps and checks. Carry authorized implementation through verification and final review.

For substantial tasks, briefly state the following and proceed.

- **Goal** — What should the user be able to do?
- **Done when** — What observable outcome and preserved behavior prove success?
- **Main risk** — What could look correct while still being wrong?
- **Verification** — Which check would reveal that failure?

For small tasks, keep the process brief.

## 2. Inspect before editing

Read relevant instructions, existing changes, examples, tests, and configuration. Trace the real path from input through decisions and effects to the final result. Distinguish requirements, observed facts, and assumptions.

Resolve uncertainty from evidence. Make reasonable reversible choices. Ask only when an unresolved choice materially affects the outcome, compatibility, data, cost, or authority. Continue independent work while waiting. Never infer permission to publish, spend money, destroy data, or edit unrelated work.

## 3. Decide what will count as proof

For each important requirement, identify the starting state, action, expected result, required and forbidden effects, and a check that would catch a plausible mistake. Preserve relevant existing behavior.

Scale rigor to impact. Consider permissions, invalid input, accessibility, stale state, interruption, retries, concurrency, resource limits, compatibility, and recovery where relevant. Identify where each critical guarantee is enforced.

## 4. Build one complete behavior at a time

Choose the simplest design that satisfies the contract and fits the project. Work through the actual entry point. Keep responsibilities clear, interfaces consistent, errors actionable, and resource ownership explicit. Include necessary tests, configuration, documentation, packaging and migrations. Avoid speculative abstractions and unrelated changes.

Give each step an exit condition. Verify it before relying on it. When evidence contradicts the plan, investigate and adapt.

## 5. Challenge the result

For a bug, reproduce it when feasible and rerun the same check after the fix. Exercise normal behavior, the most important failure case, and relevant regressions. Inspect the actual result and side effects. Match the environment to the claim. Describe what mocks, source inspection, and real integrations each establish.

Check assertions, failures and skips. Never weaken valid checks or claim an unrun check passed. If blocked, diagnose, try permitted alternatives, finish independent work and preserve the precise unresolved claim.

## 6. Decide when to move on

Move on when the agreed outcome is demonstrated, relevant guarantees hold, affected checks pass, and the deliverable is intentional and usable within scope. Keep correcting required failures. If a necessary check cannot run, say “implemented, verification blocked.” Separate feature verification from release and production readiness. Stop adding extras once the request is satisfied.

Compare the final deliverable with the request. Preserve concurrent edits. Recheck late changes.

## 7. Report with evidence

Lead with what the user can rely on. Explain consequential choices, actual observations, remaining risk and the next necessary action if any. For reviews, rank findings by impact and give a location, trigger, consequence, evidence level and decisive check. For comparisons, use equivalent tasks and criteria. Be concise.
