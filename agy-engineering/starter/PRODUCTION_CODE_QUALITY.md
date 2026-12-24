# Production code quality: a portable agent workflow

Use this guide when writing, reviewing or improving software. Keep it as an on-demand
reference; link it from project instructions instead of loading a long checklist into
every task. Existing project rules and the user's scope remain authoritative. Adapt
names, commands and examples to the actual project. This guide is a method, not a
claim of certification or production readiness.

## Put this guide where future agents can discover it

Copy this file into the project's `docs/templates/` directory, or link an accessible
shared copy from the project's instructions. Files outside a project are not generally
auto-discovered. A self-contained copy travels with the repository; an absolute shared
path works only for agents that can access that machine. Preserve existing project rules.

```bash
mkdir -p /path/to/project/docs/templates
cp /home/parth/templates/PRODUCTION_CODE_QUALITY.md /path/to/project/docs/templates/
```

Add a short pointer to the project's existing `AGENTS.md`, adapting the location:

```text
For implementation or quality reviews, read docs/templates/PRODUCTION_CODE_QUALITY.md
on demand. Apply its risk-based quality loop, retain project-specific rules, record
actual evidence and keep task/handoff notes restartable. Scale checks to the change.
```

Copy-ready invocation: “Apply the production code quality guide to this task. Establish
the observable outcome, strongest counterexample and decisive proof; complete authorized
implementation, checks, review and handoff. Report evidence and remaining uncertainty.”

## Start with one observable outcome

Read the project's instructions, current work record and feature map. Inspect the
working tree before editing. Preserve other people's changes. Follow the relevant
entry point through validation, decision logic, storage/external effects and cleanup;
expand discovery only when a dependency or observed failure requires it. Prefer targeted
file searches to scanning the entire repository. Record the current source commit and
baseline failures before changing behavior.

Describe success as “given this state, when this actor acts, this observable result
occurs while these guarantees hold.” Identify the strongest counterexample: another
user's object, a late response, a duplicate request, cancellation after an external
success, an old schema, an oversized input, or a real database boundary that a fake
accepts. Choose the smallest test that can distinguish correct behavior from that
counterexample. Select additional checks according to impact; a typo does not require
a deployment drill.

Write down decisions, reasons, tradeoffs, assumptions and evidence that a reviewer can
inspect. Do not request or expose private chain-of-thought. A useful decision record is
“Use a conditional update because generation finishes after releasing the database
lock; reject a stale revision, retain the original transcript, and test two workers.”

## The quality loop

1. **Understand:** establish scope, entry points, baseline and consequences of failure.
2. **Specify:** name the invariant, acceptance case and credible failure case.
3. **Implement:** make a small complete change at the component that owns the decision.
4. **Challenge:** reproduce the old failure, check the new behavior and relevant regressions.
5. **Review:** inspect the final diff, compatibility, cleanup and operational consequences.
6. **Record:** save evidence, update navigation/contracts and commit a coherent change.

When a test fails, diagnose the cause before changing code or assertions. Never silence
a warning, loosen validation, weaken an assertion or skip a check just to make the
pipeline green. A fixture defect can require fixing the fixture; preserve the product
protection it exposed. If baseline execution is blocked, record the reason and continue
independent work; do not convert inspection into an executed result.

## Design guarantees before helpers

| Concern | Questions that determine the implementation |
|---|---|
| Contract | Which inputs, outputs, errors and compatibility guarantees do callers rely on? |
| Authority | Who may access each object? Where is ownership checked on every read and mutation? |
| State | Which transitions are valid, durable, replayable, terminal or recoverable? |
| Concurrency | Who owns each task/session? What prevents duplicate work and stale publication? |
| Failure | What if the process stops between external success and local persistence? |
| Bounds | What are the input, output, queue, time, concurrency, storage and money limits? |
| Operations | How is it observed, migrated, rolled out, backed up, restored and rolled back? |

Use types to make states and boundaries explicit. Validate untrusted input once at its
boundary with lengths, ranges, enums and unknown-field policy appropriate to the
contract. Keep transport schemas separate from persistence models when they serve
different needs. Explicitly select public output fields; “validated” does not mean
“authorized.” Avoid coercion where it changes meaning, and use database constraints to
back invariants across processes. Do not invent abstractions before there are distinct
callers or policies to justify them.

