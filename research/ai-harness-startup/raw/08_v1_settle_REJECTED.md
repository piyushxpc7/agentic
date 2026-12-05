# 08 — Winning Startup Thesis (DRAFT v1, before red-team)

Status: provisional winner from `06_startup_opportunity_scoring.md` (T02, 68.0). The red-team results in `11_red_team_analysis.md` decide whether it survives.

Labels used throughout: **[V]** verified source, **[A]** assumption, **[S]** scenario projection.

---

## A. Fundamentals

**Working name:** Settle (placeholder; trademark not checked).

**One-sentence pitch:** Settle is the settlement layer between AI agents and the systems where money and records live. Every action an agent takes in Stripe, QuickBooks, NetSuite, Xero or Bill.com happens exactly once, is checked before it commits, is reconciled when the outcome is unknown, and leaves an auditor-grade receipt.

**What the product does, in plain language:**
- When software agents pay bills, issue refunds or post journal entries, they sometimes crash or time out halfway. The agent then doesn't know whether the payment went through.
- Today it either tries again, which risks paying twice, or assumes success, which risks never paying.
- Settle sits in the middle like a careful clerk. It writes down each intended action before it happens and asks the bank or accounting system "did this actually happen?" whenever the answer is unclear. It refuses anything that breaks the company's rules, such as a duplicate invoice or an amount over a limit.
- It treats actions that can't be undone, like a wire transfer, differently from ones that can, like a draft entry.
- For each action it produces a tamper-evident record of what was attempted, what was confirmed and who authorized it.

**The fundamental problem:** agent frameworks guarantee "at-least-once" execution of side-effects across crashes, not "exactly-once."
- This is measured, not assumed. LangGraph 1.2.9 re-executes durably recorded work after a SIGKILL. CrewAI 1.15.2 re-executes completed effect-bearing methods. k concurrent resumers fire a gated effect k times in 36 of 40 cells. [V: 2608.03836]
- Simpler retry setups repeated effects in 117 of 200 crash/replay pairs; a ledger plus reconciliation design repeated 0 of 200. [V: 2611.23353]

**Why the problem exists:**
1. Models are probabilistic and agent loops are long, so a crash mid-loop is a statistical certainty at scale.
2. External APIs are not transactional across vendors.
3. Each provider has different deduplication and read-back semantics. Stripe supports idempotency keys; many accounting APIs do not, or only partially. [A, validated per connector in days 1–7]
4. Framework authors optimize for the happy path. Researchers stop at simulated targets: none of the 17 deep-read papers tests a real SaaS provider [V: raw/deep_read_effects.md].

**Why existing approaches fail:**
- Durable execution (Temporal, Restate) replays code but leaves idempotency and compensation to the developer.
- Security gateways (Zenity, AgentCore Policy) decide allow or deny but say nothing about whether an allowed action happened once.
- Backup-restore products (Rubrik Agent Rewind) work at the data layer, after the damage.
- Undo tools ignore irreversibility.

**Why 2026:**
1. Agents moved from read to write. The finance-ops agent category raised at unicorn valuations (Basis $1.15B [V: raw/alt_theses_market.md]).
2. Five independent 2026 papers converged on the mechanism: Atomix, Xu, Permission-to-Retry, EBDP, Resume Means Resume.
3. Framework failures were publicly measured for the first time (Aug 2026).
4. Incidents became public (PocketOS, Apr 2026).

**Why an independent company:**
- The value is in being *neutral across agent frameworks, model vendors and systems of record*.
- No model lab will maintain effect contracts for NetSuite's journal-entry API.
- No accounting vendor will guarantee exactly-once for agents written against a competitor's ERP.

## B. Concrete customer scenario

**Who:** CTO and on-call engineer at a 15–60 person vertical-AI startup selling an accounts-payable agent to SMB and mid-market finance teams. Their agent reads invoices, codes them and schedules payments through Bill.com/QuickBooks/NetSuite. [A: ICP to be validated]

