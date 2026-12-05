# 06 — Startup Opportunity Scoring

Scale: 1–10 per criterion. Weighted total out of 100.
Weights: Pain 15, WTP 15, TechDiff 10, Market 10, Whitespace 10, Timing 10, Feasibility 10, Moat 10, CAC 5, VC 5.

Scores are the orchestrator's (Opus) judgment against the evidence files: 03 (problems), 04 (matrix), raw/competitors_log.md, raw/h1_market_deepdive.md and raw/alt_theses_market.md. **Confidence caveat:** WTP scores are capped at 6 for everything except T20, because no buyer-side payment evidence was found for any harness-layer idea. T20 is scored on reported lab spend that this pass has NOT yet verified (see red-team).

| Thesis | Pain | WTP | Tech | Mkt | White | Timing | Feas | Moat | CAC | VC | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T02 Effect-settlement layer for money/record-moving agents (sold to finance-ops agent builders) | 8 | 6 | 7 | 6 | 7 | 8 | 7 | 6 | 6 | 6 | **68.0** |
| T20 RL environments built from enterprise SaaS simulations | 6 | 8 | 6 | 7 | 3 | 8 | 5 | 5 | 3 | 8 | **60.5** |
| T01 Horizontal effect ledger (exactly-once + reconciliation) for all agent tool calls | 6 | 3 | 7 | 7 | 6 | 8 | 7 | 5 | 5 | 6 | **59.0** |
| T32 Blast-radius control for coding agents touching cloud/DB infra | 7 | 5 | 6 | 6 | 5 | 7 | 6 | 5 | 5 | 6 | **58.5** |
| T26 Risk-scored human review triage for agent output | 7 | 5 | 5 | 6 | 5 | 7 | 6 | 5 | 4 | 5 | **56.5** |
| T09 Conformance testing / 'Jepsen for agents' | 5 | 3 | 8 | 4 | 7 | 7 | 8 | 5 | 6 | 4 | **56.0** |
| T12 Standalone finance pre-post verifier (rules-as-code) | 7 | 6 | 5 | 5 | 5 | 6 | 5 | 4 | 4 | 5 | **54.0** |
| T06 Capability-token runtime authorization (AgentCap/ChainCaps) | 6 | 5 | 6 | 7 | 3 | 7 | 6 | 4 | 3 | 6 | **54.0** |
| T04 Consequence-aware approver for coding agents (Caper-style pre-execution) | 6 | 4 | 6 | 6 | 3 | 7 | 7 | 4 | 6 | 5 | **53.5** |
| T28 ERP context layer for agents | 6 | 5 | 5 | 6 | 5 | 6 | 5 | 5 | 3 | 5 | **52.5** |
| T19 Skill mining / continual learning from production traces | 5 | 4 | 6 | 6 | 4 | 6 | 6 | 6 | 4 | 6 | **52.5** |
| T07 Agent identity & delegation protocol (AIP) | 6 | 5 | 5 | 8 | 2 | 7 | 4 | 5 | 2 | 6 | **51.5** |
| T23 Tamper-evident action receipts / audit evidence | 5 | 4 | 5 | 6 | 5 | 4 | 7 | 5 | 4 | 5 | **50.0** |
| T22 Transactional agent OS for coding agents (Aegis-style) | 6 | 4 | 6 | 6 | 3 | 6 | 5 | 4 | 5 | 5 | **50.0** |
| T13 Formal runtime monitors (LTL/contracts) for agent governance | 5 | 3 | 7 | 5 | 6 | 6 | 5 | 4 | 3 | 5 | **49.0** |
| T05 Sandbox checkpoint/restore runtime (Crab-style) | 5 | 4 | 7 | 6 | 3 | 6 | 5 | 4 | 4 | 5 | **49.0** |
| T27 Browser/computer-use agent reliability infra | 6 | 5 | 4 | 6 | 2 | 6 | 6 | 3 | 5 | 5 | **48.5** |
| T14 Test-driven agent definition CI (TDAD) | 5 | 4 | 5 | 6 | 3 | 6 | 7 | 3 | 6 | 4 | **48.5** |
| T11 Agent FinOps / runaway-loop control | 7 | 4 | 3 | 6 | 2 | 6 | 8 | 2 | 6 | 4 | **48.5** |
| T25 Agent inventory / sprawl discovery | 6 | 6 | 3 | 6 | 2 | 6 | 6 | 3 | 3 | 5 | **48.0** |
| T24 Agent-error insurance underwriting data | 5 | 5 | 4 | 7 | 4 | 5 | 3 | 6 | 2 | 6 | **48.0** |
| T10 MCP security & quality gateway | 6 | 6 | 3 | 7 | 1 | 6 | 7 | 2 | 4 | 4 | **48.0** |
| T31 Agent replay / time-travel debugger | 5 | 4 | 5 | 5 | 3 | 6 | 7 | 3 | 6 | 4 | **47.5** |
| T30 Durable execution engine for agents | 6 | 6 | 4 | 7 | 1 | 5 | 5 | 3 | 5 | 4 | **47.5** |
| T03 Horizontal 'undo for agents' across SaaS | 6 | 2 | 5 | 6 | 6 | 6 | 4 | 4 | 4 | 5 | **47.5** |
| T21 Multi-agent concurrency control for shared state (TomasuLLM) | 4 | 3 | 7 | 5 | 6 | 5 | 5 | 4 | 4 | 5 | **47.0** |
| T08 Signed mandates for agent payments (Mandato/AP2) | 4 | 3 | 6 | 7 | 4 | 5 | 5 | 5 | 3 | 6 | **47.0** |
| T17 Agent memory infrastructure | 5 | 4 | 4 | 7 | 1 | 5 | 7 | 3 | 5 | 5 | **45.5** |
| T15 Benchmark/eval integrity auditing (BenchJack) | 3 | 3 | 7 | 2 | 7 | 5 | 8 | 3 | 5 | 3 | **45.0** |
| T16 Static verification of agent workflow graphs (Agentproof) | 4 | 2 | 7 | 4 | 6 | 5 | 6 | 3 | 4 | 4 | **44.0** |
| T29 Agent-to-agent commerce escrow/settlement | 3 | 2 | 5 | 7 | 4 | 3 | 5 | 6 | 3 | 6 | **42.0** |
| T18 Context compaction-as-a-service | 5 | 3 | 4 | 5 | 3 | 4 | 7 | 2 | 5 | 3 | **41.0** |

