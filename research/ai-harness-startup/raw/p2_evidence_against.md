# Offpeak: red-team evidence against (as of 2026-12-05)
Tags: [V] page opened/fetched; [S] search snippet or secondary; [U] assumption. Public evidence only. "Not found" = searched, nothing found.

## Ranked 8 strongest anti-points

### 1. Providers are shipping the "slow = cheaper" tiers natively; the routing layer is being absorbed. Verdict: SERIOUS (near-fatal for the OpenAI half)
- OpenAI added 2h and 8h "background" windows to the Responses API on 2026-11-17: ~30% and ~40% below Standard, same API calls, public beta. [V] https://www.usagepricing.com/blueprint/activity/openai-2026-11-17-background-window-discount (aggregator, fetched); [S] corroborated by several news sites in the search.
- OpenAI's own flex page: Flex is priced at Batch rates, caching stacks, Flex is unavailable on GPT-6.2 Astra/Sol and "won't be added to future models", and is being wound down as a beta. [V] https://developers.openai.com/api/docs/guides/flex-processing (fetched 2026-12). So the flex-tier arbitrage Offpeak lists is shrinking on the newest OpenAI models.
- Background discounts and Batch share the same per-model queued-input-token allowance. [S] search result summary, not independently opened.
- Bedrock: "Flex, Priority, Reserved" tiers exist and batch is "50% lower" than on-demand. [V] https://aws.amazon.com/bedrock/pricing/ (fetched). The 50% flex figure appears only under other providers' sections; not confirmed for Claude. [S]
- Anthropic: no flex or latency-tolerant tier announcement found on the direct API ("not found"; [S] fast.io/nops guides). The risk is that Anthropic adds one; no evidence yet. [U]
- Implication: the "real batch" discount is 50% at best; OpenAI's native 30-40% requires only a parameter change, no proxy.

### 2. Batch is structurally a poor fit for agent loops (the core product premise). Verdict: SERIOUS-to-FATAL for TAM, unquantified
- Batch is a one-shot request/response. Anthropic's doc says batches "expire if processing does not complete within 24 hours", most finish in <1h; no streaming results; each batch capped at 100,000 requests or 256 MB. [V] https://platform.claude.com/docs/en/build-with-claude/batch-processing (fetched; line items grepped).
- Each agent step depends on the previous tool result. Proxy would have to submit one batch per step, so a 20-step agent faces 20 batch queue waits (median minutes, tail up to 24h). OpenRouter's own beta data: median batch 7 min, 90% within 1h, slower for submissions 5am-noon Pacific. [V] https://openrouter.ai/blog/announcements/batch-api (dated 2026-09-22).
- Server tools do work in batch and the batch worker runs the server-side agentic loop, which helps only for Anthropic server-side tools, not client-side tool loops. [V] same Anthropic page.
- Literature: tool execution accounts for 30-80% of agent latency, and agents are interactive and sequential. [S] arXiv 2601.12967 (Sutradhara; arXiv API verified: published 2026-01-19). Counter-view: one paper argues agent serving becomes throughput-oriented like offline batch, arXiv 2606.20577 "Human-Less LLM Serving" (arXiv API verified: published 2026-05-03); I only saw the snippet [S], so this is a weak counter-point for Offpeak.
- No source found that quantifies "% of agent spend that is batchable". Not found.

