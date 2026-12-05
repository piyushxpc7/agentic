# S1: Efficiency primitives (cross-agent caching, compression, batch/flex routing)

Tags: [V] verified at URL this session, [S] secondary/blog/vendor claim, [U] my assumption. Searches were snippet-level; I opened few primary pages. Anything not confirmed is marked.

## Bottom line
The savings are real but the strongest levers are already provider-native or free OSS. The whitespace is thin and mostly in the unsexy middle: a fleet-level scheduler that decides tier (batch/flex/standard/priority), TTL and cache co-location per agent step, plus a shared fetch-and-distill cache. Best score is ~53/100 (tier scheduler), below the 60 bar. Verdict: do not pick this as THE venture. At best it is a wedge feature. It fails the "more valuable as agents get smarter" criterion in a specific way: smarter agents loop less wastefully and labs absorb compaction/caching.

## Evidence on measured savings

1. Provider batch: 50% off input and output, async, 24h [V] https://platform.claude.com/docs/en/build-with-claude/batch-processing ; OpenAI Batch same 50% [V] https://developers.openai.com/api/docs/pricing.md . Anthropic staff say batch + caching stack to ~95% off [S] https://simonwillison.net/2024/Oct/8/anthropic-batch-mode . Docs advise the 1-hour cache TTL for batches with shared context [V, snippet].
2. OpenAI Flex: Batch-rate prices on synchronous-style calls, beta, can 429 (not charged) and time out more [V] https://developers.openai.com/api/docs/guides/flex-processing.md . Priority was renamed "Fast mode" on 2026-07-30 and costs a premium [V] https://openai.com/api-priority-processing/ . So the tier ladder exists and is real, but each provider differs (model availability, error semantics), which is a routing problem.
3. Prompt caching in agents: 45-80% API cost cut and warns that dynamic tool results can trigger cache writes and raise latency [V] arXiv 2601.06007 (verified via arXiv API: "Don't Break the Cache", 2026-01-09).
4. Cache TTL fragility: Anthropic default TTL reportedly went 1h to 5m in March 2026; users blame quota drain; Anthropic denies it caused drain [S] https://www.theregister.com/2026/04/13/claude_code_cache_confusion/ . Claude Code issues show subagents re-caching whole context (200-430k tokens per turn) [S] https://claudeissues.com/issue/92090-bug-fable-5-1-subagents-re-cache-their-entire-context-200-430k-tokens-turn-after and ~a quarter of weighted cost in one session [S, #87215]. This is real pain, but it is a bug class the vendor will fix.
5. Tool-result caching across calls: ToolCaching arXiv 2601.15335 and TVCache arXiv 2602.10986 (up to 70% hit rate, 6.9x faster median tool calls, in RL rollouts, stateful) [V ids verified]. Characterization paper arXiv 2608.15127: a 10-min-TTL tool-result cache removes 35.2% of redundant search calls in a search QA agent but only 11.65% of web fetches in an OpenClaw-like agent [V id; numbers from snippet]. Reading: cross-call dedup gives low-double-digit savings on real agent fetches, not 90%. One anecdote: SEC-filing agent tool calls 43 to 11, cost to 26% of baseline [S, DEV post, single run].
6. Tool output compression: arXiv 2509.23586 trajectory reduction: input tokens -39.9% to -59.7%, total cost -21.1% to -35.9%, same performance [S snippet; 2025 ID, not a "26" paper]. arXiv 2611.07238 "How Do AI Agents Waste Your Money?" (2026-11-04, verified): pruning 41-46% of reasoning with little performance loss [V]. GitAuto: one 58,348-token Jest docs fetch was 28% of a PR's agent cost, ~32K extra tokens on each of 22 later turns; fixed by Haiku-summarizing fetched pages so Opus sees ~200 tokens [V] https://dev.to/gitautoai/one-web-fetch-ate-28-of-our-pr-cost-3kdc . This is the best single dollar datapoint: a 20-30% saving available from one tool-design change.

## Who already does each (absorption check)