Sensitivity: if T02's WTP drops from 6 to 4 (no payment evidence surfaces in customer discovery), its total falls to 65.0. That is still first, but its margin over T20 shrinks.

## Justification of the top 5 (shortlist)

**1. T02, effect-settlement for money/record-moving agents (68.0)**
- **Pain 8:** framework exactly-once violations are measured (2608.03836), and duplicate postings in finance cost money.
- **WTP 6:** the finance-agent vertical is well funded. There is no direct proof of purchase.
- **Tech 7:** combines Atomix, Xu and Permission-to-Retry mechanisms with per-provider contracts. No paper covers real SaaS.
- **Whitespace 7:** no funded direct competitor. Salus is pre-execution only, Fragment is billing-ledger specific, and Rubrik restores from backup.
- **Timing 8:** all the enabling papers date Feb–Nov 2026, and the finance-agent category is scaling now.
- **Feasibility 7:** an SDK plus a ledger plus 3–5 connectors is buildable in 30–60 days.
- **Moat 6:** the per-provider effect-contract corpus and receipt history accumulate over time. That compounding is plausible but not proven.

**2. T20, RL environments from enterprise SaaS simulations (60.5)**
- High reported WTP from labs and strong VC interest.
- Weak on CAC (3): selling to labs needs relationships.
- Weak on whitespace (3): the category is reported as crowded.
- To be challenged in red-team with evidence.

**3. T01, horizontal effect ledger (59.0):** the same technology as T02 without a buyer. This is T02's expansion path, not a separate company.

**4. T32, blast-radius control for coding agents on cloud/DB (58.5)**
- Vivid incidents: PocketOS, Kiro.
- The coding-agent platforms (Claude Code, Codex, Cursor) and cloud IAM are likely to absorb it.

**5. T26, risk-scored review triage (56.5)**
- Answers the measured review bottleneck (Bain +91%).
- Differentiation is mostly ML scoring that the eval vendors could add.

T09 (Jepsen-for-agents, 56.0) is not shortlisted. It is retained as T02's open-source wedge: publishing conformance results on how frameworks and providers behave on retry and crash is the distribution channel for T02.

## Adversarial pass among the shortlist (pre-red-team)
- **T01 vs T02:** T01 loses because its buyer is undefined (subagent: "developers have pain but small budgets"). T02 names a buyer whose own customers' money is at risk.
- **T32 vs T02:** T32 sits inside the coding-agent vendors' product surface. Anthropic, OpenAI and Cursor are already shipping permission classifiers and sandboxes, so it gets a high subsumption risk. T02 sits between agents and third-party systems of record, which model vendors have no structural reason to own per-provider.
- **T26 vs T02:** T26's buyer and budget are vague, and the eval vendors (Braintrust, Arize/Dynatrace) are adjacent.
- **T20 vs T02:** T20 has the stronger WTP signal but violates two founder constraints: no relationships with labs, and concentrated buyers. It is the main challenger, so it is sent to an independent red-team.
- **Provisional winner: T02**, pending red-team.

---
## Post-red-team rescoring (iteration 2)

| Thesis | Pain | WTP | Tech | Mkt | White | Timing | Feas | Moat | CAC | VC | Total | Change driver |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T02 Settle (as framed) | 5 | 3 | 4 | 4 | 4 | 6 | 7 | 3 | 5 | 3 | **43.5** | Provider and unified-API idempotency keys exist. LIMBO: "harness barely matters". No incident evidence. Cost of pain is below the price. Small beachhead. |
| T20 RL environments | — | — | — | — | — | — | — | — | — | — | **43** | Independent agent score: crowded, buyers concentrated, labs building in-house. |
| T33 State-based outcome verification (horizontal) | 10/15 | 6/15 | 7 | 6 | 6 | 7 | 5 | 4 | 3/5 | 3/5 | **57** | Independent market agent's score (raw points, not 1–10 scale). |
| **T34 "Countersign"**: T33 narrowed to one vertical workflow, absorbing T02's useful parts | 7 | 4 | 6 | 6 | 6 | 7 | 6 | 4 | 5 | 5 | **56.5** | The strongest surviving option. Below the BUILD bar: WTP is still unproven. |

**No opportunity clears 60 after red-teaming.** The highest pre-red-team score (68.0) collapsed under evidence. That is the strongest signal from the process: the harness-layer opportunities that look best on paper are being absorbed by provider contracts, durable-execution vendors, eval vendors and platforms.
