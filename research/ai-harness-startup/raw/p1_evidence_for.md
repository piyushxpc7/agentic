# Offpeak: strongest public evidence FOR (compiled 2026-12-05)
Tags: [V] page opened and read; [S] search snippet/secondary only; [U] assumption. "Not found" means searched, nothing. ~28 tool calls used.

## Ranked top 8 pro points

1. **Direct market-pull comp: Sapiom, agent cost router, $35M Series A (Aug 5 2026) [V]**
   https://thenextweb.com/news/sapiom-35m-series-a-ai-agent-cost-routing . Dragonfly led; seed $15M led by Accel six months earlier; $50M total; Anthropic, Menlo, Okta Ventures joined. Sits between agents and models, picks "the cheapest capable model", 270M+ transactions. Case: Polsia's Anthropic bill fell from ~$1.2M/month to ~$100K (company-supplied, ~10x). The article does not mention batch. Investors are paying for agent cost control, and Anthropic's own participation shows the provider does not see this as hostile.
   Also [S]: Concentrate AI $5M pre-seed (dealroom, Jun 12 2026), Datawizz $12.5M seed (siliconangle, Sep 30 2025), TensorZero $7.3M seed, an "OpenRouter challenger" $6M seed (semafor, 2026-10-16).

2. **Enormous, growing agent bills with dollar amounts [V]**
   OpenClaw creator: $1,305,088.81 OpenAI API in 30 days, 603B tokens, 7.6M requests (TNW, May 18 2026, https://thenextweb.com/news/openclaw-peter-steinberger-1-3-million-openai-token-bill). A dev.to analysis [V] (https://dev.to/lars_winstand/i-thought-the-13m-openai-bill-was-the-story-then-i-looked-at-what-100-agents-actually-do-all-day-iif, May 18, year not shown) lists the fleet's work as PR reviews, commit security scanning, issue dedup, benchmark monitoring: unattended, non-user-blocking work. It recommends Batch/Flex for "async jobs, evals, enrichment, and lower-priority agent work". Caveat: TNW attributes the cut to disabling Fast Mode (~$300K, -70%), not batch; no batchable share is stated.
   Other bill-shock reports [S]: $1,800 in two days from an overnight Claude Code run on an API key; a "$6,000 overnight" Medium story (Towards AI, 403 on fetch); a $400-in-one-night Indie Hackers post.

3. **Batch/flex discounts are real, stable, and stack with caching [V]**
   Anthropic docs (https://platform.claude.com/docs/en/build-with-claude/batch-processing, read 2026-12-05): batch = 50% off, "most batches finishing in less than 1 hour", 24h max, up to 100,000 requests or 256 MB per batch, batch + caching discounts stack, cache hit rates "30 percent to 98 percent" best-effort. Docs recommend the 1-hour cache for batches. Prompt-caching page [V] (https://platform.claude.com/docs/en/build-with-claude/prompt-caching): 5-min default TTL; 1h write = 2x base; read = 0.1x (0.05x on Opus/Sonnet 5.5, 0.025x on Fable/Mythos 5.1/5.2); multipliers stack with batch. OpenAI Flex [V] (https://developers.openai.com/api/docs/guides/flex-processing): billed at Batch rates plus cache discounts, synchronous call, 429 "Resource Unavailable" is not charged, fallback to standard via service_tier=auto. This is the arbitrage Offpeak sells: a 50% discount is sitting on the table and the cache-TTL economics are fiddly enough to be worth automating.

4. **Provider friction/gaps that create room for a middleman [V]**
   Anthropic batch docs: not ZDR-eligible (29-day retention); `max_tokens: 0` cache pre-warming is rejected inside batches; batches are file/async only, so there is no per-request "auto batch" and no way to chain dependent calls; processing "might be slowed down based on current demand", so requests can expire after 24h. The LLM CFO audit page [V] (https://llmcfo.com/research/batch-api-routing, Jul 12 2026, vendor) lists the same obstacles: tool-calling loops cannot chain inside a batch, separate batch rate limits, cost attribution needs metadata tags, caching may not stack on every provider. Each is a gap a routing layer would fill. They are also the product's technical risks (see below).

5. **Agent share of tokens and spend is large and rising [S/V mix]**
   Menlo Ventures 2026 State of Enterprise AI (Nov 3 2026; search snippets of HPCwire/VMblog, PDF at menlovc.com not opened) [S]: enterprise AI spend $176.8B (5.4x YoY); agents ~80% of OpenRouter tokens and up 37x since Feb 2026; Anthropic/OpenAI/Google ~69% of deployment dollars. Ramp AI Index [S] (ramp.com/data/ai-index): week ending Nov 1 2026, Anthropic ~49.3% of tracked token spend, tokens spend +10.5% in 4 weeks, blended price/MTok $0.53; Ramp itself notes cost-cutting may shift routing. Anthropic Economic Index [S]: API usage is automation-dominant (77% of business API use in Sept 2025 report). Menlo is an Anthropic investor, a bias flag.

6. **Savings-share pricing has a precedent [V on direction, no rate]**
   ProsperOps/Flexera (https://www.prosperops.com/blog/prosperops-plus-outcome-based-pricing-for-the-flexera-cloud-finops-suite/, June 2026) [V]: "purely outcome-based", "percent-of-outcome pricing model"; no percentage published. Cast AI [S]: $108M Series C (Apr 2025, TechCrunch), unicorn status Jan 2026; ARR figures conflict ($50-75M Similarweb estimate vs unreliable), so not citable. Vantage: $21M Series A (2021) [S]. The 20% figure is not corroborated anywhere I found: [U].

7. **Background / long-running agents are the growth segment [S]**
   Codex >5M weekly active users in early June 2026 (Axios 2026-06-02, 403, snippet only); Codex+ChatGPT Work 7-8M by July [S]; Claude Code ~$2.5B ARR / ~2M users in Feb 2026 [S]; Codex usage "up 10x in 6 months" (latent.space, snippet). Cursor Cloud Agents / remote-VM agents exist [S]. No task-volume or background-run counts found for Codex cloud, Cursor background agents, Claude Code background, or Devin: not found.

8. **Anecdotal "underused" and batchable-share claims [S, weak]**
   LLM CFO audits: "yes for 30-50% of spend" is fine to wait 24h (vendor, no sample size, Jul 12 2026) [V that page says it, V that it is unsupported]. dev.to "Everyone's sleeping on the easiest 50% discount" (John Medina, Jul 13, year unclear) [V]: no measured numbers; a reader comment says they "had no idea". HN "Tell HN: I cut Claude API costs from $70/month to pennies" (https://hn.svelte.dev/item/46760285, ~10 months old, 40 pts) [V]: author moved overnight work to Anthropic's Batch API ("half the price"); amounts are small ($70/month). Third-party DIY pooling tools exist (llmfleet on dev.to [S]), which suggests builders want this automated.

## Arxiv verification (via export.arxiv.org API, 2026-12-05)
- 2509.02121 "Batch Query Processing and Optimization for Agentic Workflows" (Halo), v2 2026-01-19 [V]. Serving-side, not pricing.
- 2601.22705 "CONCUR: High-Throughput Agentic Batch Inference of LLM via Congestion-Based Concurrency Control", 2026-01-30 [V]. Serving-side.
- 2608.02244 "Efficiency and Cost Alignment in Batched LLM Serving via Resource-Fair Scheduling", 2026-08-03 [V]. Serving-side.
None measures the share of agent spend that is batchable. Not found: any 26xx paper with that measurement.

## Not found (searched)
- Independent measured share of LLM/agent spend that is batch-eligible (Menlo/a16z/Ramp/Brex): not found. Brex has no AI-spend report with agent splits (only Oct 2025 "OpenAI spend +80%").
- Credible-person (Anthropic/OpenAI staff, known VCs) tweets saying batch/flex is underused: not found; only blogs.
- HN/Reddit/GitHub threads tying a large agent bill to "should have used batch": not found.
- Public savings-share rate for any LLM-cost startup: not found.

## What this proves and does not prove
It proves that investors will fund agent cost-control layers (Sapiom $50M raised, several smaller rounds, Anthropic itself investing), that agent bills reach six and seven figures with much of the work unattended, that the 50% batch/flex discount and stacking cache economics are real and documented by both providers, and that the provider APIs leave real friction (file-based async batches, no chaining, no ZDR, expiry risk). It does not prove that a meaningful share of agent spend is batch-eligible: the only figure (30-50%) is an unsupported vendor claim, and the one concrete mega-bill (OpenClaw) was attributed to Fast Mode, not to missed batching. Agent loops with dependent tool calls are structurally ill-suited to batch, so the addressable slice may be much smaller than the headline. It also does not prove willingness to pay ~20% of savings (no LLM-specific gain-share precedent or rate found; ProsperOps gives direction only), and OpenAI's own docs say Flex is not available on GPT-6.2 Astra/Sol, will not be added to future models, and is winding down, which erodes one of Offpeak's three levers. Competitors such as Sapiom address the same pain through model routing rather than batch, so the strongest demand evidence supports the problem, not Offpeak's specific mechanism.
