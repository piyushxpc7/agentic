# T40 (trace-driven agent cost compiler) - hostile demand / WTP review (2026-12-05)

Tags: [V] = read on the page via fetch; [S] = seen only in a search-result summary or secondary coverage; [U] = unverified or not found.
Effort: about 44 searches/fetches. Several fetches were 403 or paywalled (Gartner press release, fourweekmba, Menlo PDF returned no text). Search summaries are model-generated and can be wrong, so [S] figures need a second check.

## SCORE (demand-side only): 30 / 45 raw = 67 / 100 normalized. Verdict: MODERATE (leaning weak on WTP and on independent-vendor viability)

| Dimension | Raw | Max | Reason |
|---|---|---|---|
| Pain | 10 | 15 | Cost shock is real and widely reported, but mostly coding-seat spend, and cheap fixes exist. |
| WTP | 7 | 15 | Savings-share precedent exists in infra FinOps. LLM-cost vendors have little visible independent revenue. |
| Market | 5 | 10 | Bottom-up gets to roughly $30-70M ARR plausibly. $100M needs heroic penetration. |
| Timing | 6 | 10 | Spend is rising and a "belt-tightening" phase is real. But prices fall fast and labs and gateways are bundling routing. |
| CAC | 2 | 5 | Buyer ownership is split across CTO, FinOps and CFO. Free analysis helps top of funnel only. |

## 1. Real spend

- Bain, 150 CFOs at companies with >$1B revenue (Oct 2026): 77% report unexpected agentic AI costs, 19% say they were significant, 16% can forecast next-quarter agent cost within 10%, 30% have spend limits, 17% can auto-stop an agent. [V] https://www.bain.com/insights/ai-agents-are-spending-are-cfos-in-control/
  - Hostile reading: only 17% are highly concerned (headline of the press release) [S] https://www.bain.com/tr/about/media-center/press-releases/2026/77-of-cfos-and-finance-leaders-report-unexpected-agentic-ai-costs-but-only-17-are-highly-concerned-bain-company/. 61% say returns met or exceeded expectations [S]. Most surprises are minor.
  - Bain's own example: the same Cursor dev task cost $1,339 to $10,565 depending on model mix. That 8x spread supports the routing thesis. [V] same Bain URL.
- Ramp (card data): median firm spends $11.38 per employee per month on AI, top 10% $611, top 1% $7.45K. Total spend per firm is not given. Even the top 1% is less than half an engineer's salary. Firms are choosing cheaper models, but total spend is rising faster than the switching. [V] https://ramp.com/data/ai-index-june-2026
  - Anthropic had 58.7% of Ramp token spend in Oct 2026. [S] https://ramp.com/data/ai-index
- a16z CIO survey (100 G2000 execs): average LLM spend about $4.5M to $7M, expected $11.6M in 2026. 81% use 3+ model families. Enterprises moved from fine-tuning to prompting and routing. [V] https://a16z.com/leaders-gainers-and-unexpected-winners-in-the-enterprise-ai-arms-race/
  - Hostile reading: a $7-12M average is a few thousand dollars per month per use case once divided across many apps. The sample is large enterprises only.
- Menlo: $37B enterprise gen-AI spend in 2025, up 3.2x. [S] https://menlovc.com/perspective/2025-the-state-of-generative-AI-in-the-enterprise/. A later Menlo 2026 report is cited as showing $176.8B by Sep 2026, but the PDF did not extract, so [U] https://menlovc.com/wp-content/uploads/2026/11/menlo_ventures_enterprise_ai_report-2026-110326.pdf
- Anthropic IPO filing: more than 11,900 customers spending >=$100K per trailing 12 months at 30 Sep 2026, about 1,900 at >=$1M, about 250 at >=$10M. [S] https://techcrunch.com/2026/10/26/anthropics-ipo-filing-reveals-its-strategy-for-keeping-enterprise-customers-hooked/ and https://cryptobriefing.com/anthropic-11900-customers-100k-annual-spend/. A secondary analysis says 74% of revenue comes from the top cohort. [S] https://fourweekmba.com/ai-anthropics-6000-100k-customers-bring-in-74-of-revenue/ (403 on fetch, so [U] for the 74%).
  - This is the best available distribution proxy. About 11,900 Anthropic customers are above roughly $8.3K/mo. The tail below that is large, and revenue is concentrated in a few thousand firms.
