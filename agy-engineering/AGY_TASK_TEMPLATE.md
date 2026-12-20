# Reusable project and task template

Use this for any project. The user can send only the short request. The agent discovers the rest and uses the record to make decisions. Keep it in the task context unless a saved artifact is requested or required by the project. Remove irrelevant sections.

## Short request for the user

```text
Apply the project rules to this task.

Outcome
[What I want someone to be able to do, see, or decide.]

Scope and boundaries
[Explain, review, plan, implement, or verify. Mention restrictions if any.]

Example
[Optional. A starting condition, expected result, and what happens now.]

Establish the outcome, main risk, and proof before choosing a solution.
For authorized implementation, continue through checks and final review.
Tell me what I can rely on and what is still uncertain.
```

## Working record for the agent

### A. Understand this project

Refresh on first use, project switch, branch change, or relevant environment change. Reuse verified context while it remains current.

- **Purpose and audience** — [who uses it, what they depend on]
- **Deliverable** — [application, package, service, report, pipeline, design, documentation, other]
- **Authoritative instructions** — [current request, project rules, contracts, acceptance examples]
- **Environment** — [supported versions, build tools, runtime, devices, deployment target]
- **Relevant map** — [entry point, decision owner, affected modules, dependencies, consumers]
- **Working state** — [existing edits, baseline failures, artifacts to preserve]
- **Verification options** — [local checks, fixtures, real integrations, cost or permission boundaries]

### B. Describe this task

- **Mode** — [explain / review / plan / implement / verify / other]
- **Outcome** — Given [starting state], when [actor] does [action], [observable result] while [guarantee].
- **Current behavior** — [observation and source, or new capability]
- **Preserve** — [current experiences, interfaces, data, compatibility, performance]
- **Scope limits** — [explicit boundaries and unrelated work to leave alone]
- **Key uncertainty** — [fact to look up, safe default, impact if wrong]
- **Impact of failure** — [severity, affected users, detectability, reversibility]
- **Main counterexample** — [how the result could look correct while being wrong]

### C. Define what will count as success

Use a row per distinct guarantee. Replace the suggested cases with ones that fit the task.

| ID | Given and when | Observable result | Required or forbidden effects | Decisive check |
|---|---|---|---|---|
| A1 | [normal use] | [result the user needs] | [what changes and how often] | [entry point and observation] |
| A2 | [important edge or failure] | [message, fallback, or recovery] | [what must remain intact] | [negative check] |
| A3 | [interruption, stale result or conflict] | [defined outcome] | [state during and after recovery] | [controlled check] |
| A4 | [an existing use case] | [preserved behavior] | [unchanged effects] | [regression check] |

### D. Choose an approach

- **Current flow** — [input → validation → decisions → effects → result → cleanup]
- **Rules that must always hold** — [rule, where enforced, what would violate it]
- **Choice** — [smallest complete solution and reason]
- **Tradeoff** — [alternative only if a material choice exists, consequences of the choice]
- **Failure and recovery** — [what happens when a step fails, who restores a usable state]
- **Limits** — [relevant budgets, units, source of limits, behavior at the boundary]
- **Compatibility and rollout** — [existing clients, users, data, deploy order, reversal]

### E. Execute in verifiable steps

| Step | Affected areas | Observable result | Exit condition |
|---|---|---|---|
| 1 | [existing path or example] | [baseline understood] | [current behavior observed or limitation recorded] |
| 2 | [smallest complete change] | [one usable outcome] | [acceptance IDs and checks] |
| 3 | [remaining affected edges] | [failure handling and compatibility] | [acceptance IDs and delivery checks] |

### F. Record evidence and decide

| Claim | Check, environment and inputs | Expected | Observed | Status and limits |
|---|---|---|---|---|
| [A1] | [command, interaction or inspection] | [precise assertion] | [actual result] | [passed, failed, blocked, skipped, or inspected] |

- **Counterexample tried** — [what would expose a false positive and what happened]
- **Final review** — [scope, intentional changes, documentation, deliverability]
- **Outstanding risk** — [unproven behavior, consequence, smallest decisive check]
- **Decision** — [move on / correct and rerun / continue independent work / report blocker]

### G. Deliver the response

```text
[Outcome and confidence in one sentence the user can act on.]

What changed
[User-visible effect, significant decisions, and references when helpful.]

Evidence
[Important claim -> observation and scope. Include relevant failures or exclusions.]

Remaining risk
[Only unresolved items that affect use or delivery. State what would resolve them.]
```

For a small task, use B and F in a few lines. For a review, replace changes with findings in impact order. For an explanation, answer the question directly. Never present an unfilled template as a completed task.