| Primitive | Already done by | Verdict |
|---|---|---|
| Exact-match LLM response cache | Cloudflare AI Gateway (exact only, per third-party guides) [S] https://redwerk.com/blog/cloudflare-ai-gateway/ ; LiteLLM, Portkey [S] | Commodity, free |
| Semantic cache | Portkey, LiteLLM; Portkey claims 20-40% first-week savings [S vendor] | Poor fit for agents: prompts are long, unique, stateful; hit rates low [U] |
| Batch routing in gateways | LLM Gateway docs state their batch feature does NOT pass through provider 50% discount, just runs each line as regular request [V snippet] https://docs.llmgateway.io/features/batch ; Kong has async LLM requests [S] | Gap: nobody I found auto-routes non-urgent agent steps to real batch/flex. Search was shallow; LiteLLM/Portkey batch endpoints exist (Portkey blog "Simplifying LLM batch inference" [S]) but are manual submit APIs, not automatic step routing [U] |
| Context compression | Compresr (YC W26, 4 people, proxy compresses tool outputs) [S] https://ycombinator.com/companies/compresr ; The Token Company (YC W26) [S]; Headroom OSS ("cut 50-90%") [S] | Occupied by YC startups and OSS; labs ship compaction natively (already in 07_rejected T18) |
| Web fetch distill | Claude web search/fetch can filter inside code execution before context [S]; GitAuto built own in a day | Provider-native, trivially DIY |
| Cross-subagent shared content cache | Feature request #43863 open [S] https://claudeissues.com/issue/43863-feature-request-cache-classifier-shared-content-cache-for-designated-folders-acr ; no vendor answer found | Whitespace exists but it is a harness feature request, so vendor-absorbable |

## Hypotheses (9) and quick verdicts

1. Gateway-grade exact/semantic LLM cache for agents. REJECT: Cloudflare, LiteLLM, Portkey free/bundled; agent prompts rarely repeat.
2. Cross-agent shared tool-result cache (HTTP/doc fetch dedup, TTL, invalidation). Buyer: teams with 10+ parallel agents. $: 12-35% of redundant fetch calls [V 2608.15127] times small share of bill. KEEP as feature (H-A below), weak standalone.
3. Fetch-and-distill proxy (cheap model extracts, big model sees 200 tokens). $ real (GitAuto 28% of one PR) but DIY in a day, Claude native filtering, Compresr/Headroom. REJECT standalone, fold into H-A.
4. Tool-output/context compression API. REJECT: YC-funded Compresr, Token Company, OSS Headroom, lab compaction.
5. Automatic batch/flex tier router for non-urgent agent steps (KEEP, H-B). Real 50% on eligible tokens; whitespace partial.
6. Prompt-cache-aware scheduler across agents (co-locate same-prefix agents within TTL, pre-warm, keepalive pings, fork from shared prefix). Folded into H-B. Evidence of pain: TTL regression, subagent re-cache bugs [S]. Risk: Anthropic fork-subagent already shares cache ("90% savings" blog) [S] https://finisky.github.io/en/claude-code-fork-cache/ .
7. Background-work scheduler exploiting off-peak discounts. REJECT: I found no current major provider with time-of-day pricing in this session [U, not searched deeply]; and quota-aware scheduling is already rejected.
8. Savings-share "agent FinOps" autopilot (ProsperOps model). Precedent is real: ProsperOps charges a share of realized savings, rate not public, measured by provider billing [V] https://www.prosperops.com/pricing/ . But AWS commitments have a clean billing counterfactual; LLM batch/cache savings counterfactual is arguable, and Vaudit/AI-bill-audit is already rejected. Pricing model only, not a product.
9. Reasoning-token / step pruning (arXiv 2611.07238). REJECT: model/harness-side; needs model access; labs own it.