**Before:**
1. The agent posts a $14,200 vendor bill to QuickBooks. The API call times out at 30 s.
2. The agent's retry logic re-posts. Two bills exist and both are scheduled for payment.
3. The customer's controller finds it at month-end close (days later), or the vendor is paid twice.
4. The startup's engineer spends hours tracing logs. The startup apologizes, credits the customer, and adds yet another bespoke guard.

Frequency and cost are UNKNOWN and are the first thing to measure in customer discovery [A]. Hypothesis to test: duplicates and ambiguous outcomes occur in roughly 0.1–1% of write actions at scale, and each incident costs 2–6 engineering hours plus customer trust.

**After:**
1. The agent calls `settle.execute("qbo.bill.create", payload, intent_id)`.
2. Settle derives a stable key from intent + payload digest and writes a PENDING ledger entry.
3. It runs pre-commit rules: duplicate-vendor-invoice-number check, amount ceiling, vendor allowlist.
4. It calls QuickBooks. On timeout it does NOT retry blindly: it runs the connector's read-back query (bill by DocNumber + vendor + amount within a time window), honouring a known consistency-lag window.
   - Found → mark CONFIRMED.
   - Absent after the window → safe to retry.
   - Still unknown → mark AMBIGUOUS, block downstream payment, and page a human with a one-click resolution.
5. A signed receipt is emitted.

**Success metrics:**
- Duplicate-effect rate (target 0 on supported operations).
- Ambiguous-outcome resolution time.
- Engineer hours on incident triage.
- Number of bespoke guards deleted from the customer's codebase.

**Who authorizes:** the CTO. $500–2,000/month fits a credit card or a startup tools budget. [A]

**Why buy instead of build:**
- Building it right needs per-connector research (dedup semantics, read-back queries, consistency lags), a crash-safe ledger, and continuous regression testing as providers change APIs.
- That is distraction from their core product, the agent's accuracy, and the same reason teams buy Stripe or Plaid rather than integrate banks themselves.
- **Counterpoint, to be red-teamed:** a competent team can hand-roll idempotency for 3 connectors in a week.

## C. Research foundation (what is used, what is not)

| Paper | Mechanism used | Validated? | Code/licence |
|---|---|---|---|
| Atomix 2602.14849 | Effect classes (bufferable / reversible-compensate / irreversible-gated), commit frontier per resource | Validated on tau-bench with injected faults: 57% clean success at fault 0.30 vs 0–7% for most baselines; 0/500 irreversible leaks vs 400/500 Saga. ~2k-line single-process prototype; crash-safe dedup only unit-tested. | mpi-dsg/atomix, **Apache-2.0** (reusable) |
| Idempotency Is Not Recovery 2611.23353 | Action ledger + key = SHA-256(action id ‖ payload digest), payload-conflict check, 3-valued reconciliation (effect / non-effect / unknown), evidence sealing | Validated, but the target was the authors' own SQLite store. ~1/7 throughput of fail-open. | No code; re-implement from paper |
| Permission to Retry 2610.31916 | Provider contract taxonomy: P1 dedup, P2 queryable, P3 opaque. Ledger reconciliation passes 42/42. | Validated on LangGraph 1.2.16 + Temporal 1.34.0 histories | No code |
| Resume Means Resume 2608.03836 | Conformance properties (effect exactly-once, consume-once…) as the test suite; REMIT repair | TLA+ model-checked; framework measurements | remit-contract 0.1.2, **MIT**; harness not released |
| EBDP 2612.00103 | Execution-bound permits; retry needs a new permit; signed receipt on unknown outcome | AgentDojo with oracle confirmer | No code |
| Caper 2610.40753 | (Phase 2) pre-execution of reversible effects in a snapshot | Validated for shell/filesystem only | wudaoz/Caper, Apache-2.0 |