- OpenRouter/a16z State of AI: over 100T tokens analysed, usage is increasingly agent-style loops. [S] https://openrouter.ai/state-of-ai. No dollar distribution found.
- Named blowups:
  - Uber exhausted its 2026 AI budget by April, mostly Claude Code and Cursor seats. [S] https://fortune.com/2026/05/26/uber-coo-ai-spending-tokens-claude-code/. A reported $1,500/month per-employee cap is [S] https://analyticsindiamag.com/ai-news/uber-limits-ai-coding-tool-spend-to-1500-per-employee-a-month-report.
  - Uber's fix, per its CTO, was prompt caching, a changed default model, evaluating new models, and showing engineers their own cost per hour. No third-party tool was named. [V] https://fortune.com/2026/08/07/uber-ai-spending-tokenmaxxing-is-over-cto/
  - Microsoft cancelled most internal Claude Code licenses in one division. Reported cost was $500-2,000 per engineer per month. [S] https://the-decoder.com/microsoft-pulls-claude-code-licenses-and-pushes-developers-back-toward-its-own-ai-tool/. The official reason is consolidation.
  - These are coding-assistant seats, not the production multi-step agents T40 targets.
- AI-native margins: ICONIQ projects 52% gross margin in 2026 (45% in 2025, 41% in 2024), inference is about 23% of revenue at scaling firms, and Cursor built its own Composer models to fix margin. [S] https://www.techtimes.com/articles/317542/20260601/ai-agent-economics-token-tax-locks-gross-margins-30-points-below-saas-baseline.htm [V on fetch, but it is secondary reporting]. Replit gross margin swung from -14% to 36% in 2025. [S] https://sacra.com/chat/h/810d91d8-78a4-43b5-9917-153465800474/
  - The biggest cost-sensitive players respond by training their own models. They do not buy a third-party compiler.
- Gartner (Aug 2026): inference cost per agentic workflow rises more than 5x through 2028 even as token prices fall. Agents use 5-30x more tokens than a chatbot. [V] via https://venturebeat.com/orchestration/gartner-says-agent-costs-will-rise-fivefold-by-2028-even-as-tokens-get-cheaper-here-is-how-to-keep-them-in-check and https://www.cio.com/article/4210792/ai-inference-is-getting-cheaper-but-your-agents-are-getting-more-expensive-2.html. The Gartner press release itself returned 403. https://www.gartner.com/en/newsroom/press-releases/2026-08-17-gartner-predicts-ai-inference-costs-per-agentic-workflow-will-increase-more-than-fivefold-through-2028
- Distribution answer for >$2k, >$10k and >$50k per month on agent tokens: [U]. No public source gives a count of firms by agent-token spend. Proxies only:
  - Anthropic about 11,900 customers at >=$100K per year. [S]
  - LangChain survey: 57% of 1,300+ self-selected practitioners have agents in production. [S] https://langchain.com/state-of-agent-engineering
  - FinOps Foundation: 98% of 1,192 respondents now manage AI spend (up from 31% two years earlier). [S] https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1

## 2. Teams actively cut costs, and the verification gap

- VB Pulse (Sep 2026, 109 respondents): 31% of orchestration-platform users send routine high-volume agent tasks to cheaper models. 21% have nothing that automatically stops agent token spend. [V] https://venturebeat.com/orchestration/gartner-says-agent-costs-will-rise-fivefold-by-2028-even-as-tokens-get-cheaper-here-is-how-to-keep-them-in-check
- VB Pulse (Oct 2026, 100+ employee firms, n not stated): 47% swapped a production model in the last 12 months. 64-70% of swappers needed "a few weeks or more" of extra engineering. 45% of swappers saw performance drop and either reworked the app or reverted. [V] https://venturebeat.com/ai/swapping-ai-models-is-easier-said-than-done-for-most-companies-it-takes-weeks-vb-intelligence-finds
  - This is the strongest pro-T40 evidence: the verification gap is real and measured.
  - Against T40: nearly half already swap models, so teams do not appear paralysed. They absorb the cost with in-house evals.