Keep names and functions focused on a domain responsibility. Prefer explicit dependency
boundaries, small cohesive modules and straightforward control flow. Comments explain
why a constraint exists, rather than translating each line. Remove dead paths and
unused configuration when within scope. Introduce static typing or stricter lint rules
incrementally where they catch real mistakes; do not hide broad suppressions behind a
claim of improved quality.

## Security and privacy belong in the flow

Authenticate the actor and authorize each object access, including nested objects,
background tasks and administrative entry points. Test missing, foreign and deleted
objects. Use established security libraries and supported algorithms; require safe
configuration at startup. Treat passwords, cookies, tokens, connection URLs, transcripts
and provider payloads as sensitive. Redact logs and exception responses; never commit
secrets, local configuration, dumps or generated private test output.

For browser clients, render untrusted text through text nodes, constrain active content
with an appropriate CSP, use the application's established CSRF/session design and
avoid unnecessary persistent credential storage. A logout operation must clear private
DOM and memory, abort owned work and prevent an earlier request from restoring old
account state. Handle account changes and delayed credential refresh, not just a
successful logout response. Revocation cannot retract copies a reader already saved.

Use threat-specific controls, not a blanket compliance checklist. The
[OWASP Application Security Verification Standard](https://asvs.owasp.org/) is a source
of testable application security requirements; select and record the requirements that
apply to the actual system. Broader lifecycle practices are organized in
[NIST's Secure Software Development Framework](https://csrc.nist.gov/Projects/ssdf).
Neither reference substitutes for exercising the application's own trust boundaries.

## Concurrency, external work and durable state

Hold transactions only for the reads, locks and writes that need atomicity. Do not
hold a database transaction while waiting for a model, HTTP service, human or stream.
Give each concurrent task its own session/connection scope; never share mutable unit
of work state across tasks. Define one lock order and keep retries bounded.

For slow work, capture the authorized object, source revision and claim identifier;
commit a short claim transaction, perform external work outside it, then conditionally
publish against the same revision/claim. Decide what happens to cost/accounting when a
result becomes stale. Use uniqueness and conditional updates as cross-process guards;
a process-local mutex alone is insufficient. Idempotency keys need a clear owner,
parameter compatibility, result replay and expiry policy. An ambiguous external result
must not silently trigger another paid or irreversible operation.

Cancellation is a state transition. Close iterators, release permits, bound cleanup and
shutdown, and preserve inspectable durable status. A stream is successful only when its
defined terminal confirmation follows durable finalization. Test disconnect before
headers, midstream and around commit when those boundaries matter. Keep queues and
partial outputs finite; choose backpressure, rejection or truncation explicitly.

## Failure, observability and resource limits

Map expected failures to stable safe error contracts; avoid leaking implementation
exceptions. Preserve useful exception context internally without sensitive payloads.
Define timeouts for connection, lock, statement, upstream, streaming and shutdown phases.
Bound expensive work before allocation where possible. Include aggregate limits: a
small per-item bound can still allow an unbounded list, queue, database scan or bill.
For bounded management lists, apply visibility policy before the limit: active
revocable links must remain reachable after many historical revoked records. Select
only metadata for metadata listings, rather than loading full private payloads.

Emit structured correlation IDs, operation/outcome, latency and relevant bounded
counters. Decide which failures alert an operator and how recovery is verified. Avoid
high-cardinality labels or private content in metrics. Measure the actual bottleneck
before optimizing; inspect query shape/indexes and worst-case working sets, not only
happy-path latency. For paid services, make live calls opt-in, cap concurrency/retries
and reserve/reconcile budgets with defined unknown-usage behavior.

## Verification that can support the claim

Use fast deterministic tests for decisions and parsing; integration tests for component
contracts; real database/process/browser tests for behavior their substitutes cannot
model. Cover meaningful negative cases: ownership, malformed input, stale revisions,
duplicate keys, deadline/cancellation, bounded work, migration backfill and restart.
A regression should fail on the old behavior and observe a contract, rather than merely
repeat the implementation. Avoid adding tests for reversible cosmetic edits without a
behavioral risk. Do not sum overlapping test groups into an invented total.

A SQLite pass cannot establish PostgreSQL locking, parameter types or concurrency.
A DOM double cannot establish layout, focus or accessibility. A fake provider cannot
grade model quality. A successful build does not prove the installed wheel contains all
migrations/assets. A backup command exiting zero does not establish restoration:
restore into a disposable empty target and compare the application-visible data and
constraints. Choose these checks when their boundary is relevant, and identify them
precisely in the evidence record.

For a user interface, test keyboard use, labels, focus, errors, mobile layout and screen
reader interaction as appropriate; automated checks and screenshots cover only parts of
accessibility. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) supplies testable accessibility
criteria. Record which criteria/interactions were actually checked.

Automate every committed critical test family in CI, including another language's
controller/parser suite. Execute the same declared commands locally. Make lint,
formatting, type checks when configured, tests and build/install checks distinct gates.
Keep installations locked and fail closed when the lock is missing or inconsistent.
Review dependency provenance, licenses, advisories and update policy using appropriate
tools; a committed lock gives repeatability, not proof of vulnerability freedom.
Use least privilege and supported CI actions/runtime versions. Avoid credential-bearing
build arguments, broad workflow permissions and untrusted-code access to secrets.

## Release and continued improvement

For schema changes, define data backfill, constraints/indexes, readiness, packaged
migration assets, compatibility and deployment order. Do not casually rewrite shipped
migrations. Rehearse representative existing data in a disposable database. Plan
roll-forward and rollback separately: reverting code cannot necessarily reverse lost
or transformed data. Define who can approve irreversible steps.

Review the final diff for accidental changes, logs, credentials, generated files,
configuration defaults and undocumented contracts. Test the built artifact or image
when source execution does not establish what users install. State remaining hosting,
load, security, restore or live-service gates explicitly. Require release approval only
where project policy or the action's scope requires it; continue already authorized
reversible work without inventing approval gates.

After a defect or incident, preserve a concise reproduction, add a focused regression,
fix the owning layer, and improve CI or navigation when the escape reveals a process
gap. Track larger improvements with impact, owner and decisive proof rather than
sweeping rewrites. Review flaky tests as defects; do not normalize retries that hide
nondeterminism. Revisit limits and operational assumptions as usage changes.

## Adaptable profile: Python API, SQLAlchemy, Pydantic and JavaScript

These examples illustrate boundaries, not drop-in production components. Supply your
application's authentication, clock, error contracts and configuration.

### Strict API and persistence boundaries

```python
from typing import Annotated
from uuid import UUID

from fastapi import Query
from pydantic import BaseModel, ConfigDict, Field


class RenameInput(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    title: str = Field(min_length=1, max_length=120)


class ConversationOutput(BaseModel):
    id: UUID
    title: str


# Match the actual SQL column type; SQLite may accept a value PostgreSQL rejects.
SequenceCursor = Annotated[int, Query(ge=0, le=2_147_483_647)]
```

Normalize whitespace only if the contract calls for it. Schema validation supplements
owned-object lookup and database constraints; it does not replace either.

### Claim, work, conditional publication

```python
async def summarize(factory, provider, actor_id, object_id):
    async with factory() as session, session.begin():
        claim = await claim_owned_revision(session, actor_id, object_id)
    # claim is immutable scalar data, with no lazy ORM dependencies.
    result = await provider.summarize(claim.input)
    async with factory() as session, session.begin():
        return await publish_if_current(session, claim, result)
```

The helpers must enforce ownership, lock order, lease/revision checks, bounded inputs
and outputs, failure recovery and accounting. This skeleton omits those domain policies.
[SQLAlchemy's concurrent-task guidance](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html#using-asyncsession-with-concurrent-tasks)
explains why each concurrent task requires a separate AsyncSession.

### Reject stale browser responses

```javascript
let accountEpoch = 0;
function clearAccount() {
  accountEpoch += 1;
  // Also clear private DOM/state, close dialogs and abort owned requests.
}
async function loadOwnedList() {
  const epoch = accountEpoch;
  const data = await fetchOwnedList();
  if (epoch !== accountEpoch) return;
  renderOwnedList(data);
}
```

Advance the epoch on every account/session transition. Check it before credential
refresh publication, request replay and private DOM updates, including async JSON body
reads. Keep public data independent from account epochs when its validity does not depend on
the account; test public catalogue loading during sign-in as well. Abort is useful
cleanup, but an epoch check still protects against a response
that already completed or a transport that ignores cancellation. Add a deferred-response
test: start old-account work, log out or switch accounts, resolve the old request and
assert that credentials, state and private DOM remain appropriate to the new state.

### Example check commands

Use the commands and versions configured by the project; these are one possible profile:

```bash
UV_CACHE_DIR=/tmp/project-uv-cache uv sync --locked
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked pytest -m 'not live'
node --check path/to/controller.js
node --check path/to/parser.mjs
node --experimental-vm-modules --test tests/controller.test.mjs tests/parser.test.mjs
python scripts/check_docs.py
```

The VM flag is needed only for a harness using Node's experimental VM modules. Preserve
and assess the resulting warning; do not hide it. Specify a supported Node version in
CI. Add the project's declared type checker if present; do not claim typing from lint.
Run real PostgreSQL/browser/build/restore checks separately when required by the change.

## Copy-ready task record

```text
Task/outcome:
Scope and exclusions:
Instructions, source commit and existing edits:
Relevant entry points and contracts:
Risk/invariant and strongest counterexample:
Decision, reason and material tradeoff:
Acceptance cases and decisive checks:
Small steps and owned files:
Compatibility, failure/recovery and resource/cost limits:
Evidence ledger location:
Next action / blocker / resource owner:
```

For a small task, fill only the outcome, decisive check and result. Delete unused fields.

## Copy-ready independent review

```text
Reviewed source commit and working-tree boundary:
Selected paths and risk basis:
Checks actually run (command/environment/result):
Findings in severity order:
  Impact + trigger + path/line + reproduction + expected contract + suggested proof.
  Separate confirmed defect, verification gap and optional improvement.
Baseline failures / false leads resolved:
Fix review: old failure reproduced? owning layer corrected? regression meaningful?
Guide/process review: reusable lessons match evidence? any unsupported claims?
Remaining uncertainty and smallest decisive check:
Recommendation and scope limits:
```

Reviewers challenge the result independently; agreement without evidence is not another
check. If delegation is authorized, assign clear ownership and avoid duplicate long runs.

## Copy-ready quality gate and evidence ledger

```text
Source commit(s) / uncommitted diff tested:
Environment/runtime/database/browser/provider mode:
Claim | command/check + inputs | expected | actual | status | boundary/limitation
Decision: accept within stated scope / fix and rerun / blocked pending specific evidence.
```

Use these statuses consistently:

| Status | Meaning |
|---|---|
| PASS | Executed and the stated assertion held in the named environment. |
| FAIL | Executed and the assertion failed; retain the failure and resolution. |
| SKIP | Intentionally excluded by marker/policy; name the reason and affected claim. |
| BLOCKED | Attempted or required, but a specific environment/access dependency prevented it. |
| NOT RUN | Not attempted; state why when it affects confidence. |

An inspection may be recorded as inspection evidence, but must not be labeled an
executed functional PASS. Record test counts, durations and warnings as observed. If
code changes after a full run imports it, distinguish that source boundary and later
focused results. Rerun the relevant scope when the change invalidates earlier evidence.
Never write “production ready” solely because lint and unit tests pass.

## Copy-ready handoff for another agent

```text
Outcome and current status; source and commit index:
Read first: instructions -> work record -> plan/status -> selected feature paths.
Implemented HOW: entry points, contracts, invariants, state transitions and key decisions.
Changed files and ownership; shared files/Git serialization owner:
Checks: exact commands, environments, source boundaries, counts and results.
Failures fixed; skipped/blocked/not-run checks and consequences:
Resources: process/session/container/port/temp paths, sensitivity, owner and cleanup state.
Remaining actions in executable order; next decisive command; stop/approval boundaries:
Links to task records, evidence, relevant official references:
```

Checkpoint after each coherent change and before handoff/context pressure. Keep a
restartable plan/status with the next action; do not rely on chat memory or token
percentage estimates. When parallel work is authorized, coordinate actual liveness,
record intentional waits/completions, give each task its own state/session, and serialize
shared-file edits, staging and commits. Stage only completed owned files; preserve other
agents' unfinished work. The final response should explain what changed, what proves it
and what remains uncertain in terms the user can act on.