**Must be built internally (the actual product):**
1. Per-provider **effect contracts**: P1/P2/P3 class per endpoint, read-back query, consistency-lag bound, compensation operation, reversibility class.
2. A crash-safe multi-tenant ledger.
3. A connector regression harness that runs continuously against provider sandboxes.

**Theoretical / unproven:**
- Behaviour against eventually-consistent real APIs.
- Atomic commit across multiple irreversible effects, which is impossible in general. The product must be honest that it *gates and sequences* such effects rather than making them atomic.

## E. Market and business model

**ICP (beachhead):** vertical-AI companies whose agents write to financial systems of record (AP/AR, bookkeeping, procurement, billing ops). Reachable remotely through YC/launch channels, GitHub and founder communities.
- Count: [A] low hundreds globally. Validate by scraping the YC directory and Product Hunt in week 1.

**Economic buyer:** CTO / VP Eng. **Budget category:** developer infrastructure (like Stripe, Sentry, Temporal Cloud).

**Pricing [A]:**
- Free OSS SDK with a local ledger.
- Hosted: $500/month (100k settled actions, 5 connectors), $2,000/month (1M actions, receipts export, SLAs), then usage at roughly $1–3 per 1k settled actions.
- Enterprise: VPC deployment.

**Bottom-up sizing [S] (all assumptions):**
- **SOM, 24 months:** 40–80 vertical-AI customers × $15–30k ACV ≈ $0.6–2.4M ARR.
- **SAM:** companies running production agents that write to systems of record (finance, CRM, ticketing, HRIS) with an in-house engineering team. [A] 10–30k companies by 2028 × $20–60k ≈ $0.2–1.8B.
- **TAM:** a per-action toll on agent-initiated writes to systems of record. Not estimable credibly today; stated only as a direction.

**Unit economics [A]:**
- Infra cost is a Postgres ledger plus light compute: <$0.05 per 1k actions.
- Gross margin target 80%+ (developer-infrastructure-like).

**Sales cycle:** 2–6 weeks for startups (self-serve plus founder-led); 3–9 months for mid-market.

**Path to $1M ARR [S]:** ~45 customers at ~$1.8k/month average.
- Months 0–3: 3 design partners.
- Months 3–9: 15 paying.
- Months 9–18: 45 paying, via OSS conformance reports driving inbound.

**Path to $100M ARR [S]:**
- Expand from finance to every system-of-record connector (CRM, HRIS, ITSM, cloud).
- Move from startups to enterprises running in-house agents.
- Become the default "settled-action" layer that auditors, insurers (AIUC-style) and platforms rely on as evidence.
- Requires the per-action toll to scale with agent volume. Plausible but speculative.

## F. Defensibility (claimed, to be red-teamed)
1. **Effect-contract corpus:** per-provider, per-endpoint semantics and drift history, learned from production traffic. It compounds with every connector and customer. Analogue: Plaid's institution coverage.
2. **Settled-action history:** the receipt chain becomes the system of record for "what agents did." That creates switching costs and is what auditors and insurers would want.
3. **Neutrality:** framework-, model- and provider-agnostic.
4. **Open conformance suite** ("does your framework or connector settle exactly once?") as a de facto standard and distribution.
5. **NOT a moat:** architectural complexity alone.

## G. VC thesis (summary; full version in 12)
- Comparable categories with investor appetite:
  - durable execution: Temporal at $12.55B, Restate $20M A, Inngest, Trigger.dev $16M A;
  - agent security: Zenity $125M C, Keycard $38M;
  - finance-agent infrastructure: Fragment $12M;
  - Salus in YC W26.
- Pitch: "Stripe-grade guarantees for agent actions."
- **Rejection risk:** "a feature of Temporal or of LangGraph"; "small beachhead."
- **Traction needed before a seed round:** 5–10 paying, at least one customer-attributed prevented-incident metric, and OSS traction.