### 3. Batch and caching interact badly, which hurts the "cache-aware" pitch. Verdict: SERIOUS
- Anthropic: discounts stack, but "cache hits are provided on a best-effort basis", typical 30-98% hit rate; 5-min default TTL, so use 1h cache; `max_tokens: 0` cache pre-warming is not supported in batch. [V] Anthropic batch page.
- 1h cache write costs 2x base input vs 1.25x for 5-min; read 0.1x. [S] https://platform.claude.com/docs/en/build-with-claude/prompt-caching (snippet). Agent loops with long shared prefixes are exactly where live caching already gives ~90% off input; moving a step to batch may forfeit predictable cache hits (live 0.1x reads vs best-effort in batch). Net savings may be below the headline 50%. [U] on net effect; no benchmark found.
- OpenAI: community thread reported "proper" batches not eligible for caching historically, while Flex gets caching. [S] https://community.openai.com/t/why-no-prompt-caching-for-batch-jobs/1291061 (date not captured). OpenAI flex docs say caching stacks with Flex. [V]
- OpenAI background: standard requests cannot reuse cache entries created by 2h/8h background requests. [S] search summary.
- Bedrock cut Sonnet 5.5 cache-read price by 50% effective 2026-10-07 [V] aws.amazon.com/bedrock/pricing, which further shrinks the incremental value of batch-vs-live for cached agent prefixes.

### 4. Compliance walls: batch is not ZDR-eligible. Verdict: SERIOUS for enterprise segment
- Anthropic batch page metadata: ZDR "not-eligible; 29-day retention; async storage required." [V] platform.claude.com batch page (fetched front-matter).
- Anthropic privacy article: batch/Files/caching instructions may override ZDR controls. [S] https://privacy.claude.com/en/articles/8956058
- OpenRouter retains batch inputs/results 30 days. [V] OpenRouter blog.
- The regulated enterprises with big agent spend are also those most likely to have ZDR contracts. Offpeak would be a third party holding prompts plus pushing them into a retained-storage path. [U] on segment overlap.

