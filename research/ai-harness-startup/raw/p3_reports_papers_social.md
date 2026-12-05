# Offpeak evidence: reports, papers, social, adjacent companies (collected 2026-12-05)

Tags: [V] verified by me against a primary page or the arXiv API; [S] seen only in search snippets or secondary summaries; [U] unverified or conflicting. Sign: (+) supports Offpeak, (-) opposes, (0) neutral. Dates are as given by the source.

## A. Industry reports and surveys

1. Menlo Ventures, mid-year LLM update, 2025-07-31. https://menlovc.com/2025-mid-year-llm-market-update/ . Enterprise LLM API spend $8.4B, up from $3.5B in Nov 2024. Anthropic 32% share (usage-based), OpenAI 25%, Google 20%. (+) Fast-growing spend pool. [S] (figures via press coverage and snippets)
2. Menlo Ventures, State of GenAI in the Enterprise, 2025-12. https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise/ . Survey of about 500 US enterprise decision-makers. Anthropic 40%, OpenAI 27%, Google 21%. Press release headline: enterprise gen-AI investment $37B in 2025. (+) Spend is concentrated in 2-3 vendors that all offer batch tiers. [S]
3. a16z, "How 100 Enterprise CIOs are Building and Buying Gen AI in 2025", 2025-06. https://a16z.com/ai-enterprise-2025/ . CIOs expect about 75% LLM budget growth. Innovation-budget share fell from about 25% to 7% (spend is now permanent IT budget). 37% use 5+ models. The report argues for intelligent model routing. (+) Budget owners now care about cost. (0/-) Multi-model routing is already a known pattern, so competitors exist. [S]
4. a16z newer CIO survey, reported in 2026 coverage. Average enterprise LLM spend roughly $2.5M (2024) to $7M (2025); a different outlet says $4.5M to $7M. [U] Baselines conflict, so do not quote without the primary report. (+)
5. Ramp AI Index, monthly, through Oct 2026. https://ramp.com/data/ai-index . Overall business AI adoption 56.8%, Anthropic 44.8%, OpenAI 40.6%. Anthropic share of token spend 49.3% (Oct) vs 53.2% (Sep). Anthropic passed OpenAI on adoption in the May 2026 release. 16% of businesses pay both vendors (Feb 2026 analysis). Ramp changed its method in June 2026 toward spend intensity, so series are not fully comparable. (+) Real card-spend data; multi-vendor buyers are the target customer. [S] (via search summary; spend splits conflict between snapshots)
6. FinOps Foundation, State of FinOps 2026, released 2026-02-19. https://data.finops.org/ . Reported: 1,192 respondents representing $83B+ cloud spend. 98% manage AI spend (vs 63% in 2025 and 31% in 2024). "FinOps for AI" is the top forward priority. AI value quantification is unsolved. (+) A budget line and an owner role now exist. [S] (vendor blogs restating; I did not open the primary PDF; prior-year figure differs by source)
7. Gartner press release, 2025-06-25. https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027 . Over 40% of agentic AI projects will be canceled by end of 2027, citing escalating costs, unclear value, and weak risk controls. No inference-cost figure in the release. (+) cost is named as a cause; (-) may mean the market shrinks. [V] (listed on gartner.com; text seen via search)
8. TechTimes, 2026-06-01. https://www.techtimes.com/articles/317542/20260601/ai-agent-economics-token-tax-locks-gross-margins-30-points-below-saas-baseline.htm . Claims agent-product gross margins about 30 points below SaaS baseline. (+) [U] I only saw the headline.
9. ICONIQ State of AI, Jan 2026 (via search summary). AI-native product gross margins projected at about 52% for 2026. (+) Margin pain is real. [S]
10. Cursor pricing history: usage-based switch June 2025, apology and refunds (Simon Willison, 2025-07-05, https://simonwillison.net/2025/Jul/5/cursor-clarifying-our-pricing ). Analyst estimate of negative gross margin (about $650M paid to Anthropic vs about $500M revenue) is [U]. (+) Margin pressure at a leading agent product. [V] for the pricing episode, [U] for margin numbers.

Not found: Sequoia, Bessemer, Retool, and "State of AI Agents" cost-specific findings. I ran one combined search and it returned only a16z. Not retried.

## B. Academic papers (arXiv IDs verified through the arXiv API on 2026-12-05 unless noted)

11. 2610.34817, "Silent and Costly: Characterizing and Detecting Prompt-Caching Mis-Integration in LLM Agents", 2026-10-26. Study of 120 caching-related PRs in 10 open-source agent systems. Most mis-integrations fail silently; CacheLint tool gets 0.71 precision and 0.78 recall. (+) Strongest direct evidence that agent builders get caching wrong and lose money without noticing. [V]
12. 2611.15911, "Smart Model Routing for Order-of-Magnitude LLM Cost Reduction", 2026-11-11. Formal routing framework; numerical example of about 10x blended cost reduction under stated assumptions; published routers range roughly 2x to one-fifth cost. (0/-) Model routing and cascades give larger savings than tier routing's 50%, and they overlap with Offpeak. Illustrative numbers, not an empirical study. [V]
13. 2610.35509, "Governing Enterprise AI Traffic at Scale: ... Multi-Vendor LLM Gateway on Envoy" (PayPal), 2026-10-26. Large enterprise built its own gateway with budget policy, token metering and prompt-cache shaping. (-) Large buyers build in-house gateways. (+) Confirms the need for the control point. [V]
14. 2605.00528, "SAGA: Workflow-Atomic Scheduling for AI Agent Inference on GPU Clusters", 2026-05-01. Treats chained agent calls as one workflow for KV-cache reuse; 1.64x lower task completion time vs vLLM with prefix caching; about 30% lower peak throughput than throughput-optimal batching. (0) Self-hosted GPU scheduling, not API-tier routing, but shows the cache-vs-batch tension. [V]
15. 2602.06502, "DualMap: Cache Affinity and Load Balancing for Distributed LLM Serving", 2026-02-06. Cache affinity while the TTFT SLO holds, load-aware routing when the SLO is at risk. (0) Closest published analogue to cache-aware scheduling, for self-hosted serving. [V]
16. Older SLO work, 2025 (outside 26xx). 2504.14966 (SLO-aware scheduling, simulated annealing), 2508.01002 (SLAI), 2504.20068 (Tempo). (0) Serving-side only. [S]

Gap: I found no 26xx paper on deadline scheduling of agent steps onto provider batch/flex tiers. That specific idea looks unpublished, which suggests either whitespace or no demand. I did not find FrugalGPT-style work newer than the 2611.15911 survey.

## C. Social and blog evidence

HN (indexable via site-restricted search). Takeaways are from search summaries of the thread titles and snippets; I did not open threads or read comments, so [S]:
17. "Claude 5-minute prompt cache vs GPT 30-minute cache: the cost of pauses", https://news.ycombinator.com/item?id=50717029 . Cache TTL is a major cost lever; commenters disagree whether the 1-hour option pays off. (-) for batch: any step delayed past the TTL loses cache hits, so deferral to batch conflicts with caching. [S]
18. "Claude Code's API billing depends on how often the cache expires", https://news.ycombinator.com/item?id=50467233 . A keep-alive ping reportedly cut run cost about 20% ($35.35 to $28.30 on 89 tasks), but the result came down to 4 tasks. (+) Cache mismanagement is a real, fixable cost; also evidence that cache-aware scheduling has value. [S]
19. "Tested OpenAI's prompt caching across models. Found undocumented behavior", https://news.ycombinator.com/item?id=46070749 . (+) Caching behavior is opaque. [S]
20. "Built an AI Agent from Scratch to Measure Token Costs", https://news.ycombinator.com/item?id=46045969 . Costs compound with conversation depth. (+) [S]
21. "More tokens, less cost: why optimizing for token count is wrong", https://news.ycombinator.com/item?id=47326918 . Output tokens and cache hit rate dominate cost. (0) [S]

Blogs (secondary, mixed quality):
22. dev.to, "Your AI agent's bill tripled overnight: the prompt cache broke, not the model", https://dev.to/speed_engineer/your-ai-agents-bill-tripled-overnight-the-prompt-cache-broke-not-the-model-32b2 . (+) [S]
23. dev.to, "My prompt caching change made the bill go up", https://dev.to/amdmsz/my-prompt-caching-change-made-the-bill-go-up-heres-what-i-got-wrong-1k3a . (+) [S]
24. dev.to, "When prompt batching made my LLM app more expensive", https://dev.to/ahikmah/when-prompt-batching-made-my-llm-app-more-expensive-5gf5/comments . (0/-) Optimizations can backfire, so verified savings is the right pitch, but so is the risk of making things worse. [S]
25. OpenAI community, "Why no prompt caching for batch jobs?", https://community.openai.com/t/why-no-prompt-caching-for-batch-jobs/1291061 . Reported that Batch API requests lacked cache discounts while Flex gets them. (-/+) Batch vs cache is a real trade-off Offpeak would arbitrage. Anthropic docs say discounts stack; the sources disagree and need a check on current provider docs. [S]

Provider facts (secondary summaries, check official pricing pages):
26. Anthropic Message Batches: 50% off input and output; 24h expiry; stackable with caching per Anthropic docs. https://platform.claude.com/docs/en/about-claude/pricing . OpenAI Flex: batch rate, beta, limited models. https://developers.openai.com/api/docs/guides/flex-processing . Bedrock Flex 50% off per one comparison (https://www.beri.net/article/llm-batch-vs-flex-vs-priority-pricing-openai-anthropic-gemini-bedrock-2026 ). (+) The discount is real and standardized. (-) Providers can ship this arbitrage themselves, and the discount is capped at about 50%. [S]

X/Twitter: not found. Site-restricted and unrestricted searches returned no x.com posts. Treat X as not indexable here. Reddit: the search tool blocks reddit.com, so not found.

## D. Adjacent companies and savings-share economics

27. Vantage: $21M Series A (Mar 2023, Scale Venture Partners; a16z participated), about $25M total, "manages over $1B annualized cloud costs" for customers. No ARR disclosed; no later round found. https://www.vantage.sh/blog/vantage-raises-21m-series-a . (-) Cost-visibility tooling is a slow, small-ticket business. [S]
28. CloudZero: Sacra estimates $42M ARR in Mar 2026, up from about $31.5M at end of 2025 (the "757% YoY" title looks inconsistent with those numbers, so [U]). Series C $56M per CB Insights; total about $119M. Charges tiered on spend, not savings. https://sacra.com/research/cloudzero-at-42m-arr-growing-757-yoy/ . (-) A decade-old category leader is well under $100M ARR. [U]
29. ProsperOps: $72M round (Feb 2023, H.I.G. Growth), charges a percentage of savings, claims 40% average savings and $334M saved (company claims). CB Insights lists a Jan 2026 acquisition by Flexera, with a single source. https://techcrunch.com/2023/02/23/cloud-optimization-startup-prosperops-lands-72m-investment/ . (-) The only pure savings-share peer raised modest capital, no public ARR, and may have been acquired rather than reaching $100M. [S/U]
30. Cast AI: $108M Series C (Apr 2025, reported $900M valuation) and a Jan 2026 round past $1B valuation; ARR not disclosed; CEO said margins are healthy. https://techcrunch.com/2025/04/30/cast-ai-raises-108m-to-get-the-max-out-of-ai-kubernetes-and-other-workloads . (+) Automation-led optimization can reach unicorn valuation. No ARR, so scale is unproven. [S]
31. Portkey: $15M Series A, 2026-02-19, Elevation Capital with Lightspeed. https://portkey.ai/blog/series-a-funding/ . One source claims a May 2026 Palo Alto Networks acquisition, which is [U]. (0) [S]
32. Helicone: reportedly joined Mintlify in 2026 (sources conflict). Martian: $9M seed (2023), pivoted toward interpretability. Not Diamond: about $2.3M seed (2024). No later rounds found. (-) LLM-cost routers and observability have so far produced small outcomes. [U/S]

Scaling inference. Savings-share on cloud has not publicly reached $100M ARR in any peer I found. The best public numbers are CloudZero at about $42M (estimate) and Cast AI at a $1B+ valuation without disclosed ARR. Rough arithmetic (mine, not sourced): at a 20% share of savings and an assumed 25-35% realized savings, $100M ARR needs roughly $1.4B-$2B of managed LLM spend moving through the proxy. Menlo's $8.4B mid-2025 pool (and larger since) makes that conceivable but implies a 15-25% share of all enterprise LLM API spend, which is far above what a startup can plausibly capture. Only a fraction of spend is deferrable.

## Ten most decision-relevant sources

| # | Source | Date | Takeaway | Sign | Tag |
|---|---|---|---|---|---|
| 1 | arXiv 2610.34817 Silent and Costly (prompt-caching mis-integration) | 2026-10-26 | Silent caching bugs are common in agents | + | V |
| 2 | Anthropic and OpenAI batch/flex pricing docs | 2026 | 50% off async; stacks with cache per Anthropic | +/- | S |
| 3 | HN 50717029 (5-min vs 30-min cache) | 2026 | Deferral conflicts with cache TTL | - | S |
| 4 | OpenAI forum, no caching for batch jobs | 2025-26 | Batch vs cache trade-off exists | +/- | S |
| 5 | FinOps Foundation State of FinOps 2026 | 2026-02-19 | 98% manage AI spend; FinOps for AI top priority | + | S |
| 6 | Ramp AI Index | through 2026-10 | Real spend growth, multi-vendor buyers | + | S |
| 7 | a16z CIO survey | 2025-06 | Budgets +75%, permanent IT budget, routing endorsed | + | S |
| 8 | arXiv 2611.15911 Smart Model Routing | 2026-11-11 | Model routing may give about 10x, larger than tier routing | - | V |
| 9 | CloudZero (Sacra) / ProsperOps / Vantage | 2023-2026 | No savings-share peer shown at $100M ARR | - | U/S |
| 10 | Gartner agentic AI cancellation forecast | 2025-06-25 | 40%+ canceled, cost cited | +/- | V |

## Unfindable or unresolved
- Any X/Twitter posts or threads (not indexed); Reddit (blocked by the tool).
- Primary-source pages for Sequoia, Bessemer, Retool and State of AI Agents cost data; FinOps Foundation PDF not opened.
- ARR for Vantage, Cast AI, ProsperOps, Portkey, Helicone, Martian, Not Diamond; ProsperOps and Portkey acquisition claims need a second source.
- Any 26xx paper on scheduling agent steps against batch deadlines, or on measured batch-vs-cache interaction across providers.
- Share of agent traffic that is actually deferrable (no survey found).
- Primary HN thread contents (only titles and snippets seen).
