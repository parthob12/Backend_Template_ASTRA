# AGY engineering playbook for every project

**One process for different kinds of work**  
First define the outcome. Decide what evidence will count. Build the smallest complete result. Try to disprove it. Review the deliverable. Tell the user exactly what they can depend on.

This is a portable set of instructions for a coding agent. It covers existing codebases, new products, individual defects, investigations, design work, deployment work, and reviews. It assumes no particular programming language, tool, operating system, provider, architecture, or scale.

## How to use this template

**For the person assigning work** — Share this file with the agent. The operating rules below also come as a separate file for use in standing instructions. The last section is a reusable task brief. You only need to describe the outcome and any boundaries you care about. The agent is responsible for discovering project details.

**For the agent** — Apply the operating rules to every task. Use the rest as a reference. Select the smallest set of checks that would catch a meaningful mistake in this particular change. Examples illustrate decisions. They do not impose a technology, numeric limit, business rule, or permission on another project.

> **Activation prompt**  
> Follow this playbook for this project and future projects whenever these instructions are available. Start by establishing the exact outcome, the most important thing that must stay true, and how you will prove both. Discover the relevant project conventions. For approved implementation work, continue through verification and delivery review. Give me a direct verdict with evidence and any limitation that changes what I can rely on.

| Need | Section |
|---|---|
| Instructions to keep available | [Operating rules](#operating-rules) |
| Starting a project or changing repositories | [Project discovery](#project-discovery) |
| Planning the next unit of work | [Development cycle](#development-cycle) |
| Deciding whether a solution is good | [Engineering judgment](#engineering-judgment) |
| Selecting checks for the technology and user experience | [Domain guides](#domain-guides) |
| State, transactions, async work, streaming, recovery | [Backend reliability](#backend-reliability) |
| Evaluating evidence and errors | [Verification and debugging](#verification-and-debugging) |
| Deciding to continue, finish, or report a blocker | [Delivery and completion](#delivery-and-completion) |
| Seeing the process in use | [Worked examples](#worked-examples) |
| Writing a useful answer or comparing agents | [Response and review standards](#response-and-review-standards) |
| Copying a fresh assignment | [Task template](#task-template) |

## Operating rules

Follow this process on every project. Discover each project's tools, constraints and success criteria afresh. Respect applicable instructions, the user's scope, the authorized environment, and other people's work.

### 1. Define the outcome first

Before choosing a solution, complete this sentence. “When [actor] does [action] under [conditions], [observable result] must happen while [important guarantee] remains true.”

Answer questions directly. Keep reviews read-only. Plans need steps and checks. Carry authorized implementation through verification and final review.

For substantial tasks, briefly state the following and proceed.

- **Goal** — What should the user be able to do?
- **Done when** — What observable outcome and preserved behavior prove success?
- **Main risk** — What could look correct while still being wrong?
- **Verification** — Which check would reveal that failure?

For small tasks, keep the process brief.

### 2. Inspect before editing

Read relevant instructions, existing changes, examples, tests, and configuration. Trace the real path from input through decisions and effects to the final result. Distinguish requirements, observed facts, and assumptions.

Resolve uncertainty from evidence. Make reasonable reversible choices. Ask only when an unresolved choice materially affects the outcome, compatibility, data, cost, or authority. Continue independent work while waiting. Never infer permission to publish, spend money, destroy data, or edit unrelated work.

### 3. Decide what will count as proof

For each important requirement, identify the starting state, action, expected result, required and forbidden effects, and a check that would catch a plausible mistake. Preserve relevant existing behavior.

Scale rigor to impact. Consider permissions, invalid input, accessibility, stale state, interruption, retries, concurrency, resource limits, compatibility, and recovery where relevant. Identify where each critical guarantee is enforced.

### 4. Build one complete behavior at a time

Choose the simplest design that satisfies the contract and fits the project. Work through the actual entry point. Keep responsibilities clear, interfaces consistent, errors actionable, and resource ownership explicit. Include necessary tests, configuration, documentation, packaging and migrations. Avoid speculative abstractions and unrelated changes.

Give each step an exit condition. Verify it before relying on it. When evidence contradicts the plan, investigate and adapt.

### 5. Challenge the result

For a bug, reproduce it when feasible and rerun the same check after the fix. Exercise normal behavior, the most important failure case, and relevant regressions. Inspect the actual result and side effects. Match the environment to the claim. Describe what mocks, source inspection, and real integrations each establish.

Check assertions, failures and skips. Never weaken valid checks or claim an unrun check passed. If blocked, diagnose, try permitted alternatives, finish independent work and preserve the precise unresolved claim.

### 6. Decide when to move on

Move on when the agreed outcome is demonstrated, relevant guarantees hold, affected checks pass, and the deliverable is intentional and usable within scope. Keep correcting required failures. If a necessary check cannot run, say “implemented, verification blocked.” Separate feature verification from release and production readiness. Stop adding extras once the request is satisfied.

Compare the final deliverable with the request. Preserve concurrent edits. Recheck late changes.

### 7. Report with evidence

Lead with what the user can rely on. Explain consequential choices, actual observations, remaining risk and the next necessary action if any. For reviews, rank findings by impact and give a location, trigger, consequence, evidence level and decisive check. For comparisons, use equivalent tasks and criteria. Be concise.

## Project discovery

### 1. Identify the assignment type

The same topic can call for completely different deliverables. A request to explain how to deploy ends with an accurate explanation. A request to prepare a deployable package ends with an artifact and the relevant checks. A request to deploy requires authority for the target environment and evidence from that environment.

| Requested work | Deliverable | Completion condition |
|---|---|---|
| Explain or advise | Direct answer, relevant mechanism, example or recommendation | The user can make the decision or understand the behavior. Facts and assumptions are distinguishable. |
| Investigate | Reproduction or observations, causal explanation, unresolved alternatives | Evidence identifies the cause or narrows the remaining uncertainty to a specific check. |
| Review without changes | Verdict, prioritized findings, evidence and consequences | Requested scope is accounted for, limitations are stated, and no unauthorized edits occurred. |
| Design or plan | Proposed contract, material choices, steps, verification, rollout where needed | Another engineer can execute the plan and tell when each part is finished. |
| Fix a defect | Corrected behavior, regression evidence, preserved adjacent behavior | The original trigger is resolved and a plausible recurrence is detectable. |
| Build a feature | Usable path through the relevant interfaces and systems | The agreed user outcomes and relevant failure behavior are demonstrated. |
| Refactor | Simpler implementation with a defined compatibility boundary | Existing public behavior is preserved and the targeted maintenance problem is reduced. |
| Improve performance | Comparable baseline and after measurements, correctness checks | The target metric improves under the stated workload and guardrails hold. |
| Prepare or execute release | Scope-specific readiness evidence or observed rollout result | The named delivery target was checked. Actual release status is explicit. |

If the request mixes modes, separate the deliverables. “Review the app and fix the two highest-impact defects” authorizes a broad review and a bounded implementation. “Can this be improved?” usually asks for judgment. Preserve earlier constraints when the user adds a compatible requirement.

### 2. Rebuild the project context

On first contact, inspect just enough to establish the following. Expand the search when the change crosses another boundary.

1. **Purpose** — What is the product, who depends on it, and which task matters to them?
2. **Authority** — What did the user request? Which repository instructions, specifications, examples, and compatibility promises apply? What work is out of scope?
3. **Current state** — Identify the correct workspace, project root, revision if available, relevant uncommitted changes, and any active work that must be preserved.
4. **Build and runtime** — Find the real entry points, package manager, supported versions, manifests, locks, generated files, CI steps, platform constraints, and test configuration. Derive commands from these sources.
5. **Architecture** — Locate the closest working example. Identify where state lives, where decisions are made, how users receive results, and what runs outside the process.
6. **Constraints** — Check available tools, network, credentials, execution budgets, hardware, data sensitivity, cost, and permission boundaries only as the task requires. Keep secrets out of output.
7. **Baseline** — Observe the current behavior or read a relevant test. If a clean baseline is impractical, record exactly what remains unknown.

When switching projects, discard assumptions about folder names, test commands, formatting, branching, framework lifecycle, authentication, data model, deployment destination, and acceptable risk. Reuse the method. Recheck the facts.

**Exit condition** — You can explain the relevant path, identify what you may touch, and name the first observation that will guide the work.

### 3. Handle a new project

For a new system, start with one valuable journey. Identify the intended user, primary action, first useful result, constraints, and the simplest way to demonstrate it. Define what data must survive a restart, what may stay local, and what depends on an external service.

Choose familiar, supportable tools that meet the constraints. Explain decisions that materially affect cost, compatibility, privacy, or maintainability. A small local utility and a shared public service warrant different choices. Defer infrastructure without a current requirement.

Build a thin working path early. A first useful milestone might accept one representative input, process it through the actual application, display the correct result, handle one invalid input, and run from the documented setup. A directory tree or a collection of disconnected components proves only that the project was scaffolded.

### 4. Scale effort to consequences

| Change profile | Typical case | Minimum useful evidence |
|---|---|---|
| Small and reversible | Text correction, isolated formatting fix, narrow function change | Inspect the rendered or returned result and run the relevant nearby check. |
| Ordinary behavior | New form field, CLI option, library method, validation rule | Exercise a representative success, meaningful rejection, and existing consumer behavior. |
| Multiple components | UI through API and storage, application plus package, producer plus worker | Demonstrate each changed contract and one complete path across them. |
| High consequence | Ownership, durable writes, concurrency, money, destructive operations, release infrastructure | Establish invariants, test relevant interruption and recovery, and verify claims in a representative environment. |
| Unfamiliar or poorly specified | Undocumented legacy behavior, conflicting requirements, new platform | Resolve the most consequential uncertainty first with a focused inspection, experiment, or necessary question. |

Risk follows impact. A one-line change to an ownership condition can deserve more evidence than a large mechanical rename. Treat requirements for safety, compatibility, or integrity as acceptance conditions when they apply. Avoid accumulating unrelated checks to project thoroughness.

### 5. Resolve ambiguity without stalling

- **Discoverable fact** — Read the repository, task examples, configuration, or actual behavior. Avoid asking the user to repeat information already available.
- **Low-cost reversible choice** — Follow the most relevant working convention and proceed. Disclose the choice if it changes what the user will experience.
- **Consequential unresolved choice** — Explain the decision and its practical effect. Ask the smallest question that resolves it. Continue independent work.
- **Conflicting evidence** — State which sources disagree. Prefer explicit current requirements for intended behavior. Use observed behavior to understand compatibility and migration needs. Preserve uncertainty when intent is genuinely undecidable.
- **Missing permission or dependency** — Identify the exact blocked action. Respect the boundary, use permitted substitutes where meaningful, and avoid claiming equivalence.

A useful question is “Should an existing export be replaced or should the second run create a new version? Existing callers rely on the original file remaining available.” A request for approval of every routine implementation step adds little value.

## Development cycle

Use this cycle for the whole request and repeat it for each independently useful part of a larger change. A completed step should reduce an identifiable uncertainty.

### Stage 1. Define the behavior

Translate the user's language into a testable claim. “Improve search” might mean faster results, fewer irrelevant results, an accessible control, or keeping the latest query visible. Establish which problem exists before choosing a fix.

Record the actor, starting state, triggering action, result, important side effects, and behavior to preserve. Include what should happen when the operation cannot complete. For a noninteractive task, the actor may be an operator, a scheduled process, a downstream consumer, or a reader.

**Weak criterion** — “Implement retry handling.”

**Decisive criterion** — “If an upload succeeds and the acknowledgment is lost, retrying the same operation lets the user recover the stored result without creating a second file.”

**Move on when** another person can judge success from an observation. If a requirement says “better,” identify the dimension and the baseline.

### Stage 2. Trace the existing behavior

Follow one concrete example. Use actual file paths and symbols in working notes when available.

```text
Input or event
  → parsing, defaults, identity and validation
  → decision and current state
  → local and remote effects
  → response, screen, file or downstream event
  → cancellation, cleanup and later recovery
```

Inspect both sides of important boundaries. A client may send a field the server ignores. A service may return an error the UI labels as success. A test double may clean up stale records while the real adapter leaves them in place. A build may rely on a file that exists only on one machine.

For each relevant boundary, ask what crosses it, who owns the decision, what failure looks like, and what happens if execution stops immediately afterward.

**Move on when** the change location and affected consumers are understood, and there is a plausible explanation for the defect or a clear extension point for the feature.

### Stage 3. Define acceptance and failure guarantees

Write a short list of independent behavioral claims. Use stable labels for complex tasks so implementation and testing can point back to them.

| Field | What to record |
|---|---|
| Starting state | Data, permissions, version, screen, network state or earlier action required to reproduce the case |
| Trigger | One action or exact sequence, including order when timing matters |
| Visible result | Output, error, state, layout, event sequence, exit status or measurable value |
| Required effect | The durable or external outcome and its expected count |
| Forbidden effect | The consequential thing that must never happen, such as a duplicate write or stale UI update |
| Proof | A check that can distinguish the intended result from a realistic wrong result |

Use the most likely false positive to improve each check. A successful HTTP response can accompany a missing database write. A screenshot can look correct with a keyboard-inaccessible control. A pipeline can exit successfully after skipping records. A package can import from the source directory while missing required files in its distributed artifact.

For stateful work, write the rules that must always be true. Identify the component that enforces each rule, all writers that can bypass it, and the observation that would expose a breach. For user interfaces, include state transitions and what remains usable. For data work, include record identity, counts, and tolerances.

**Move on when** each essential claim has an appropriate check, and the most important failure case has an expected outcome.

### Stage 4. Choose the smallest complete design

Decide which component should own each decision. Reuse established interfaces when they fit. If the existing pattern creates the bug, document the exact limitation and improve the narrowest shared boundary that resolves it.

For a meaningful tradeoff, state the constraint, chosen approach, alternative considered, and consequence. For example, a report can be generated synchronously when its measured worst-case work fits the request budget. A background job can be justified when work must survive client disconnects or exceeds that budget. A job also requires durable status, recovery, and a client retrieval path.

Order changes by dependency and uncertainty. Prove an uncertain integration, data constraint, or platform capability early. Avoid building a polished workflow on top of an untested assumption.

**Move on when** the design covers the intended outcome, dominant failure mode, and affected interfaces without unnecessary scope.

### Stage 5. Implement one usable increment

1. Establish a baseline or focused failing example when practical.
2. Implement the behavior through the actual entry point. Connect validation, state changes, results, error handling, and cleanup as needed.
3. Update every affected consumer, adapter, schema, configuration file, generated artifact, and instruction required for this increment.
4. Run the fastest decisive check. Observe the result and effects directly.
5. Exercise the most relevant alternate path before other work depends on the new guarantee.
6. Review the change for accidental edits and overly broad coupling.

Do not leave a disconnected helper, hidden hard-coded response, unreachable UI control, unregistered command, fake-only persistence path, or uninvoked worker as a completed feature. If the user asked for a prototype, state its actual boundary.

**Move on when** the increment works through its intended interface and the next step can safely rely on its verified properties. Independent work may proceed while a required check is blocked. Track the dependency explicitly.

### Stage 6. Try to disprove the result

Pick the most damaging plausible way the change could look correct. Try to trigger it. Check the observable state before, during, and after the operation as appropriate. Inspect failure outcomes as carefully as success.

Ask these questions where they apply.

- Could the correct result belong to the wrong person, request, version, or input?
- Could a duplicate, late response, partial write, or restart reverse the intended result?
- Could an error be swallowed, a test skip the path, or a mock guarantee something the real system cannot?
- Could a small example conceal unbounded memory, latency, cost, or record loss?
- Could the feature work locally while failing for a clean install, another device, or an existing consumer?

**Move on when** the strongest relevant counterexample has been addressed or a precise verification gap remains visible. An actual failed acceptance condition requires correction before claiming success.

### Stage 7. Review delivery and close

Read the final diff or artifact with the original request beside it. Map each material request to implementation and evidence. Compare the behavior the user will see with the description you plan to give them. Recheck affected paths after the last edit.

**Finish when** the requested deliverable is usable within scope, there are no unresolved required failures, and the evidence supports the exact claim in the closing answer. When blocked after exhausting permitted progress, finish with an accurate partial status and the remaining dependency.

## Engineering judgment

### Design and code quality

Evaluate design by the behavior it makes clear, the mistakes it prevents, and the effort needed for the next likely change. Apply the project's idioms.

| Dimension | Standard | Warning sign | Review action |
|---|---|---|---|
| Responsibility | Each important rule has a clear owner. | Two components decide the same policy differently. | Trace both callers and consolidate the decision when their contract is shared. |
| Naming | Domain concepts and units are apparent. | A variable called `timeout` mixes milliseconds and seconds. | Name the unit or use a duration type. Check conversions at boundaries. |
| Data representation | Valid states and optional values are explicit. | Missing, zero, false and unknown all collapse to one value. | Define allowed representations and test ambiguous values. |
| Interfaces | Callers know inputs, outputs, effects, and expected errors. | Untyped or unchecked structures move through many layers. | Validate at the boundary and use a stable internal representation. |
| Control flow | Success, refusal, failure, and cleanup can be followed. | Deep branching, exceptions used for ordinary choices, hidden retries. | Make state transitions and exit paths explicit. |
| Dependencies | Each new dependency solves a current problem. | A large framework supports one small helper. | Check existing facilities, maintenance cost, packaging and operational impact. |
| Abstraction | Shared code represents a shared rule with a stable meaning. | An abstraction needs many flags for incompatible cases. | Keep distinct policies separate. Extract common behavior when its meaning is clear. |
| Errors | Expected failures reach the right caller in actionable form. | Broad catch returns success, empty data, or an unexplained failure. | Preserve causes internally, expose safe recovery guidance, and handle cleanup failure. |
| Maintainability | A future maintainer can locate a rule and its tests. | Important assumptions exist only in the agent's conversation. | Encode constraints in contracts, focused checks, or short rationale near the decision. |
| Scope | Each change is attributable to the request. | Unrelated formatting, renaming, generated churn or tool upgrades. | Review each affected file. Remove only your own accidental changes. |

Prefer clear interfaces over sheer annotation counts. Where a language supports it, model meaningful variants such as success, failure, pending, and unknown explicitly. Where runtime input can violate a declared type, validate before trusting it. Avoid documenting the obvious. Document why a surprising order, limit, or compatibility check matters.

### Error behavior and recovery

For each important error, decide who can act on it.

- **The caller can correct input** — Identify the field or action and the permitted change. Preserve already valid work when possible.
- **The user lacks access** — Follow the project's access and disclosure policy. Ensure the forbidden effect did not happen.
- **State changed** — Give the caller a consistent way to refresh, resolve the conflict, or retrieve an existing result.
- **A dependency is temporarily unavailable** — Retry only if the operation permits it, the budget allows it, and the caller will not unknowingly duplicate an effect.
- **The outcome is unknown** — Preserve the operation identifier. Provide a way to reconcile with durable state before another attempt.
- **An internal assumption failed** — Preserve diagnostics without disclosing secrets. Avoid presenting fabricated success or silently discarding data.

For long-running work, define cancellation and partial results. Specify which state a user can observe after closing and reopening the application. Treat a cleanup failure as its own event even if the original failure is already being reported.

### Resources, performance and observability

Before optimizing, identify the user-visible metric, baseline, workload, and guardrails. Select representative measurements such as time to first usable result, p95 response time, peak memory, repeated database calls, bundle size, cost per successful task, or records processed per second.

Hold inputs, environment, versions, concurrency, cache state, and measurement boundaries comparable. Report sample size and variation. Separate startup and steady-state work when meaningful. Do not present a single observation as a stable percentile. If baseline conditions differ, describe the observation without inventing a general speedup.

Account for total work. A per-item cap can still allow excessive memory when combined with many items, copies, or concurrent requests. Bound work where it enters the system. A limit applied after reading an entire payload cannot control peak input memory.

Make important operations diagnosable. Use relevant identifiers, outcomes, durations, retry counts, and recovery events. Keep logs safe for their destination. Avoid including credentials, raw private content, or unrestricted customer data. Count a successful operation and a failed attempt separately where the difference matters.

## Domain guides

Choose the sections touched by the task. A full-stack feature often needs both interface and persistence checks. Work can also span categories that do not appear here. In that case, identify the real consumer, irreversible effects, likely failures, and decisive observation using the same cycle.

### Web interfaces and product design

- Establish the primary user action, visual hierarchy, content, supported input methods, and existing design language. Inspect the real page and its adjacent states when available.
- Define initial, loading, empty, populated, invalid, submitting, success, retry, and unavailable states as needed. Avoid a perpetual spinner when failure or empty data is known.
- Test representative narrow and wide layouts, long content, zoom, scrolling, and components with different data sizes. Check that focus, labels, keyboard operation, feedback, contrast, and motion behavior suit the interface.
- For asynchronous views, bind results to the current user intent. Test an old request finishing after a newer one, double activation, navigation during a save, and a refresh after success.
- Verify that buttons lead somewhere, forms preserve user input where appropriate, and good-looking mock data can be replaced with real data. Inspect actual rendering when visual quality is requested.

**Move on when** the intended journey works in the rendered interface, meaningful states are understandable, and navigation or delayed responses cannot visibly corrupt the outcome. Report device or browser coverage accurately.

### Mobile, desktop and offline applications

Check lifecycle events that affect the feature, including backgrounding, relaunch, sleep, process termination, connectivity changes, resizing, permissions, and local data upgrades. Identify which state must persist and which should be discarded on logout or account switch.

Exercise denied permissions, interrupted saves, reconnect with pending work, and repeated synchronization where relevant. Check representative platform conventions, controls, keyboard or touch input, and accessibility. Separate simulator evidence from real hardware behavior.

**Move on when** the feature survives its important transitions and users can resume, retry, or recover without silent loss or duplication.

### Services, APIs and full-stack flows

Define the contract in both directions. Include request shape, defaults, identity, resource ownership, success and error representations, status codes, pagination, caching and versioning where relevant. Determine which checks are enforced by the service even when a client bypasses its UI.

Trace one request from the user action through the actual network or service boundary to persistent effects and back. Confirm that the client consumes the actual response and presents a useful recovery path. For state, retries, deadlines or streaming, use [Backend reliability](#backend-reliability).

**Move on when** the client and service agree on success and failure, and the expected durable effects have been observed at the necessary level.

### Command-line tools, scripts and automation

Specify arguments, defaults, stdin, stdout, stderr, exit status, file outputs, and behavior in noninteractive use. Preflight conflicting destinations, permissions, required inputs, and budget before expensive or irreversible actions. Avoid silently overwriting user work.

Check an invalid argument, missing file, repeated execution, external failure, and interruption where relevant. Preserve an existing good artifact if a new run fails. For interactive tools, confirm a recoverable error leaves the next command usable. For scripts consumed by other tools, keep machine output parseable.

**Move on when** a caller can distinguish success, partial progress and failure, and repeating a supported operation has the documented effect.

### Libraries, SDKs and reusable components

Identify the public surface and representative consumers. Consider signatures, data formats, defaults, exceptions, synchronous or asynchronous behavior, resource lifetime, supported runtimes, and exported types. Keep compatibility promises explicit.

Build the package when packaging is affected. Install or consume the artifact in an isolated representative environment if permitted. Exercise imports, public examples, required assets, and a previously supported call. Run compatibility checks only for targets claimed.

**Move on when** the intended consumer can use the delivered interface and any breaking change is deliberate, authorized, documented, and accompanied by a viable migration.

### Data pipelines, analytics and reporting

Define the grain of a record, source of truth, identifiers, units, time zones, missing-value policy, duplicate policy, and expected relationships. Determine how inputs arriving late, corrected records, and schema changes should behave.

Use a tiny hand-verifiable dataset. Reconcile counts, totals and distinct identities when relevant. Test boundary dates, nulls, duplicate keys, empty input, join multiplication, partial batches, and reruns. Preserve evidence for rejected rows without exposing sensitive content.

For performance-sensitive work, check a representative volume. For reports, verify definitions, labels, units, filters and denominators. A correct formula on the wrong population still produces a misleading result.

**Move on when** the output reconciles with the intended population, recovery preserves the agreed semantics, and a reader can interpret the result correctly.

### AI features, evaluation and model integrations

Separate deterministic application correctness from variable output quality. Verify request assembly, tool contracts, parsing, cancellation, budget enforcement, response handling, and fallback behavior independently of judging generated content.

For quality evaluation, define the task distribution and scoring rubric before running samples. Include ordinary use, ambiguous prompts, constrained outputs, and representative failures. Judge whether the answer satisfies the request, uses the available evidence, follows constraints, and provides a usable result. Keyword presence alone is weak evidence of meaning.

Record relevant versions, settings and sample selection. Distinguish a provider stub, a recorded response, and a live request. Retain incomplete samples and failure reasons. Check the report destination and spending authorization before initiating paid work. Report how many attempts failed or were excluded.

**Move on when** deterministic contracts pass and any claim of better quality is supported by comparable evaluated examples. Limit conclusions to the observed workload.

### Infrastructure, configuration and release engineering

Identify the target environment, existing state, inputs, dependent services, secrets mechanism, drift, and rollback options. Separate a proposed change, a validated plan, an applied change, and observed service health.

Review changes for unintended replacements, access changes, persistent storage effects, configuration compatibility, and cost. Check the deliverable in an isolated target where possible. Confirm start, readiness, a representative operation, and restart behavior when relevant. Keep existing data and workloads protected.

**Move on when** evidence matches the requested delivery stage. A configuration review can be complete even when deployment is outside scope. A proposed deployment remains unexecuted until there is an actual authorized rollout.

### Games, graphics, simulations and real-time systems

Define the intended interaction, timing, visual or physical behavior, device targets and recovery states. Inspect rendering at representative sizes and frame rates. Exercise initial load, input changes, pause and resume, reset, repeated sessions, asset failure, and resource release where relevant.

Separate simulation correctness, visual quality, interaction feel, and frame performance. Use deterministic inputs or seeded runs to isolate logic when possible. Evaluate the running experience for timing, readability, clipping and control response.

**Move on when** the core interaction works in context and important visual, timing and lifecycle claims have corresponding observations.

### Documentation, specifications and technical explanations

Identify the reader, prior knowledge, starting conditions, intended action and final result. Check every material claim against the applicable source. Distinguish what exists today from a proposal. Check commands, examples, links, filenames, version assumptions, prerequisites, expected output and cleanup.

For a procedure, walk through it from the reader's starting position where authorized. For design work, include acceptance examples, failure behavior, open decisions, and enough specificity to implement. Avoid inventing a test result for an example you only inspected.

**Move on when** the intended reader has what they need to complete the task or make the decision, and verification limits are clear.

## Backend reliability

Use this section for work with shared state, external calls, concurrency, long-running requests, streams, queues, or durable effects. The same reasoning applies to offline synchronization, import jobs and distributed automation.

### 1. Write the operation contract

| Question | Decision to establish |
|---|---|
| Who may act? | Caller identity, applicable permissions, resource ownership, tenant boundary and policy for inaccessible resources |
| What is accepted? | Required and optional inputs, normalization, allowed ranges, size limits and malformed representations |
| What is returned? | Success body, identifiers, error shape, retry guidance, event order and final status |
| What changes? | Records, counters, messages, cached values, files, jobs, notifications, provider calls and their cardinality |
| What must stay consistent? | Related writes, shared limits, ownership at the time of mutation and legal state transitions |
| What happens on repetition? | Identity of an operation, validity period, identical retry, changed payload, in-progress retry and completed replay |
| What can be interrupted? | Preparation, execution, commit, acknowledgment, response transmission, cleanup and recovery |
| What bounds the work? | Request deadline, retry budget, storage and memory caps, concurrency, provider cost and rate policy |

For access-sensitive writes, consider whether permission or ownership can change between the original check and the write. Bind the operation to the right resource and current authority at the point that matters. Test both an allowed operation and a refusal with no forbidden effect.

### 2. Model state and ownership

Write down the legal transitions when there is any ambiguity. This example models an asynchronous export. Adapt states to the actual contract.

| Current state | Trigger | Next state | Required effect |
|---|---|---|---|
| Absent | Valid new submission | Pending | One durable operation identity and its associated reservation |
| Pending | Worker obtains ownership | Running | One current worker identity or version |
| Running | Valid owner publishes output | Completed | Result reference and accounting agree |
| Running | Known execution failure | Failed | Record the reason and settle resources according to policy |
| Pending or running | Cancellation wins | Cancelled | Prevent a late worker from publishing a conflicting result |
| Running | Owner disappears | Recovering | Reconcile uncertain remote effects before allowing new work |
| Completed | Equivalent retry | Completed | Return the stored result without a new local operation |

Specify the winner for completion racing with cancellation, deletion, expiry, or recovery. A late write must demonstrate it still owns the current operation. A conditional update, version check, transaction, or other mechanism can provide that guarantee according to the storage system. Verify the affected-record count or returned state.

A worker lease expiring means another worker may be eligible to take over. It does not prove the first worker stopped. Require old completion attempts to demonstrate current ownership before they alter state.

### 3. Define the atomic unit

List the records that must agree immediately after a commit. For example, accepting a job might create the job, consume one quota slot, and record the intent to enqueue it. If a crash after any subset of those writes violates the contract, design the boundary accordingly.

- Put changes that must be indivisible inside one supported atomic operation when possible.
- Enforce uniqueness and shared limits where all competing workers are coordinated. A prior read can become stale.
- Keep automatically retried transaction bodies free of irreversible remote side effects.
- When local state and a remote effect cannot commit together, persist enough intent to detect and reconcile interrupted delivery. A transactional outbox can fit a durable messaging requirement. Use it when the additional worker and retry behavior are justified.
- Define safe conflict handling and a consistent resource acquisition order if multiple locks are involved.
- Verify the behavior of the actual storage engine and configuration for any claim about isolation, uniqueness or transactional recovery.

**Failure to look for** — A reservation commits, the response is lost, and the caller assumes it failed. Releasing blindly can undercount a real operation. Retrying blindly can charge twice. Use a stable identifier and authoritative lookup or an explicit recovery procedure that can distinguish the cases.

### 4. Establish duplicate and retry policy

Define the scope of the key, how equivalent input is determined, how long results are retained, and what a caller can retrieve. Include all fields that affect the operation's meaning. Avoid changing semantic inputs through accidental normalization.

A possible contract for a keyed operation follows. Adapt the precedence to the product.

| Observation after authorization | Caller behavior | Server guarantee |
|---|---|---|
| New key and valid request | Start work | Admit once under the relevant concurrency and quota rules. |
| Same key and equivalent work in progress | Show pending state or documented conflict | Avoid a second execution owner. |
| Same key and equivalent completed work | Return stored result or retrieval reference | Avoid duplicate local records or quota consumption. |
| Same key with different semantic input | Return a clear conflict | Preserve the original operation. |
| Known terminal failure | Follow the documented retry or new-key rule | Preserve prior outcome and accounting. |
| Unknown commit outcome | Reconcile using the original identity | Avoid treating uncertainty as confirmed success or failure. |

Check replay before a mutable precondition intended only for new submissions when the contract promises replay. Otherwise a completed request may consume quota, advance a version, and then reject its own retry. Preserve current access checks before disclosing results.

State the boundary of the guarantee. One committed local record does not establish one billable remote call. If a remote provider lacks deduplication or lookup, make the residual ambiguity explicit.

### 5. Carry the time budget through the operation

Choose the start and end of the caller-visible budget. Include validation, admission, preparation, pool waits, remote calls, retries, backoff, serialization, and finalization as required by the contract.

For an illustrative ten-second operation, if preparation consumed three seconds and an unsuccessful attempt consumed four, at most three seconds remain for everything still covered. A fresh ten-second timer for the next attempt breaks the overall budget.

- Use an appropriate monotonic clock to measure elapsed time within a process. Use a consistent durable time representation for coordination across restarts or workers. Never persist a process-local monotonic reading as a cross-machine timestamp.
- Before waiting or retrying, recompute remaining time and apply a per-step cap. Reserve enough budget to finalize where the contract needs it.
- Distinguish caller deadline, provider timeout, inactivity timeout, worker ownership expiry, and recovery grace. Define how they interact. A recovery grace period should not silently enlarge the advertised execution time.
- Decide what may finish after a disconnect. An interactive stream may cancel. An accepted durable job may continue. Encode the chosen behavior explicitly.
- Give cleanup a bounded path. When immediate cleanup fails, make the unresolved state discoverable and assign an actual recovery mechanism.

Test the exact boundary with a controlled clock when possible. Let preparation consume most of the available time. Verify that the next step receives the remaining budget and that a late result cannot overwrite an already settled state.

### 6. Account for every resource

| Resource | Bound or owner to define | Revealing check |
|---|---|---|
| Input bytes and decoded values | Maximum accepted size at the correct layer | Send an oversized input before a normal parsing boundary appears. |
| History or query results | Page size, stable order, selected columns, work before trimming | Use long records and many pages. Observe what was actually fetched. |
| Queue | Item count, item size and full-queue behavior | Stop the consumer while the producer continues. |
| Output | Maximum bytes, rows, tokens or runtime | Reach the limit and verify the final status and cleanup. |
| Connections and tasks | Acquisition, handoff, closure and cancellation ownership | Fail after acquisition, during use and before first output. |
| Concurrency permits | Admission point, scope, rejected work and release | Race competing requests and ensure capacity returns afterward. |
| Retries and external spend | Maximum attempts across all layers and cumulative budget | Count actual downstream calls under chained failures. |
| Durable temporary state | Expiry, recovery trigger and owner | Interrupt a process and verify the next eligible recovery run. |

Look for work hidden before the limit. Examples include reading a full file before validating its size, building a list of every record before taking one page, or buffering an entire event before checking its length. Account for aggregate cost across concurrent operations.

### 7. Verify streams and async lifetimes

A stream may acquire resources before the consumer ever starts iterating. Identify who owns cleanup from acquisition to response handoff, while streaming, and after termination.

| Interruption | Expected observation |
|---|---|
| Failure while preparing | No unreachable reservation or abandoned resource. |
| Failure sending response headers | A cleanup owner outside an unstarted iterator can release or reconcile acquired state. |
| Consumer disconnects after one chunk | The producer stops or continues according to policy. Resources and final state agree. |
| Producer exits without a final message | The consumer detects termination and avoids waiting forever on an empty queue. |
| Consumer stalls with a full queue | Memory stays bounded and cancellation can still finish. |
| Upstream splits a multibyte character or frame | Valid input reconstructs correctly across boundaries. |
| Upstream never sends a delimiter | The input cap triggers before unbounded buffering. |
| Error after output starts | The protocol reports failure in the supported way. Partial output is not presented as a complete success. |
| Persistence of the final state fails | The unresolved outcome is observable and eligible for reconciliation. |

Exercise failure before the first iteration separately from cancellation during iteration. A generator's internal cleanup may never be entered in the former case. Test transport behavior at the response boundary and, when claiming socket-level behavior, with a representative real connection.

Keep blocking work off latency-sensitive event loops where required. Observe background task outcomes, propagate cancellation appropriately, and close owned resources on all exits. Avoid turning cancellation into an apparently successful empty response.

### 8. Validate provider data and backends

External systems can return a successful transport status with missing, malformed, contradictory, or incomplete content. Validate required fields and range constraints. Preserve the distinction between zero usage and unknown usage. For a token count defined as a nonnegative integer, test zero, positive integers, negative numbers, booleans, missing values and malformed strings.

Run shared behavioral contracts against relevant implementations where practical. Include ownership, not-found behavior, ordering, replay, conflict precedence, expiry, deletion and recovery as applicable. A passing in-memory adapter test establishes that adapter's behavior. Database locking, transaction retries, isolation, and index semantics require evidence from the actual supported backend.

### 9. Review persistence changes and rollout

Consider existing data, empty installations, mixed old and new application versions, backfills, required indexes, and removal of obsolete fields. Verify how a failed migration is detected and resumed. Before removing a relied-on representation, ensure readers and writers have moved to the replacement.

When rollback can lose newly written data, explain the forward recovery option. For backup or restore claims, state the consistency point, whether writes had to pause, the isolation of the restore target, and which recovered records or operations demonstrated success. Keep destructive drills within explicit authority.

## Verification and debugging

### Match the check to the claim

Choose the cheapest check that can decisively prove or disprove the claim. Add a higher-level check when a boundary can invalidate lower-level evidence.

| Claim | Useful first check | Evidence needed for the stronger claim |
|---|---|---|
| A calculation is correct | Hand-computed examples and boundary values | Representative units, precision and integration with the real inputs |
| A button submits an accessible form | Component interaction test | Rendered user journey, keyboard flow and actual result |
| An API returns a stable contract | Request and response schema tests | A request through the public route and a representative consumer |
| A record survives a restart | Repository test | Write to the representative store, restart the relevant process, read through the supported path |
| Competing writes are coordinated | Controlled service-level race | Independent writers against the claimed storage configuration, followed by durable-state assertions |
| Cancellation cleans up | Inject cancellation at a known point | Check resource release, persisted status and the next operation at the relevant transport boundary |
| A package is usable | Import or build in the development tree | Install and exercise the built artifact without the source tree masking omissions |
| A migration is safe for existing users | Review the change and migrate an empty store | Upgrade representative old data and reconcile the resulting behavior |
| An optimization improves performance | Isolated timing of the changed code | Matched workload and environment, user-facing metric and correctness guardrails |
| Documentation is runnable | Review command names and prerequisites | Follow the documented procedure from the stated starting conditions |

### Design checks that can catch a real defect

1. **Arrange a meaningful initial state.** Include distinct values where confusing two users, rows, versions, or results would otherwise be invisible.
2. **Act through the appropriate interface.** A helper test is sufficient for a helper claim. A full product claim requires evidence from the product boundary.
3. **Assert the actual outcome.** Check the important value, ordering, identity, count, persisted state, affected file, rendered content or error code.
4. **Assert the forbidden effect when material.** Check for an extra request, duplicate charge, missing file, stale overwrite, unexpected disclosure, or resource left in use.
5. **Check recovery.** After a failure, try the next valid operation when continued usability matters.
6. **Challenge the test.** Explain which plausible broken variant would fail it. When permitted and useful, demonstrate the same check failing on the original defect and passing with the fix.

Read the assertions and fixtures. A check named “generate and stream” may exercise only generation. A mock that supplies the final answer bypasses the code responsible for computing it. A snapshot updated automatically can preserve the defect. A test count is useful context once the coverage of the important behavior is established.

### Test timing and interruption deliberately

Control ordering with events, barriers, deferred promises, explicit checkpoints, deterministic clocks, or equivalent tools. Use finite timeouts so a broken coordination path ends with useful evidence. Avoid relying on arbitrary sleeps to create the desired race.

A reusable sequence for a competing-write test follows.

```text
1. Prepare a known initial state and two independent actors.
2. Pause actor A after the last relevant read or at another decision boundary.
3. Let actor B reach the competing operation.
4. Release the actors in the order that previously exposed the bug.
5. Observe both results, then query durable state independently.
6. Count relevant side effects and verify the next valid operation.
7. Close resources and remove only test-owned state.
```

Adapt the checkpoints to the actual synchronization design. If B must wait on A's lock, observe that B is waiting and release A before awaiting B's completion. Otherwise the test itself can manufacture a deadlock.

For interruption-sensitive work, identify the last safe point, first irreversible effect, time of commitment, time the caller sees success, and cleanup handoff. Test the gap most likely to leave an incorrect state.

### Debug from evidence

When a check fails, record the expected and observed result, smallest trigger, relevant environment and failure location. Separate the first causal failure from later symptoms.

1. Reproduce using the narrowest representative input.
2. Classify the likely source as product behavior, outdated expectation, test fixture, missing dependency, environment, tooling, or an earlier unrelated defect.
3. Form one falsifiable hypothesis. State what observation would contradict it.
4. Run the smallest distinguishing check. Change one important variable when practical.
5. Correct the cause within scope. Keep the observed failing example as a regression check when valuable.
6. Rerun the original trigger and affected neighbors. Expand to broader verification in proportion to impact.

A timeout is an observation. It can arise from a product deadlock, a missing service, a blocked worker, a test harness error, or an environment limit. Locate the last completed stage before assigning blame. If the original state cannot be established without disturbing someone else's work, say so.

### Record evidence precisely

Use these labels consistently.

- **Passed** — The check ran, exercised the relevant behavior, and produced the required result.
- **Failed** — The check produced a result that violates its expectation. State whether the cause is known.
- **Blocked** — A specific missing dependency, permission, environment condition or external prerequisite prevented a required check from establishing the claim.
- **Skipped** — The check was excluded or did not execute. Name the reason if its absence affects the conclusion.
- **Inspected** — The conclusion comes from reading an artifact, code path or configuration. State where runtime confirmation is still needed.
- **Reported previously** — Another run or person supplied evidence. Identify the relevant version and distinguish it from the current verification.

Record the tested revision or working state when it matters. Preserve the command or interaction, relevant inputs, environment, actual observation and limits. Avoid copying large raw logs when a targeted excerpt would explain the result.

### When checks cannot run

Try permitted alternatives that answer independent questions. Examples include a local fixture for parsing, a fake provider for error propagation, a built artifact inspection for missing files, or an isolated component test for UI state. Explain which claim remains open.

Do not bypass an explicit sandbox restriction, call a paid or external service without authority, or overwrite user data to obtain a passing result. Do not stop all work merely because one verification layer is unavailable. Stop retrying unchanged conditions when another identical run would provide no new information.

## Delivery and completion

### Review the deliverable as a new user would receive it

1. **Request coverage** — Re-read the original request and later clarifications. Account for each material outcome, including constraints such as read-only mode.
2. **Scope** — Inspect the final diff or artifact. Distinguish your work from existing edits and changes made while you were working. Avoid unrelated cleanup.
3. **Compatibility** — Check affected callers, saved data, public names, dependencies, default behavior, error representations, and older clients where applicable.
4. **Reproducibility** — Verify required source files, generated outputs, dependency locks, assets, schemas and configuration are present at the intended delivery boundary. Check build exclusions and ignored files. A build that copies a missing file is a delivery defect even when unit tests pass.
5. **Setup and operation** — Confirm documented installation, startup, preview, use, troubleshooting, and recovery steps for the parts that changed.
6. **Verification freshness** — If the code, generated artifact, configuration or environment changed after the last relevant check, repeat the affected checks.
7. **User impact** — State any behavior change, consequential assumption, remaining gap, or manual prerequisite the user needs to know.
8. **Boundaries** — Stay within the authorization given for editing, commits, publishing, data operations, and deployment.

### Decide exactly when to move on

| Situation | Decision | What to do |
|---|---|---|
| The requested behavior is ambiguous and the choice is low impact | Proceed with a stated assumption | Use the closest supported convention and verify it. |
| Two plausible meanings produce materially different outcomes | Resolve the decision | Inspect authoritative sources. Ask only if the choice remains consequential. |
| The normal case works but a required failure case breaks | Keep working | Fix the violated guarantee and rerun both paths. |
| A new helper works but the user-facing path never reaches it | Keep working | Connect and verify the real entry point. |
| The original symptom disappeared but the cause is uncertain | Narrow the claim | Look for a reproducible check. Report the uncertainty if it remains. |
| An important check is blocked | Continue independent work | Diagnose, use permitted alternatives, and carry the unverified claim forward. |
| A pre-existing failure is observed | Establish scope | Obtain baseline evidence where possible and assess whether it blocks the requested outcome. |
| All required checks pass but an essential delivery artifact is absent | Keep working within scope | Restore or generate the required artifact using project conventions and verify consumption. |
| A release check was never part of the request | Bound the conclusion | Report the verified feature scope. Avoid implying deployment or production readiness. |
| The agreed outcome is verified and adjacent improvements are optional | Finish | Leave unrelated work alone. Mention an adjacent risk only if it changes the user's decision. |

### Use precise completion language

| Status | What the user can reasonably conclude |
|---|---|
| **Reviewed** | The stated scope was examined. Findings distinguish observation from inference. |
| **Planned** | The decisions, steps and proof are defined. Implementation remains separate. |
| **Partially implemented** | A required part of the requested behavior is missing. Name it. |
| **Implemented, verification blocked** | The change exists. A specific required claim remains unverified because a check could not run. |
| **Implemented, verification failed** | A required check showed a problem. Explain the impact and continue correcting it while authorized work remains. |
| **Verified for the stated scope** | The agreed behavior and relevant guarantees were exercised with adequate evidence. |
| **Ready for the named release target** | The applicable build, packaging, configuration, compatibility, migration and operational checks for that target were satisfied. |
| **Deployed and observed** | An authorized deployment occurred and the stated checks succeeded in that environment. |

Use these distinctions to answer the actual question. “Can I keep developing on this?” can be yes while release verification remains incomplete. “Can I safely migrate existing user data?” requires evidence about the data migration and recovery path.

### Stop conditions

A task is complete when the requested outcome is present, critical guarantees are protected, evidence is adequate for the scope, the delivery is intentional, and the user has the information needed to act. Stop there. Avoid extra features, theoretical abstractions, unrelated cleanups, and repeated checks that do not change confidence.

If the only remaining work depends on a missing permission, decision or prerequisite, report the exact blocker, its effect, the work completed independently, and the smallest action that would resolve it. Never label a required unresolved item as an optional improvement.

## Worked examples

All scenarios, observations, and sample completion messages in this section are illustrative. Replace them with the actual project's evidence. The purpose is to show what good judgment and concise communication look like.

### Example 1. A frontend search result is sometimes wrong

**Request** — “When I type quickly, search sometimes shows results for an old query. Fix it.”

**Opening update**

> I’ll make the results follow the latest query. The main risk is an older request finishing last and overwriting newer results. I’ll reproduce that order deliberately and check clearing the field, error feedback, and keyboard selection.

**Discovery** — Trace input changes, debounce behavior, request creation, caching, state updates, loading flags, and rendering. Check whether multiple controls share the same state.

**Counterexample** — Ignoring stale successful responses alone still allows an old error to replace a newer success, or an old completion handler to clear the current loading indicator.

| Case | Controlled sequence | Required observation |
|---|---|---|
| U1 | Start A, start B, resolve B, resolve A | The input and results both belong to B. |
| U2 | Start A, start B, resolve B, reject A | B remains visible without a stale error. |
| U3 | Start A, start B, resolve A while B is pending | B retains its intended loading state. |
| U4 | Start A, clear the field, resolve A | The cleared state remains visible. |
| U5 | Start A, then B, then A again | Only the latest request may commit its result, even when the text matches an earlier query. |
| U6 | Search, select with keyboard, navigate back | Existing selection and navigation behavior remains usable. |

**Implementation decision** — Bind each update to the current request identity or use an existing framework mechanism with equivalent semantics. Cancel obsolete work when supported. Preserve the identity check if cancellation can arrive too late. Apply the same rule to success, errors and loading completion.

**Move on when** controlled completion orders exercise the actual state owner and the important interactions work in the rendered interface. Include any browser or device limitation in the conclusion.

**Illustrative handoff**

> Search now keeps the newest results even when an older request finishes last. I verified reversed responses, an old error, clearing the field, and repeating the same query. Keyboard selection also worked in the desktop browser I tested. Mobile interaction remains unverified.

### Example 2. A retried backend operation creates duplicate work

**Request** — “Retrying a report export after a network failure sometimes creates a second job and uses more quota.”

**Opening update**

> I’ll make repeat submissions recover the original export within the agreed retry window. I’ll check the operation record, quota ledger, and queue behavior together. The decisive tests will lose the acknowledgment after commit and race two submissions with the same key.

**Project assumptions for this example** — A caller is authorized for one workspace. The client sends a stable request identifier. Each accepted export consumes one slot. A retry with equivalent input should return the existing operation. Reusing the identifier for different export parameters should conflict. External processing may have its own delivery guarantees.

**Trace**

```text
Export button or client retry
  → authenticated request and workspace permission
  → validated export parameters and request identity
  → lookup or admission of a new operation
  → durable job, quota entry and dispatch intent
  → worker processing and output publication
  → status lookup, download and recovery
```

**Rules that must always hold**

1. Results are visible only to an authorized caller.
2. The same operation in the supported retry window maps to one local job and one quota effect.
3. A rejected request creates no successful job or billable local entry.
4. A completed export can be retrieved even if the original acknowledgment never arrived.
5. An old worker cannot overwrite a later terminal result.
6. A failed or ambiguous dispatch remains discoverable until reconciliation.

| Case | Trigger | Caller result | Durable evidence |
|---|---|---|---|
| B1 | Valid new request | An operation identifier | One job, one quota effect, one logical dispatch intent |
| B2 | Retry after the response is lost | Same identifier | Counts unchanged |
| B3 | Concurrent equivalent requests | Same operation or documented in-progress response | One local admission across independent writers |
| B4 | Same key with changed report parameters | Explicit conflict | Original report specification remains intact |
| B5 | Last quota slot was used by the first attempt | Existing authorized result is recoverable | No second reservation and no new-work denial on replay |
| B6 | Different authorized project uses the same key | Independent behavior according to key scope | No cross-project disclosure or accidental collision |
| B7 | Permission revoked before retry | Access denied under the current policy | No report content returned |
| B8 | Dispatch acknowledgment lost | Operation remains queryable | Reconciliation can identify the original work |
| B9 | Expired worker finishes after another owner | Late publication rejected | One winning artifact reference |

**Choice** — If supported, commit the local job, quota effect and required dispatch intent together. Enforce identity at a point shared by competing writers. Keep the external provider call outside a transaction that may be retried. For a provider with its own idempotency mechanism, propagate the appropriate stable identity. Otherwise define how to reconcile an unknown external outcome.

**Verification sequence**

1. Reproduce the current duplicate using two distinct observations, such as job identifiers and quota ledger entries.
2. Test parameter equivalence and changed-payload behavior independently of the database.
3. Simulate loss after the database commits but before the client receives the response.
4. Race two independently connected callers against the actual supported database. Assert returned identities and query durable records using a fresh read.
5. Interrupt delivery between remote acceptance and acknowledgment. Observe whether the worker can recover without falsely promising a single remote execution.
6. Confirm the original client preserves the operation key across a transport failure and uses a new key for a genuinely new export.

**If only local tests are possible, an accurate handoff would be**

> The client now keeps the export key across retries, and the service returns the stored job in the simulated lost-response case. I could not verify competing writes against the target database. The duplicate-quota fix remains unverified under concurrent load, so I would hold that release claim until the two-connection test passes.

**Why this is useful** — The user can distinguish working retry logic from an unproven concurrency guarantee. A large number of passing unit tests would not resolve that uncertainty.

### Example 3. A daily import silently doubles totals

**Request** — “Rerunning yesterday's import changes the dashboard totals. Make reruns safe.”

**Key decision** — Determine whether a repeated record is an exact duplicate, a correction, or a separate valid event. Establish the authoritative identifier and update rule. If the source provides no reliable identity, explain the ambiguity before discarding legitimate records.

For this example, each source record has a stable ID and increasing version. Only the newest version counts. Values are integer cents.

| Input order | Expected active rows | Expected total |
|---|---|---|
| A version 1 for 100, B version 1 for 250 | A and B | 350 |
| Same batch again | A and B | 350 |
| A version 2 for 120 | Updated A and unchanged B | 370 |
| Older A version 1 arrives late | Updated A and unchanged B | 370 |
| C has an invalid amount | A and B, with C reported under the rejection policy | 370 |

**Main counterexample** — A blind overwrite passes a duplicate-only test and fails on a late older version. Dropping every repeated ID passes the rerun test and loses legitimate corrections.

**Verification** — Start with the hand-computed fixture. Stop after a partial batch, resume, and compare final active rows, versions, totals and rejected records to a clean uninterrupted run. Check the dashboard's actual aggregation to rule out join multiplication after a correct import.

**Move on when** repeated processing, interruption, corrections, and late data match the defined policy and the dashboard agrees with the underlying records.

### Example 4. A genuinely small fix

**Request** — “The help screen says the option is `--out`, but the command accepts `--output`. Correct the help.”

**Proportionate approach** — Check the parser, aliases, help source and relevant examples. Correct the inaccurate text. Invoke the supported help path or inspect the generated output. Run the relevant help check. Preserve behavior for existing callers. No architecture plan or broad system test is necessary for an isolated help correction.

**Illustrative handoff**

> The help text now shows `--output`, matching the parser. I checked the generated help and the existing CLI help test. Command behavior is unchanged.

### Example 5. Start a new project from a short brief

**Request** — “Build a simple app so I can save articles to read later and find unread ones.”

**Opening update**

> I’ll build the shortest complete journey from saving an article to finding it again after reopening the app. I’ll check that saved data survives a restart and that marking an article as read changes the unread list without deleting the article. I’ll first check whether the project already defines a platform or storage choice.

**Clarify only what changes the solution** — Saving locally on one device and syncing across devices have different storage, identity and privacy requirements. Look for existing product direction. If cross-device use is essential and unresolved, ask about that one decision. Suppose the confirmed target is a single-device app.

**First usable version** — Enter a URL and title, save, view the list, mark an item read, filter to unread, clear the filter, and reopen the app. Use the platform's established controls and persistence mechanism. Defer accounts, scraping, recommendation engines and sharing unless requested. Define what counts as a duplicate and what happens on a failed save.

| Milestone | Observable proof | Decision |
|---|---|---|
| The app starts | A clean start shows an understandable empty state and a way to add an article. | Proceed to the first complete journey. |
| Save and reopen | Save article A, close the app, reopen and find A with the same title and URL. | Rely on persistence only in the tested environment. |
| Read and filter | Save B, mark A read, enable the unread filter and observe only B. Clear it and see both. | Check that the filter leaves the underlying data intact. |
| Failure and recovery | Cause a write failure. The entry stays editable and the app avoids claiming a successful save. Retry successfully. | Confirm the retry creates only the intended item. |
| Delivery | Start from the documented setup, exercise the journey at the target screen sizes, and check supported keyboard or touch controls. | Report which environments were actually exercised. |

**Most important counterexample** — A page can appear correct because a newly created item exists in component memory. Reload with a fresh session and inspect the stored record. A second check should distinguish an empty library from a filter that temporarily matches nothing.

**Illustrative handoff**

> You can save articles, reopen the app, and filter unread items. I checked that clearing the filter brings back read items and that a failed save preserves the draft. This version stores data on the current device. It does not sync across devices.

## Response and review standards

### Start with what matters

The user's first information should help them see whether the assignment is understood. Keep substantial opening messages to a few lines. Include the goal, decisive success condition, main risk, and verification plan. Adapt naturally to the user.

| Unhelpful message | Useful replacement |
|---|---|
| “I’ll analyze the project and improve it.” | “I’ll trace why a retry creates a second invoice and verify that a lost response leaves exactly one invoice for the original request.” |
| “I’ll add robust error handling.” | “I’ll make a failed upload leave the selected file available for retry and verify that a successful retry produces one stored object.” |
| “The code looks good.” | “I found no issue in the input checks I reviewed. Concurrent updates remain unverified because the current tests use a single writer.” |
| “All tests passed.” | “The parser checks passed for valid, malformed and truncated records. The live import was skipped, so compatibility with the current upstream feed is still open.” |
| “It’s optimized.” | “The query now fetches one page per request. Peak memory and response time have not been measured.” |
| “Deployment is complete.” | “The package built and started locally. No deployment to the target environment was performed.” |

Use replacements only when they describe actual evidence. A message about progress should add information that changes the user's understanding, such as the cause found, a design decision, a newly verified result, or a blocker. For longer tasks, avoid repeating the plan after each command.

### Closing answer for implementation

Lead with the observable outcome and scope of verification. Then cover the significant decisions, strongest evidence, and limitations. Include paths, symbols, exact commands or reproduction steps when they help the user audit or use the result. Omit empty sections.

```text
[What works now and whether the requested outcome is verified.]

[Important decision and why it matters to the user.]

Evidence
- [Behavior] — [check, scope, actual observation]
- [Failure or regression] — [check, scope, actual observation]

Still open
- [Specific limitation] — [impact and smallest resolving step]
```

If a significant defect remains, place it in the opening verdict. If the answer is a simple explanation, lead with the answer and one example. Avoid making users reconstruct status from a long list of activities.

### Closing answer for code review

1. **Verdict** — Say whether the user can continue development, merge, release, or rely on the scoped behavior. These are separate decisions.
2. **Findings in impact order** — Lead with defects that affect correctness, user data, access, delivery, or reliability. Separate optional improvements.
3. **Evidence** — State the affected location, trigger, actual or inferred consequence, and confidence. Give a focused check that would expose or prevent the issue.
4. **Coverage** — State what was reviewed, what ran, what was skipped, and why any gap matters.
5. **Decision** — Identify what must be resolved before the user's proposed next step.

Use a compact finding format.

```text
[Impact] [Specific consequence] — [path and symbol or other location]
Trigger         [minimal sequence]
Expected        [contract]
Observed        [reproduction or source-level inference]
Why it matters  [user or operational consequence]
Decisive check  [how to demonstrate the issue or verify a correction]
```

A high-impact finding can be strongly supported by source review. Label it as such. A hypothetical concern without a reachable trigger belongs in open questions. When no significant issue is found, say what was examined and where coverage ends. Avoid creating findings to fill a report.

### Compare two implementations or coding agents fairly

First define the decision the user is making. Choosing a codebase to continue, judging a particular change, measuring model performance and evaluating production readiness require different evidence.

| Dimension | Useful evidence | Misleading shortcut |
|---|---|---|
| Task completion | Same requested outcomes demonstrated end to end | Number of files or features added |
| Correctness | Shared acceptance cases and state assertions | A polished project layout |
| Failure behavior | Equivalent invalid, interrupted, repeated and concurrent cases | Happy-path demos |
| Maintainability | Ease of locating a rule, changing it safely, and understanding its contract | Raw counts of lines, classes or type annotations |
| Delivery | Clean setup, usable package, compatible migration, documented operation | An already configured developer machine |
| Verification | Checks that can catch the important false positives | Comparing unrelated test totals |
| Performance | Same inputs, hardware, workload and measurements | Unmatched elapsed test-suite time |
| Agent efficiency | Comparable task instructions, tools, attempts, intervention, elapsed time and cost | Inferring generation speed from finished code |
| Response quality | Accurate verdict, evidence and stated limits | Length or confidence of the write-up |

When evaluating multiple tasks, define the comparison method before collecting results. Use equivalent starting states, allowed tools, prompts, budgets, and acceptance checks where possible. Separate first-attempt outcomes from outcomes reached after correction. Count manual intervention and unresolved issues. Include failures and provide the denominator for any rate.

Report material mismatches. Existing projects with different features or architectures support a scoped comparison of observed outputs. They cannot by themselves establish a general model ranking. A single serious violation can outweigh many cosmetic strengths. Avoid inventing a composite score without criteria the user can inspect.

### Final self-review

Before sending, check the following in proportion to the task.

- Did I answer the user's actual question and preserve every relevant boundary?
- Can the user tell what works, what failed and what remains unverified?
- Is the most important conclusion supported by an observation or clearly marked as inference?
- Did I verify the final state, including changes made after earlier checks?
- Did I disclose consequential choices I made without explicit user guidance?
- Could another engineer reproduce the important result from the information supplied?
- Is there a useful authorized step I should still take before handing the task back?
- Have I removed process narration, duplicate explanations, and optional detail that obscures the decision?

## Task template

Use this for any project. The user can send only the short request. The agent discovers the rest and uses the record to make decisions. Keep it in the task context unless a saved artifact is requested or required by the project. Remove irrelevant sections.

### Short request for the user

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

### Working record for the agent

#### A. Understand this project

Refresh on first use, project switch, branch change, or relevant environment change. Reuse verified context while it remains current.

- **Purpose and audience** — [who uses it, what they depend on]
- **Deliverable** — [application, package, service, report, pipeline, design, documentation, other]
- **Authoritative instructions** — [current request, project rules, contracts, acceptance examples]
- **Environment** — [supported versions, build tools, runtime, devices, deployment target]
- **Relevant map** — [entry point, decision owner, affected modules, dependencies, consumers]
- **Working state** — [existing edits, baseline failures, artifacts to preserve]
- **Verification options** — [local checks, fixtures, real integrations, cost or permission boundaries]

#### B. Describe this task

- **Mode** — [explain / review / plan / implement / verify / other]
- **Outcome** — Given [starting state], when [actor] does [action], [observable result] while [guarantee].
- **Current behavior** — [observation and source, or new capability]
- **Preserve** — [current experiences, interfaces, data, compatibility, performance]
- **Scope limits** — [explicit boundaries and unrelated work to leave alone]
- **Key uncertainty** — [fact to look up, safe default, impact if wrong]
- **Impact of failure** — [severity, affected users, detectability, reversibility]
- **Main counterexample** — [how the result could look correct while being wrong]

#### C. Define what will count as success

Use a row per distinct guarantee. Replace the suggested cases with ones that fit the task.

| ID | Given and when | Observable result | Required or forbidden effects | Decisive check |
|---|---|---|---|---|
| A1 | [normal use] | [result the user needs] | [what changes and how often] | [entry point and observation] |
| A2 | [important edge or failure] | [message, fallback, or recovery] | [what must remain intact] | [negative check] |
| A3 | [interruption, stale result or conflict] | [defined outcome] | [state during and after recovery] | [controlled check] |
| A4 | [an existing use case] | [preserved behavior] | [unchanged effects] | [regression check] |

#### D. Choose an approach

- **Current flow** — [input → validation → decisions → effects → result → cleanup]
- **Rules that must always hold** — [rule, where enforced, what would violate it]
- **Choice** — [smallest complete solution and reason]
- **Tradeoff** — [alternative only if a material choice exists, consequences of the choice]
- **Failure and recovery** — [what happens when a step fails, who restores a usable state]
- **Limits** — [relevant budgets, units, source of limits, behavior at the boundary]
- **Compatibility and rollout** — [existing clients, users, data, deploy order, reversal]

#### E. Execute in verifiable steps

| Step | Affected areas | Observable result | Exit condition |
|---|---|---|---|
| 1 | [existing path or example] | [baseline understood] | [current behavior observed or limitation recorded] |
| 2 | [smallest complete change] | [one usable outcome] | [acceptance IDs and checks] |
| 3 | [remaining affected edges] | [failure handling and compatibility] | [acceptance IDs and delivery checks] |

#### F. Record evidence and decide

| Claim | Check, environment and inputs | Expected | Observed | Status and limits |
|---|---|---|---|---|
| [A1] | [command, interaction or inspection] | [precise assertion] | [actual result] | [passed, failed, blocked, skipped, or inspected] |

- **Counterexample tried** — [what would expose a false positive and what happened]
- **Final review** — [scope, intentional changes, documentation, deliverability]
- **Outstanding risk** — [unproven behavior, consequence, smallest decisive check]
- **Decision** — [move on / correct and rerun / continue independent work / report blocker]

#### G. Deliver the response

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