### 5. Crowded adjacent space; the closest analog already exists. Verdict: SERIOUS (no moat), not fatal
- Doubleword "autobatcher": drop-in AsyncOpenAI replacement that transparently batches calls; default routes to async flex tier, `completion_window="24h"` groups into 24h batches; chat.completions + embeddings; batch size 1000, flush window 10s, poll 5s; notes flex mode drops `cache_control` markers; 24h mode rejects per-request options like extra_headers. [V] https://docs.doubleword.ai/batches/autobatcher. PyPI latest release seen 2026-04-23 [S] https://pypi.org/project/autobatcher/. Targets Doubleword's own API; OpenAI support "best effort"; no Anthropic support found. [S] Doubleword raised $12M Series A May 2025 [S] https://www.doubleword.ai/resources/doubleword-series-a-announcement.
- OpenRouter Batch API (2026-09-22): 70+ models, ~50% discount, opt-in not auto-route. [V]. Vercel AI Gateway batch (50% on most models, runs on provider's batch API). [S] https://vercel.com/docs/ai-gateway/models-and-providers/batch-processing. Together batch API (50%, 24h). [S] https://www.together.ai/blog/batch-api. LiteLLM managed batches (free enterprise feature). [S] https://docs.litellm.ai/docs/proxy/managed_batches. Portkey batch blog. [S] https://portkey.ai/blog/simplifying-llm-batch-inference. Bifrost/TrueFoundry cover batch routes. [S]
- An actual "automatic classify-and-route-to-batch for agent steps" product: not found. That is both a gap (positive for Offpeak) and a hint the segment is small [U].
- Cloudflare AI Gateway: one comparison excluded it for no OpenAI/Anthropic batch docs. [S] getmaxim.ai article; Helicone/Cloudflare batch routing: not found.

### 6. Gateway layer is consolidating into acquirers, and routing startups have thin exit evidence. Verdict: MANAGEABLE (cuts both ways)
- Helicone acquired by Mintlify 2026-03-03, product in maintenance mode. [V] https://dev.to/stockyarddev/the-llm-proxy-landscape-in-2026-helicone-acquired-litellm-compromised-and-whats-next-3oon (fetched). Langfuse to ClickHouse 2026-01-16 [S]. Portkey reportedly bought by Palo Alto Networks, May 2026 [S, weakly sourced, unconfirmed]. Humanloop team to Anthropic Aug 2025 [S] https://techcrunch.com/2025/08/13/anthropic-nabs-humanloop-team-as-competition-for-enterprise-ai-talent-heats-up. Context.ai to OpenAI Apr 2025 [S]. TensorZero reported shutting down [S, single analysis piece, no date] https://byteiota.com/tensorzero-shuts-down-what-oss-llmops-cant-survive/.
- OpenRouter reportedly being acquired by Stripe (~$7.5B reported, unconfirmed) [S siliconangle via search]. Martian and Not Diamond: no shutdown/acquisition found ("not found"); thin 2026 news.
- Reading: independent LLM-middleware companies mostly get absorbed; a cost-routing wedge with no data moat is acqui-hire territory rather than a standalone business. [U]
- LiteLLM-impersonating PyPI packages (supply-chain attack discovered 2026-03-24) show proxy dependency risk. [V] dev.to page above; real LiteLLM said not compromised.

### 7. Savings-share billing is hard to sell and dispute-prone. Verdict: SERIOUS
- IT leaders "aren't sold on outcome-based software pricing"; budgeting headaches and disputes over outcome definitions. [S] https://cio.com/article/4249850/it-leaders-arent-sold-on-outcome-based-software-pricing.html. Bain: outcome pricing is a small share of market. [S] https://www.bain.com/insights/ai-pricing-a-reality-check-on-effort-usage-and-outcomes/. "Even cost savings get disputed inside the buyer's company." [S] https://www.constellationr.com/insights/news/outcome-based-pricing-pros-cons-and-nuances.
- Specific to Offpeak: baseline is contestable (customer could have used batch themselves, or OpenAI background mode, or caching). 20% of a 50% discount = 10% of baseline spend; with provider-native discounts of 30-50% available free, the "verified savings" counterfactual shrinks and invites disputes. [U]
- Evidence of actual disputes in LLM cost-savings billing: not found.

### 8. Savings pool shrinks as prices fall; proxy-adoption resistance. Verdict: MANAGEABLE (pool) / SERIOUS (trust)
- Epoch (Sept 2026 report per search): price for fixed performance falls ~47%/quarter (~13x/yr), slowing to ~32%/quarter later; earlier Epoch 2025: 9x-900x/yr, 40x/yr on a GPQA-like threshold. [S] https://epoch.ai/publications/the-plunging-price-of-thought ; arXiv 2511.23455 "The Price of Progress" (arXiv API verified, published 2025-11-28). a16z: ~10x/yr. [S] https://a16z.com/llmflation-llm-inference-cost/. Caveat: this is price for fixed capability; agent teams buy frontier models, whose list prices are flatter, and volumes grow. So a falling per-token price shrinks absolute savings only if volume does not outgrow it. [U]
- Proxy resistance: no independent survey measuring enterprises refusing gateways for privacy/latency/lock-in was found ("not found"); sources are gateway-vendor blogs. [S] Adjacent: 2025 survey of 1,000 IT leaders, 45% say vendor lock-in already hindered tool adoption (cloud generally, not gateways). [S]. OpenRouter's 5.5% fee seen as cost concern. [S] dev.to page.

## What would be decisive (single fact)
The share of a representative agent customer's spend that sits in steps with a >=10-minute tolerance, AFTER netting lost cache hits, 24h-tail risk and ZDR-ineligible traffic. If <10-15% of spend is truly deferrable, 20% of savings is ~1-1.5% of customer spend and the business is fatal; if >=40%, points 1-3 are survivable. No public data found on this; it needs customer traces. Secondary decisive fact: whether Anthropic ships a native flex/background tier (OpenAI already did on 2026-11-17).

## Overall
Strongest: #2 (sequential agents vs 24h async batch) and #1 (providers' native slow tiers). Best-case: a narrow product for eval/backfill/offline agent fleets, not general "agent step" routing. Searches used ~22 tool calls; many facts from aggregators ([S]) and should be re-verified against primary pricing pages before use.