- Microsoft dev team: per-token discounts did not hold per task. One task was 3.7x more expensive per run on the newer model, another 12% cheaper. [S] https://developer.microsoft.com/blog/not-all-model-upgrades-are-upgrades/ Eval vendors (Arize, Braintrust, LangSmith) publish "test a cheaper model in your agent" guides. [S] https://arize.com/blog/how-to-test-a-new-model-in-your-agent/. So the replay/eval wedge is crowded.
- Common levers, in order of ease: prompt caching, default-model change, caps and quotas, batch APIs, routing, then fine-tuning or own models. A PwC study of 500 agent sessions found caching cut cost 41-80% across OpenAI, Anthropic and Google, but naive caching can raise latency. [S] https://dev.to/akaranjkar08/uber-burned-its-2026-ai-budget-by-april-the-agentic-cost-crisis-5531 (blog quoting PwC, Jan 2026).
- "Cut 50-90%" stories: all are blogs or vendor posts. Examples are a logistics client going $40K to under $12K per month, and routing-only 45%. [S] https://dev.to/dishant_sethi/llm-cost-optimization-cut-ai-inference-costs-47-80-without-sacrificing-quality-6f4. No audited case study found. Most levers are free and DIY, which caps what teams will pay.

## 3. Willingness to pay: precedents

- Zesty: entry model is 25% of generated savings, plus a flat tier of about $500/month plus per-vCPU. [S] https://zesty.co/pricing and https://docs.zesty.co/docs/bf09-what-is-the-pricing-model
- Cast AI: savings-share of about 15-20% reported by a competitor blog (Usage.ai). 2,100 customers, Series C $108M at roughly $850M-1B valuation. No ARR disclosed. [S] https://www.usage.ai/blogs/finops/tools/cast-ai-pricing/ and https://techcrunch.com/2025/04/30/cast-ai-raises-108m-to-get-the-max-out-of-ai-kubernetes-and-other-workloads
- ProsperOps: "small percentage of realized savings", rate not public, free analysis first. [S] https://www.prosperops.com/pricing/
- Sedai: flat per-vCPU unit pricing plus annual commit, not gain-share. [S] https://sedai.io/pricing.md
- CloudZero: Sacra lists about $42M ARR (March 2026). The "757% growth" in the page title is implausible and the page is paywalled, so [U] on the figure. https://sacra.com/research/cloudzero-revenue-growth-valuation/ Vantage: $25M raised, 300+ customers managing $1B+ cloud spend, no revenue disclosed. [S] https://www.businesswire.com/news/home/20230308005269/en/Vantage-Raises-21-Million-Series-A-to-Help-Companies-Manage-and-Optimize-Their-Cloud-Costs
- Typical savings-share is 15-25%. The precedent works when savings are measurable against a billing baseline (commitments, rightsizing).
- LLM-cost tools are weak evidence:
  - Helicone was acquired by Mintlify in March 2026 and is in maintenance mode. [S] https://dev.to/stockyarddev/the-llm-proxy-landscape-in-2026-helicone-acquired-litellm-compromised-and-whats-next-3oon
  - Portkey raised a $15M Series A in Feb 2026 and was reportedly acquired by Palo Alto Networks in May 2026. [S] https://www.truefoundry.com/de/blog/the-portkey-acquisition-is-a-wake-up-call-heres
  - Martian raised a $9M seed. Not Diamond raised about $2.3M. A Sacra figure of $50M annualized for Not Diamond is duplicated on both company pages, so [U]. https://enterprisedna.co/resources/ai-map/company/not-diamond
  - Both routers have raised little, and no verifiable ARR was found.
  - Net: no public independent LLM-cost-optimizer company with verified ARR above roughly $10M. Standalone gateways and routers were absorbed or stalled. [U for ARR]
- Hostile point: infra gain-share works because the baseline (the bill) is observable and the change is deterministic. LLM savings carry a quality risk. A buyer who pays 15% of savings still carries the regression risk, so they will demand guarantees, and the vendor must build a verifier it can be held to. That is a liability, not just a feature.

## 4. Buyer

- Ownership is split. FinOps teams mostly report to CTO/CIO (over 80% CIO/CTO-aligned per a Foundation executive, [S]; 78% / 8% CFO figure is [U] from a blog). Deloitte Q3 2026: nearly 80% of CFOs say finance has a formal role in AI decisions. [S] https://www.deloitte.com/us/en/insights/topics/business-strategy-growth/3q-2026-cfo-signals-survey.html. CloudZero: ownership location does not change capability. [S] https://www.cloudzero.com/blog/who-owns-ai-budget. BCG via TechTarget: 80% of AI spend sits outside IT budget. [S] https://www.techtarget.com/it-strategy/feature/FinOps-for-AI-How-CIOs-are-navigating-tokenomics
- Uber's CTO framed cost as an engineering problem and solved it in-house. [V] Fortune URL above. The champion is an engineering lead, the check-writer is split, and the sale needs trace access (security review). Sales cycle: [U], no data found. Expect 2-4 months for enterprise security review (assumption).

