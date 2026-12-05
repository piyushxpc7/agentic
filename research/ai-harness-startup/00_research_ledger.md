# Research Ledger — AI Harness Engineering Startup Thesis
Started: 2026-12-05. Orchestrator: Opus (synthesis/judgment). Subagents: Sonnet (collection).

## Assumptions
- "2026 paper" = first version released 2026-01-01..2026-12-05. For arXiv, ID prefix 26xx.xxxxx is the verification test.
- Consulting-report coverage limited to publicly accessible pages (no paywalled PDFs).
- Agents may not reach Google Scholar/ACM/IEEE directly (bot-blocked); arXiv, Semantic Scholar API, HF Papers, OpenReview used instead. Disclosed in final memo.

## Iteration log
### Iteration 1 (2026-12-05)
- Launched collection agents: papers A (execution/reliability), B (verification/eval/observability), C (security/identity/MCP/A2A), D (context/memory/long-horizon/multi-agent), consulting (Phase II), competitors (Phase IV).
- Outputs land in raw/*.csv / raw/*.md; orchestrator merges into numbered deliverables.

## Decisions
(pending)

## Contradictory evidence
(pending)

## Remaining uncertainties
(pending)

### Competitor agent returned (iteration 1)
- 76 competitors, 41 searches. Crowded: sandboxes, agent identity/security, durable execution, observability/evals (consolidating via M&A), payments (protocol-led).
- Underserved signal: action verification / rollback / compensation of agent writes across 3rd-party SaaS; no platform ships cross-vendor undo. Players: Salus (YC W26), Archal (YC S26), Rubrik Agent Rewind, small OSS (UndoGuard, agent-undo, Revoco, Do-over), Tilde.
- Incidents: PocketOS (Apr 2026, DB + backups deleted via Railway token), OpenClaw email deletion (Feb 2026, compaction lost instruction), Kiro/AWS (FT, Feb 2026), Replit/SaaStr (2025).
- Working hypothesis H1 (NOT yet decided): pre-execution blast-radius control + compensation/undo for agent writes. Must test against WTP evidence and platform risk (AgentCore Policy, Salesforce approvals).
- Gaps flagged: YC listing not directly browsed; Reddit/HN text not retrieved; several funding figures conflicting.

### Papers C returned (security/identity/MCP/A2A)
- 28 arXiv API queries -> 620 unique 26xx IDs, ~400 screened, 65 included. All preprints. Institutions/licenses not captured (gap).
- Strong cluster: capability-based runtime authorization (AGENTCAP 2611.00729, ChainCaps 2605.26542, Execution-Bound Authorization 2612.00103, AIP 2603.24775, Mandato 2608.14074, AARM 2602.09433), consequence-aware approval (2610.40753), agent payment protocol security (AP2 analysis 2608.23858).
- TODO: orchestrator spot-verify a sample of IDs (esp. high-numbered IDs like 2610.40753) before citing.

### Papers B returned (verification/eval)
- 31 arXiv API queries -> 614 unique 26xx IDs screened by title, ~556 excluded, 58 included. arXiv-only (no OpenReview/S2/HF) — coverage limitation.
- Cluster: deterministic/formal runtime governance of agents — FormalJudge 2602.11136, Agentproof 2603.20356, TDAD 2603.08806, AgentLTL 2607.02599, contract-based temporal supervision 2609.18128, NL-criteria runtime verification 2611.23074, Maat 2609.34017, BenchJack 2605.12673.

### Orchestrator verification (2026-12-05)
- Spot-checked 8 IDs via arXiv API (2603.24775, 2611.23074, 2602.11136, 2609.34017, 2610.40753, 2611.00729, 2612.00103, 2602.09433): ALL exist, titles match, first-release dates in 2026. High 5-digit IDs are genuine (arXiv volume growth).

### Papers A returned (execution/reliability)
- 33 arXiv API queries -> 971 unique 26xx, 267 keyword-passed, 72 included.
- Orchestrator read abstracts directly (verified via arXiv API) of the "effect-settlement" cluster:
  - Atomix 2602.14849 (Mohammadi, Potamitis, Klein, Arora): progress-aware transactions; buffer/compensate/gate irreversible effects; microsecond wrapper overhead.
  - Idempotency Is Not Recovery 2611.23353 (Song Xu): ledger+idempotency+reconciliation+evidence; 0/200 duplicate effects vs 117/200 baselines; ~1/7 throughput of fail-open.
  - Resume Means Resume 2608.03836 (Sajjad Khan): TLA+-checked resume contract; LangGraph 1.2.9 re-executes durably recorded work after SIGKILL; CrewAI re-executes effectful methods; no two frameworks share a conformance profile. => incumbents' durable-exec claims are measurably broken for effects.
  - Caper 2610.40753: pre-execute in snapshot sandbox, approver sees observed effects, commit/rollback; harmful 6.7% vs >=14.8%.
  - Crab 2604.28138: eBPF-classified sparse checkpointing; recovery correctness 8%->100%.
  - Aegis OS 2611.08516: approval prompts on 45-57% of tool calls -> authorization fatigue; transactional workspace boundaries.
  - AgentCap 2611.00729 / AARM 2602.09433: externalized authorization at tool boundary, tamper-evident receipts.
- Synthesis note: FIVE independent groups converge on "settle agent side-effects transactionally outside the model". Combination candidate for H1 = Atomix settlement + Xu ledger/reconciliation + Caper effect-preview + AgentCap capability tokens.

### Wave 1 complete; wave 2 alt-theses returned
- 01_research_papers.csv: 241 deduped 2026 papers (243 rows, 2 dupes; 0 date/ID violations). ~4,100 unique 26xx candidates surfaced across 124 arXiv API queries.
- 02/03 written: 58 consulting rows. Top: ROI gap, controls lag autonomy (BCG 42% vs 5%), unbudgeted cost (Bain CFO 77%), pilot purgatory, review bottleneck (+91%).
- Alt theses scored by subagent (0-10): D finance pre-post verification 5; A conformance/Jepsen-for-agents 4; C agent FinOps 4; B MCP gateway 2 (most crowded: Runlayer ~$41M, Obot $35M, Arcade $72M, Cloudflare GA Sep 2026). Decision: B rejected. A, C reclassified as OSS wedges, not companies. D kept for scoring.

### H1 market deep-dive returned — CONTRADICTORY EVIDENCE (important)
- Full-bundle undo layer: only pre-traction OSS (Revoco 1 star, Revert Labs 0). Salus (YC W26) = pre-exec validation + receipts; Archal = test sandbox; Rubrik Agent Rewind = backup-based restore.
- Funded money flows to SECURITY ENFORCEMENT (Zenity $125M, Bay $50M), not undo/exactly-once. No buyer statements, no per-action undo pricing found. No survey isolates irreversible actions as a blocker.
- EU AI Act high-risk obligations deferred (Dec 2027 / Aug 2028) → no 2026 compliance pull.
- Demand signal: CrewAI issue #5802 "Tool re-execution on task retry has no idempotency guard" (reported 202+ comments) — orchestrator COULD NOT verify (GitHub API blocked in session); treat as subagent-reported.
- Subagent verdict: wedge = exactly-once + ambiguous-outcome reconciliation + per-connector reversibility metadata, bottom-up to agent builders; blanket undo infeasible for email/payments.
- Decision D1: horizontal "undo for agents" REJECTED as framed (weak WTP, buyer ambiguity). Re-frame candidate H1' = effect-settlement layer verticalized on money/record-moving agents, sold to vertical-AI builders (finance-ops agent startups) who carry customer liability. Merges with alt thesis D (finance pre-post verification, strongest WTP signal). To be scored + red-teamed.

### Synthesis (Opus) + red-team launch
- Wrote 04 matrix, 06 scoring (32 theses), 07 rejected, 08 draft thesis (T02 "Settle", 68.0).
- Shortlist: T02 68.0, T20 RL envs 60.5, T01 59.0 (absorbed into T02), T32 58.5, T26 56.5.
- Launched 7 independent Sonnet red-team agents (research scientist, distributed systems, CTO, procurement, VC, competing founder, OSS maintainer) + challenger check on T20. Each writes raw/redteam_*.md. Agents did not see each other's output (independence is real but they share the same thesis file and context files).
- RT OSS maintainer: SERIOUS. QBO has requestid dedup + Stripe idempotency keys → flagship connectors partly solved natively (contradicts thesis assumption). Frameworks outsource durability to Temporal/DBOS/Restate (OpenAI Agents SDK+Temporal GA 2026-03-23). No public double-payment-by-agent incident found. Survivable only as open-core per-provider effect contracts + receipts + ambiguous-outcome workflow; partner with Temporal/DBOS/Restate.
- RT research scientist: SERIOUS. Papers don't generalize (single-author, same-team oracles, no real SaaS). Native idempotency: QBO requestid, Xero Idempotency-Key, NetSuite async key header (3rd-party src), Stripe keys; Bill.com unverified. Existing OSS: Sakrit, OnceOnly, Mycelium, SafeAgent (PyPI). DigitalOcean Action Gateway ships retry contract w/ idempotency-key reuse. Residual = unknown-outcome resolution + non-idempotent endpoints. Kill tests listed.
- Emerging consensus (2/7): "exactly-once ledger" as the headline is weak; residual value = ambiguous-outcome resolution + per-provider contracts + receipts, delivered as adapter to Temporal/etc.
- RT CTO: SERIOUS leaning FATAL for hosted product + stated ICP. No public AP double-pay incident; Ramp/Rillet/Basis own their write path & emphasize approvals/limits/logs/SOC, not exactly-once. DIY cheap (Intuit RequestID; Apideck list-before-retry). Temporal Nov 2026 post concedes Workflow ID doesn't make Activity idempotent (gap confirmed, but ~300 LOC fix). Credential custody through 2-person startup = subprocessor rejection; conflicts with "learn from traffic" moat. ICP "low hundreds" too small for path. Merge/Apideck = likeliest incumbents. Recommends OSS + Temporal wrapper, no credential custody.
- Running tally: 3/3 SERIOUS. Hosted credential-holding SaaS form of T02 looks dead. Await remaining 4 + challenger before deciding.
- RT procurement: SERIOUS. Startup beachhead skips procurement; mid-market pushes SOC2 down (Type II 6–15 months; est. $25–45k yr1, vendor-blog sourced). Intuit app assessment before prod keys. Fix: credential-less hosted plane (customer-side executor holds tokens; hosted stores digests+receipts), US entity, SOC2 from month 1. Another same-pitch solo product "Invoke" found.
- RT VC: SERIOUS; seed VC would pass as framed. YC F&A directory 124 cos (50 loaded; ~21/50 finance-ops agent startups) → est. 50–150 real software buyers → $1–4M ceiling in beachhead = lifestyle band. Clones: SafeAgent, CTRLRun, Invoke. Fragment $12M A is neighbor. Exits = tuck-ins (Promptfoo→OpenAI, Invariant→Snyk, Pillar→Vanta). KEY: at thesis's own assumed incident rate/cost, customer's pain $ < proposed price. RL-env challenger easier to raise (Deeptune $43M A, Plato ~$16M A) but buyer-concentrated.
- Tally 5/5 SERIOUS. Decision pending: T02 as framed FAILS the brief's bar (pain unproven, cost-of-pain < price, DIY cheap, small beachhead). Must either (a) reframe and re-red-team, or (b) move to next opportunity.

### Red-team round 1 complete — DECISION D2
- All 7 roles: SERIOUS (CTO leaning FATAL). Challenger T20 RL envs scored 43/100 by independent agent (crowded: Deeptune→Mercor, Halluminate $30M, Fleet, Plato, Prime Intellect; labs in-house; lumpy project revenue) → REJECTED.
- Orchestrator-verified new paper: LIMBO 2609.24 "Where Does Exactly-Once Live?" (2609.29095, Jiapeng Li): 25,930 episodes, 9 models, 3 harnesses. Read-back available → frontier models 0.5% duplicates (MODEL fixes it). Not observable → 56%/74% duplicates, contract explains 81%; PROOF no verification-only policy is exactly-once under late commits; idempotency keys cut 28%→4%; "harness barely matters"; agents reported success in 90% of episodes where they duplicated.
- Implication: exactly-once lives in provider contracts (keys) + a trivial transferable guard. A startup cannot fix providers lacking keys. QBO/Xero/Stripe/Rutter/Codat/Merge already offer keys. → T02 "Settle" as a company: DO NOT BUILD. Residual (effect-contract corpus, ambiguous-outcome workflow) = OSS/feature/acqui-hire scale.
- Emergent evidence across sources points to a DIFFERENT, adjacent problem: agents' self-reports diverge from real system state (LIMBO 90% false success; ERPBench 2609.17885: form saved in up to 85% of runs but correct value in as few as 3%; EnterpriseOps-Gym best 37.4%), and humans absorb the cost via review (Bain +91% review time; BCG 42% vs 5% controls). Candidate T33 = independent, state-based outcome verification of production agent work against systems of record. Launching iteration 2 (market + red-team) on T33.
- T33 market: 57/100 (would be 65–70 if interviews confirm budgeted review cost; ~45 if native platform checks suffice). No shipping product diffs real system-of-record state vs spec in production; incumbents grade traces/LLM-judge. Arize guide names the failure mode (incumbent awareness). Adjacent pre-prod state sandboxes: Archal, Arga ($10M seed), Veris ($8.5M), Patronus. Demand thin: no quantified review-cost case study; outcome-based pricing ~10% (Bain Aug 2026). Adjacent price points low (Braintrust Pro ~$249/mo).

### FINAL (2026-12-05)
- D3: T34 "Countersign" (templated state-based outcome verification, AP bills in QBO/Xero) = strongest surviving, 56.5, VALIDATE FIRST. No thesis met BUILD bar.
- All 12 deliverables written. Loop stopped: remaining uncertainties (WTP, real error rates, spec cost, CDC/lag) require customer calls and sandbox experiments, not more desk research.
