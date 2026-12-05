# papers_A log (collected 2026-12-05)

Method: arXiv export API (title+abstract AND-term search, sorted by submittedDate desc, 60 results/query), filtered to IDs starting "26". Keyword-scored 971 unique candidates for agent + reliability/runtime terms (267 passed), then manually picked 72 from titles/abstracts actually returned by the API. Only arXiv abstract data was used (no full-text reading), so many results/limitations cells say "unknown". WebSearch/Semantic Scholar/lab blogs were NOT used (arXiv API only).

## Queries (33; each = AND of terms in all: field)
agent harness; harness engineering agent; agent execution environment; agent sandbox; agentic operating system; LLM agent operating system; durable execution LLM agents; transactional agent execution; atomic agent actions rollback; agent undo rollback actions; compensation saga LLM agent (0 hits); state reconciliation agent; checkpointing agent state; agent fault tolerance; self-healing agent; autonomous error recovery LLM agent; tool-use reliability agent; distributed systems principles LLM agents; agentic workflow optimization; cost latency agent runs; agent runtime isolation sandbox containers; agent checkpoint restore snapshot; idempotency tool calls agents; agent failure recovery workflow orchestration; multi-agent systems distributed consensus fault; LLM agent speculative execution tool latency; agent serving system scheduling; agent transaction isolation concurrency; MCP reliability tool failures; agent context management harness long-horizon; agent environment scaling RL sandbox; agent state persistence memory durable; agent workflow engine deterministic replay.

## Counts
- Discovered (unique 26xx IDs): 971
- Screened (keyword-passed, titles reviewed): 267
- Excluded: ~895 total. Reasons: not agent-systems related (robotics, RAN, LLM serving internals, security-only, domain apps), 25xx IDs (dropped at ingest), keyword score too low.
- Included: 72 (all preprints on arXiv, first-release date = arXiv v1 date)
- Not reached: 2605.00831 (GhostServe, LLM-serving checkpointing, off-topic), Semantic Scholar/OpenReview/blog sources.

Caveat: authors/institutions are names only (institutions unknown); code_license unknown for all; commercialization/product columns are my judgment from abstracts. Some arXiv IDs (e.g. 2611.x) carry earlier published dates in the API; dates are as returned.

## Top 8 commercially important
1. 2602.14849 Atomix. Transactions with commit/abort/compensation over tool effects directly address duplicate/irreversible actions. It can sit as middleware in any orchestrator. Enterprise buyers need this before letting agents touch payments or infra.
2. 2604.28138 Crab. Semantics-aware checkpoint/restore skips the >75% of turns with no recovery-relevant state, making rollback affordable at density. Sandbox/agent platform vendors can ship it as a differentiator. Enables fault tolerance, spot execution, and RL branching.
3. 2611.23353 Idempotency Is Not Recovery. Ledger+target-side idempotency+reconciliation cut repeated effects from 117/200 to 0/200. This is a concrete exactly-once pattern for agent tool calls. Maps to a productizable action-ledger service.
4. 2608.13900 Agentic Transaction (ACID). Gives a coherent vocabulary and framework for atomicity/isolation/durability in agents. Database vendors can extend it into agent data platforms. Positions transactional guarantees as a buying criterion.
5. 2611.08516 Aegis OS. Replaces per-call approval prompts (45-57% of calls) with transactional CoW workspaces under kernel sandboxing. Targets the real pain of Claude Code/Codex users. Directly sellable as secure coding-agent runtime.
6. 2609.38201 TomasuLLM (and 2603.18897 PASTE). Out-of-order speculative tool execution in CoW sandboxes hides minutes-long tool latency. Latency/cost is a top deployment complaint. Fits agent-serving products.
7. 2610.39711 Sandman / 2609.22978 DSec. Production sandbox services at Amazon/DeepSeek show demand for elastic, leak-free sandboxes. Cancellation and cleanup handling is a real operational gap. Basis for managed sandbox-as-a-service.
8. 2608.03836 Resume Means Resume (with 2610.31916). Shows five agent workflow frameworks disagree on resume semantics and offers a TLA+-checked contract. Durable-execution vendors (Temporal-like) can use it as a conformance badge. Fills a trust gap for durable agents.
