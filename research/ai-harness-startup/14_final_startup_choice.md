# 14 Final startup choice: Offpeak (agent step scheduler)

Status: DECISION under the fallback rule. Nothing cleared the 55 bar. Highest red-teamed score is chosen; the decisive assumption is named. Supersedes the Triage CI pick in 12_final_investment_memo_v2.md. No customer outreach is used anywhere; every validation step is public-data.

## Score table (rubric in raw/score.py)
| Candidate | Score | Why not |
|---|---|---|
| ToolCI (S2) | 57.5 paper | Anthropic acquired Stainless 2026-05-18 [V]; absorption high; value falls as agents get smarter; demand evidence thin |
| **Offpeak step scheduler (S1)** | **53.0** | **chosen** |
| Dependency admission gate (S3) | 52.5 | Socket Firewall Free; Dependabot 3-day cooldown |
| Triage CI | 51.5 | labs and PostHog built it in-house; weak moat |
| Shared fetch cache + distill | 50.5 | dedup gains small (11.65% on fetches) |
| Dead-code removal | 49.5 | no payer evidence |
Why ToolCI loses despite the higher number: its score assumes demand from Stainless orphans, which is unevidenced, and it fails the mission test directly.

## 1. Name and pitch
Offpeak: a drop-in proxy that routes each agent LLM step to the cheapest tier that still meets its deadline (real batch at 50% off, flex tier, cache-aware TTL and co-location) and bills a share of verified savings.

## 2. Customer scenario
A team runs 50 background coding, research and triage agents. Most steps (indexing, summarizing, test generation, overnight runs) are not latency-bound, yet all go at full price on separate caches. Offpeak sits at the base URL, classifies steps by deadline slack, and moves them.

## 3. Problem and why now
Batch is 50% off at Anthropic and OpenAI [V]; OpenAI flex is batch-priced but can 429 [V]. Prompt caching cuts 45-80% (arXiv 2601.06007 [V]) but dynamic tool results break it. Gateways (LiteLLM, Portkey, Cloudflare) do exact/semantic caching; LLM Gateway's batch does not pass the provider discount through [V snippet]. I found no product auto-routing agent steps to real batch [S, shallow search]. Agent spend is growing as agents run longer unattended.

## 4. Who pays and how much
Teams with $20k+/month API spend. 20% of verified savings. Arithmetic [U]: $20k x 30% eligible x 50% saving = $3k saved; 20% = $600/month. Floor fee $0; no savings, no bill.

## 5. Research-backed innovation
Predicting deadline slack and reuse gap per step so batch, flex, and cache TTL are chosen jointly; escalation to the sync tier on deadline risk. Backing: arXiv 2601.06007 (caching), 2608.15127 (dedup limits), 2611.07238 (41-46% reasoning prunable) [V ids]. Smarter, more autonomous agents run more long, background, parallel steps, so eligible share and spend both rise.

## 6. Differentiation
Gateways cache; compressors (Compresr, The Token Company, Headroom) shrink context; FinOps audit (Vaudit) reports. Offpeak changes execution tier and timing, and meters realized savings. Unverified: OpenRouter, Helicone, Doubleword batch capabilities.

## 7. Architecture
Proxy (OpenAI/Anthropic-compatible) -> step classifier (headers/tags plus learned slack model) -> tier router (batch queue with completion polling, flex with 429 fallback, sync) -> cache planner (TTL and shared-prefix co-location) -> savings ledger (counterfactual price from the same token counts) -> dashboard/CLI. Fail-open to direct pass-through.

## 8. 30-day MVP
W1: proxy plus Anthropic batch adapter and ledger. W2: OpenAI batch/flex and fallback. W3: cache TTL/co-location planner. W4: free CLI that audits usage logs and prints projected savings, docs, Show HN. Counterfactual correctness tests are the quality gate.

## 9. First-customer strategy (no outreach)
Inbound only: the free log-audit CLI, a public savings benchmark, answers in the public Claude Code subagent-caching issues (#92090, #87215, #43863 [S]), Show HN, and an open-source adapter library. Paid conversion happens when the CLI's projection is large.

## 10. Defensibility
Per-provider batch/flex semantics plus a growing dataset of step slack and reuse patterns; the savings ledger as a trusted meter. Honest weakness: providers can ship auto-batch or longer default TTL in one release (Anthropic's TTL reportedly changed March 2026 [S]).

## 11. $100M path
Effective take is about 3% of managed spend (30% x 50% x 20%). $100M ARR needs about $3.3B annual managed spend [U arithmetic]. Plausible only if eligible share rises well above 30% and the product reaches platform teams, not just $20k accounts. $100M is a stretch, not a demonstrated path.

## 12. Five failure reasons
1. Eligible non-interactive share under 25% (kill test below).
2. Providers add automatic batching or longer cache defaults.
3. Savings counterfactual disputed by customers.
4. Provider batch limits, SLAs or discounts change.
5. $500-2,000/month needs $57K/month spend at 20%; customers that large build it in-house.

## 13. Kill test (public data only, 7 days)
Measure the share of tokens in non-interactive steps in public agent traces and open-source agent repos. Under 25%: kill, and fall back to Triage CI. Over 40%: proceed.

## 14. Decisive assumption
That at least 30% of real agent token spend is deadline-tolerant and can be shifted without breaking agent loops. It is [U] and remains a paper estimate; no demand has been validated.

## 15. Evidence vs alternatives
See the score table. Triage CI loses on moat; ToolCI on absorption and mission fit; the admission gate on free incumbents. Offpeak is the only candidate whose value scales with agent autonomy and whose price is tied to value delivered. Raw sources: raw/s1_efficiency.md, s2_tool_ecosystem.md, s3_agent_code_lifecycle.md.