## Deep check 1: H-B Tier router + cache-aware scheduler ("agent step scheduler")
What: SDK/proxy that classifies each agent step (human-waiting vs background: evals, code review sweeps, doc summarization, memory consolidation, bulk extraction), sends background steps through real Batch/Flex, holds cache-sharing agents within TTL, chooses 1h vs 5m TTL by predicted reuse gap, and reports realized savings.
Buyer: platform/infra lead running 20+ agents or a coding-agent-at-scale team spending $5k+/mo on API [U].
$: batch halves eligible tokens. If 30% of a fleet's tokens are background-eligible [U], saving is 15% of the bill; at $20k/mo that is $3k/mo, so a 20% savings share is $600/mo. That meets the $500-2000 target only at $20k+/mo of spend and only if the 30% assumption holds [U]. Note most agent loops are multi-turn synchronous, which batch cannot serve (each step needs the prior result; ~24h SLA) [U inference].
Competitors: gateways have manual batch endpoints; no one found with automatic step-level tiering (shallow search). Doubleword/OpenRouter batch routing not verified (search returned nothing).
Absorption: HIGH. OpenAI Flex/Fast and Anthropic batch are provider APIs; a provider can add "auto" tier or discount-by-delay. Anthropic and OpenAI have both already expanded tiers (Fast rename 2026-07-30).
Moat: scheduling policy and per-provider quirk handling (429 on Flex, TTL regressions); real but thin, replicable by LiteLLM in a release.
Score (rating*weight/10):
- Pain 5*15/10 = 7.5
- WTP 5*15/10 = 7.5
- TechDiff 6*10/10 = 6
- Market 6*10/10 = 6
- Whitespace 5*10/10 = 5
- Timing 6*10/10 = 6
- Feasibility 6*10/10 = 6 (needs per-provider batch semantics; async agent SDK hooks)
- Moat 4*10/10 = 4
- CAC 5*5/10 = 2.5
- VC 5*5/10 = 2.5
Total = 53.0

## Deep check 2: H-A Fleet fetch cache + distill proxy
What: shared HTTP/doc/search proxy for all of a team's agents: dedup with TTL and conditional GET, extraction by a cheap model per task prompt, store extracts, report tokens avoided.
$: GitAuto-class waste (28% of a PR) is real [V], but dedup of web fetches measured only 11.65% [V id] and distill is a 1-day DIY.
Absorption: HIGH (Claude web fetch filtering; harness caches; Compresr/Headroom).
Score:
- Pain 6*15/10 = 9
- WTP 4*15/10 = 6
- TechDiff 4*10/10 = 4
- Market 5*10/10 = 5
- Whitespace 3*10/10 = 3
- Timing 7*10/10 = 7
- Feasibility 9*10/10 = 9
- Moat 3*10/10 = 3
- CAC 6*5/10 = 3
- VC 3*5/10 = 1.5
Total = 50.5

## Honest verdict
Neither clears 60; both are below the 51.5 CI fallback. Savings are real (batch 50%, caching 45-80%, distill 20-35% [V/S]) but they accrue to anyone who flips a provider setting, and the biggest dollar lever (don't re-send a 58k-token page for 22 turns) is a one-line tool design fix. The "smarter agents" test inverts: smarter agents plan fewer redundant fetches and labs bundle the fixes. Savings-share pricing precedent (ProsperOps [V]) is the only structurally interesting part, but LLM savings lack a billing-verified counterfactual unless built on provider usage logs (which the rejected Vaudit already does).

## If forced: 30-day MVP for H-B (kill-test version)
- Week 1: Python/TS proxy, OpenAI-compatible, tags steps via header/metadata `priority: background`; implement Anthropic Message Batches and OpenAI Batch/Flex adapters with polling and result fan-in; deterministic fallback to sync on 429/timeouts.
- Week 2: cache-aware layer: group same-prefix requests, set `cache_control` TTL by predicted reuse gap; telemetry reading `cache_read/creation` tokens from usage fields.
- Week 3: savings ledger (counterfactual = same tokens at standard price), dashboard, Claude Code/Agents SDK adapters.
- Week 4: free "savings audit" CLI on usage logs to demonstrate dollar figure; pricing 15-20% of realized savings, floor $99/mo.
Public GTM (no outreach): GitHub issues on claude-code (#43863, #92090, #87215 threads) as answers with the OSS tool, HN Show post with measured savings on public agent traces, dev.to cost write-ups, LiteLLM plugin listing.

## Kill reasons
- Agent loops are sequential; batch/Flex eligible share may be <15% of tokens, giving savings share <$300/mo for most accounts [U].
- Providers can ship "auto-batch" or longer default TTL in one release (TTL was already changed twice in 2026 [S]).
- LiteLLM/Portkey/Cloudflare can add the router as a plugin; moat is policy tuning only.
- Savings-share needs trust in the counterfactual; buyers can compute it themselves.
- Test before building: scan public Claude Code/agent trace datasets for the fraction of tokens in non-interactive steps; if <25%, kill.

## Search gaps
No measured end-to-end fleet savings from auto-batching found; OpenRouter/Helicone/Doubleword capabilities not verified; arXiv IDs verified via arXiv API: 2601.15335, 2602.10986, 2601.06007, 2608.15127, 2611.07238 (all exist, 2026 dates). Abstract details beyond titles for the first four come from search snippets.
