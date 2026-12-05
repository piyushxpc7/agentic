# 09 — Technical Architecture: Countersign (validation-scale MVP → platform)

Design principles, all taken from the red-team:
1. **Read-only and customer-hosted by default.** No write credentials and no custody of customers' tokens on our side (procurement and CTO objections).
2. **Out of the request path.** Countersign verifies after the agent acts. It never proxies the agent's writes, so it adds no new point of failure (distributed-systems objection).
3. **Deterministic first.** Template invariants are code. An LLM is used only to suggest templates, never as the judge (VerifierBench, proxy-state drift).
4. **Three-valued verdicts.** PASS / FAIL / NEEDS-REVIEW. LIMBO proves some outcomes are undecidable while a write is still in flight.

## Components
```
Agent (vendor's, any framework/model)
   │ emits task event: {task_id, workflow, source_doc_ref, started_at, ended_at, agent_claim}
   ▼
[Countersign Worker]  ← runs in vendor's cloud (Docker/Helm), holds READ-ONLY OAuth to QBO/Xero
   ├─ Change Capture: pulls changed objects in [started_at-δ, ended_at+lag] (QBO CDC / Xero If-Modified-Since) [A: confirm APIs wk1]
   ├─ Snapshot Store: before/after object versions (local Postgres)
   ├─ Template Engine: evaluates invariants (DSL → compiled checks)
   │     • cardinality: exactly-one(Bill where DocNumber/memo ∋ intent_id)
   │     • field-equality with tolerances vs source-doc extraction
   │     • collateral-change: no mutated objects outside allowed set
   │     • claim-consistency: agent_claim vs observed outcome
   │     • in-flight window: if lag bound not elapsed → NEEDS-REVIEW, re-check later
   ├─ Verdict + Evidence Builder: signed JSON (diff, rule results, hashes)
   └─ Uploader: sends ONLY verdicts + hashes + redacted metadata to cloud (configurable)
   ▼
[Countersign Cloud]  (multi-tenant, no customer credentials)
   ├─ Exception queue UI (FAILs, NEEDS-REVIEW), resolution workflow, webhooks to Slack/Jira
   ├─ Accuracy reports (weekly; shareable link for vendor's end-clients)
   ├─ Template registry (versioned, with measured false-alarm rates)
   └─ Billing/metering
```

## Agent and verification lifecycle
1. **Task start.** The SDK call `cs.start(task_id, workflow="ap_bill_post", source=...)` records the time window and the intent id. The vendor is asked to write the intent id into a queryable provider field, such as the memo or private note. This is the red-team recommendation that makes read-back sound.
2. **Task end.** `cs.end(task_id, claim={...})`.
3. **Verify.**
   - The worker waits for the connector's lag bound, which is measured per provider in validation.
   - It captures changes and runs the template.
   - If an in-flight state is possible, it emits NEEDS-REVIEW and schedules a re-check.
4. **Resolve.** PASS is silent. FAIL or NEEDS-REVIEW opens an exception with the evidence. A human resolution is recorded and feeds the template's false-alarm statistics.

## State management
- Snapshots and verdicts live in the vendor-hosted Postgres.
- The cloud gets only verdict records with content hashes, which gives tamper evidence: the cloud can later check the worker's hashes.
- Templates are versioned, and every verdict cites the template version it used.

## Failure handling
- The worker crashing never affects the agent, because the worker is out of path.
- Missed tasks are detected by heartbeat and task-event gaps, and backfilled from change capture.
- Provider API rate limits: exponential backoff, plus batching per company file.
- Provider eventual consistency: per-connector lag bound. A check that is still unresolved after the bound becomes NEEDS-REVIEW, never a silent PASS.

## Security boundaries
- Worker: read-only OAuth scopes, running in the vendor's environment.
- Cloud: no tokens, no raw financial documents (configurable redaction).
- Signed verdicts use an Ed25519 key per worker.
- SOC 2 readiness work starts in month 1. Type II is needed only for the mid-market phase.

## APIs and SDKs
- Python and TypeScript SDKs: `start`, `end`, `verify(task_id)`, webhooks.
- Framework adapters as thin wrappers (LangGraph node, OpenAI Agents SDK hook, Temporal activity interceptor). Distribution only; nothing in the core depends on a framework.
- Template DSL in YAML, compiled to Python checks, plus a test harness of fixture snapshots.

## Deployment
- Docker image plus Helm chart for the worker.
- Hosted cloud on a US region with a US entity (procurement recommendation).

## Verification of the verifier
- Golden fixtures: recorded QBO/Xero sandbox states for known-good and known-bad postings.
- Fault-injection suite reusing the LIMBO fault modes (late commit, redelivery, partial batch) against provider sandboxes.
- Published metric per template: false-alarm and miss rates.

## Scalability and cost [A]
- Checks are I/O-bound API reads. One worker handles thousands of tasks per hour within provider rate limits.
- Cloud cost under $300/month at MVP scale. Gross margin 80%+.

## Model-provider independence
- No model is needed in the critical path.
- An optional LLM assists template authoring only, so the product works unchanged whatever model the agent uses.

## Where the genuine engineering complexity is
- Correct change capture across providers: the CDC semantics, lag and object graphs, such as Bill → BillPayment → JournalEntry.
- Sound matching rules without false alarms.
- In-flight undecidability handling.
- Template maintenance as provider APIs drift.

This is per-system reconciliation engineering, the same category of work as Plaid's or an accounting reconciliation engine. It is not an LLM wrapper. It is also not a deep technical moat; see 08 §F.