## 5. Price trend

- Epoch (Mar 2025): price to hit a fixed capability fell 9x to 900x per year, for example GPT-4-level GPQA about 40x per year. Authors note it is unclear the fastest drops persist. [V] https://epoch.ai/data-insights/ai-inference-price-trends. A later Epoch figure of about 13x per year is [S] https://cryptobriefing.com/epoch-ai-costs-decline-13-fold-annually/. A counter-paper says benchmark run costs stayed flat or rose. [S] https://arxiv.org/abs/2511.23455
- Gartner: token cost down over 90% by 2030, workflow cost up 5x through 2028. [V] CIO URL above. Volume outgrows price per task, so absolute dollars at stake rise.
- Hostile reading: frontier-capability users keep paying frontier prices, which supports T40. Equal-capability prices falling 10x or more per year means a "downshift" saving of 2-5x shrinks as every user also gets cheap models by default, and labs' own routers (not verified here) compete. Artificial Analysis shows a 13x cost-per-task spread between leading models, so routing headroom exists. [S] https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index

## 6. Market size (my assumptions, not sourced facts)

- Firms with production agents spending >$5K/month: [U]. Proxy from Anthropic's 11,900 customers at >=$100K per year, plus about 1.5-2.5x for OpenAI, Google and others after de-duplication: about 20-30K firms at or above roughly $8K/month on LLMs. Perhaps 30-50% have multi-step agents: about 7-15K. After excluding firms that train their own models, have hard vendor lock-in, or are too small, call it about 8-10K reachable.
- Realistic adoption of a paid third-party tool: 10-20% (the free DIY levers and the lab routers are alternatives), giving 800-2,000 customers.
- Pricing: $1.5K/mo flat = $18K per year. Gain-share: a firm at $30K/mo with 40% verified savings = $12K saved, 15% = $1.8K/mo. So about $20K ACV either way.
- ARR: 800-2,000 customers x $20K = $16-40M. Up-market variant: 380 enterprises (20% of the roughly 1,900 firms at >=$1M) x $90K = about $34M.
- $100M ARR needs about 5,000 customers at $20K, or about 50-60% of the reachable base. Not credible without a much larger agent market, enterprise ACVs of $100K+, or a broader scope (upgrade gate and eval across all LLM users). Likely ceiling $30-60M ARR as a standalone tool, with an M&A exit more likely than an IPO path (compare Helicone and Portkey).

## 7. Strongest reasons demand is weak

1. The painful, headline spend is coding-assistant seats (Uber, Microsoft), which T40 does not address. Production multi-step agent spend distribution is not public at all.
2. Cheap DIY levers (caching, default model, caps, batch) capture much of the saving. Uber's fix used none of the third-party tooling. PwC's caching result alone is 41-80%. [S]
3. Bain: only 17% of CFOs highly concerned, and most surprises were minor. Pain is a rising concern, not yet a budget line for an optimizer.
4. Gateways and routers have not produced a visible independent winner. Helicone and Portkey were absorbed. No verified ARR for Martian or Not Diamond. Savings-share precedents come from infra with a clean billing baseline.
5. Liability and trust: a vendor selling "verified" savings owns the verification error. Buyers wanting 15% gain-share will want a quality guarantee. Trace-level access triggers security review.
6. Price deflation (9-900x per year at fixed capability, Epoch) shrinks the downshift prize each quarter, while labs bundle routing and caching.
7. The biggest spenders (Cursor, Replit, Anthropic-scale AI natives) respond by training their own models or negotiating volume, not by buying tooling.

## Bottom line

Pain is real and growing (Gartner 5x per-workflow, Bain 77%, VB 45% regression rate on swaps). The wedge, a verification gap in model swaps, is measured. But the confirmed buyer pool for a paid third-party optimizer is a few thousand firms, the LLM-cost-tool category has produced no verified large independent revenue, and the $100M path needs about half of the reachable base. Verdict MODERATE: a credible $20-50M ARR business, with a weak case for $100M.
