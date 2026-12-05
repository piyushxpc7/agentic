# W2 Demand red-team: WindTunnel (agent-infra load/fault-injection SDK)
Prepared 2026-12-05. Public web only; ~16 tool calls. Tags: [V]=verified on fetched page, [S]=search-snippet/secondary, [U]=unverified/inference. Verdict up front: weak as a $500-2,000/mo SaaS; best case is a small niche or an OSS-plus-services play.

## 1. Buyer count and in-house builds
- Cognition: orchestration layer "can manage thousands of concurrent VMs"; took 3+ quarters of dedicated engineering; makes the point that building it reliably across thousands of sessions "took longer than any other piece of infrastructure we have built". Post does not mention load testing. [V] https://cognition.com/blog/what-we-learned-building-cloud-agents (2026-04-23). Same post: a large cloud data company tried to build agent infra in-house and abandoned it [V, anonymous, vendor-framed]. Implication: the very few 1,000+ concurrent players build everything themselves, and they have no public "buy a test tool" posture.
- Cursor Cloud Agents run on Temporal Cloud; a Cursor scaling post describes hundreds of concurrent agents on one project [S] https://cursor.com/blog/scaling-agents ; https://www.zenml.io/llmops-database/building-and-operating-agentic-ai-coding-products-at-scale-with-temporal (Jan 2026). Replit also uses Temporal [S] https://temporal.io/resources/case-studies/replit-uses-temporal-to-power-replit-agent-reliably-at-scale . Factory ships "Environments" sandboxes [S] https://fourweekmba.com/ai-factory-and-cognition-ship-rival-tools-to-run-agent-fleets/ .
- In-house test tooling precedent: Salesforce AI Cloud Platform Engineering built an internal mock LLM service (configurable latency, injected 4xx/5xx for failover tests), credited with >$500K/yr savings in AI benchmarking cost [V] https://engineering.salesforce.com/?p=8028 (Jan 2026, year inferred from page). This is exactly the WindTunnel feature set, built in-house by a large company.
- Not found: any Qoder, Vals, Harvey, Sierra, Decagon, Factory post stating concurrent-agent counts of 1,000+ or "we built our own chaos harness". Not found: a post by a 1,000+-agent company saying they would buy such a tool.
- Count of independent companies with 1,000+ truly concurrent agents AND a platform team: public evidence supports roughly 5-10 names (Cognition, Cursor, Replit, plus a few labs/hyperscalers) [U, my estimate]. Longer tail of 100-500-concurrency companies maybe 50-150 [U]. Those mostly sit on Temporal/Inngest/Restate and do not feel a $1k/mo pain.

## 2. Incident evidence (dollar/downtime)
- Retry-storm cost anecdotes exist but are practitioner blogs, unaudited: one day of LLM spend exceeding a month of servers, 9x traffic spike over 14 hours [S] https://www.promptzone.com/xiu_lynch/retry-storms-that-made-one-llm-day-cost-a-month-596i ; "up to 200x token cost vs a successful run" [S] https://tianpan.co/blog/2026/04/10/retry-storm-agentic-systems-cascading-failure ; a DEV post-mortem of a 1-hour OpenAI rate-limit outage [S] https://dev.to/johalputt/postmortem-a-rate-limit-exceeded-on-openai-api-caused-our-app-to-go-down-for-1-hour-41kb . None names a company at fleet scale; dollar figures not verified.
- Provider outages are real and recurring: Claude API/Claude Code partial outage 2026-06-22 and major outage 2026-06-23 [S, dev.to mirrors of status page] https://status.claude.com/incidents/mm4pj02mp4gq ; OpenAI/Codex errors 2026-07-25 [S] https://www.unite.ai/ . Outages are exogenous: you cannot fix them by testing, only by fallbacks, which gateways already offer.
- Not found: a named company's public postmortem of an agent fleet failing from retry storms or sandbox crashes with dollar cost. Pain is plausible but undocumented publicly.

## 3. Willingness to pay (comparables)
- Antithesis (deterministic simulation testing): Teams plan (beta) $2,999/mo list, 2,400 compute hours, $2.50/extra hour, month-to-month; free OSS tier; Enterprise custom [V] https://antithesis.com/pricing (fetched 2026-12-05). Funding reports conflict ($47M seed per Pragmatic Engineer vs $105M per CB Insights) [S] https://sacra.com/c/antithesis/ . Note price is above the hypothesised band and targets correctness of core backends, a proven pain.
- Speedscale: usage-based, $0.01/MB ingested (about $10/GB) SaaS; Assisted/Managed tiers quoted; free proxymock [V] https://speedscale.com/pricing/ . A PeerSpot user calls pricing unaffordable for small startups [S].
- k6 Cloud (Grafana): sources conflict, from about $19/mo plus usage to Enterprise from $25K/yr commit [S, conflicting] https://toolradar.com/tools/k6/pricing . BlazeMeter: $59-199/mo on aggregators, conflicting [S] https://www.trustradius.com/compare-products/blazemeter-vs-k6-load-testing-tool . Gremlin: no public price found [U]; funding about $18-25.5M, no new funding since 2018 per a job-site note [S] https://www.cbinsights.com/company/gremlin (weak signal that chaos-as-a-product stalled).
- So: small-team tiers at $500-2,000/mo exist (Antithesis near $3K, k6/BlazeMeter lower), but each tests a universal, broad-market need. Agent-fleet testing is far narrower. Revenue figures for Gremlin/k6/BlazeMeter not found.

## 4. Substitutes already shipping
- LiteLLM: fallbacks, retries (default 3), load-balancing; documented 1K RPS Locust load test using a free fake-openai endpoint [V-ish] https://docs.litellm.ai/docs/load_test_advanced ; mock_testing_fallbacks for Router tests, but mock flags stripped on Proxy >= v1.85.0 [S] https://docs.litellm.ai/docs/proxy/reliability . That removal is a small opening, not a market.
- Inngest: concurrency caps, per-tenant rate limits, queueing, step-level retry [S] https://www.inngest.com/ai ; Restate: auto-retry of rate-limit errors, per-tenant concurrency [S] https://docs.restate.dev/use-cases/ai-agents ; Cloudflare Queues: retries (default 3, max 100), DLQ, delay; Agents SDK jittered exponential backoff [S] https://developers.cloudflare.com/queues/configuration/batching-retries/ . Temporal: durable execution; throttling less built-in [S]. Portkey: not searched, not found.
- FOSS fault-injection for LLM traffic already exists: AgentBreak (chaos proxy, 429/500/503, latency, mock and proxy mode, pytest/CI guide, Claude Code plugin; v0.4.6 Apr 2026) [S] https://github.com/mnvsk97/agentbreak ; llmposter (mock OpenAI/Anthropic/Gemini with failure simulation) [S] https://docs.rs/crate/llmposter/0.4.5/source/docs/failure-simulation.md ; ChaosLLM in errorworks [S]; MockServer LlmChaosProfile [S] https://mock-server.com/versions/7.1.0/apidocs/org/mockserver/model/LlmChaosProfile.html ; pytest-resilience-agent [S]. Whitespace is mostly distributed scale (thousands of simulated concurrent agents plus sandbox/DB/queue faults), not provider faults. Gravitee and others publish SEO guides on the topic, which signals content competition, not demand [S].

## 5. Why it fails
1. Tiny buyer count: handful of orgs at 1,000+ concurrency; they build in-house (Salesforce, Cognition evidence).
2. FOSS substitutes cover single-process fault injection for free; k6/Locust cover load generation.
3. Episodic use: load tests run before launches and big migrations; a platform team can cancel after a quarter. Churn risk high.
4. Enterprise-style buying: platform heads at larger firms need security review (sandbox/DB access); $500-2K/mo is below the threshold worth an enterprise sales cycle but the buyers still demand it. Low ACV with high CAC.
5. Mocks mislead: a perfect-latency mock removes provider queueing contention [S] https://thenewstack.io/why-load-tests-lie-harsh-truth-about-ai-agent-performance/ . Credibility gap vs real-provider tests.
6. Exogenous outages are mitigated with gateways/multi-provider, not test tools.

## Plausible paying accounts
- Year 1 (12 months post-launch) at $500-2,000/mo: 3-12 accounts, central estimate 6 [U]. Year 3 with a CI-integrated product: 20-60 [U]. At $1,000 avg: roughly $72K ARR year 1; $240-720K year 3. Not venture-scale as framed.

## What would make it recurring
- Gate every deploy: CI-integrated regression suite (scenario library versioned per agent release), fail the build on SLO breach, tied to provider/model changes (new model, new rate-limit tier). [U]
- Continuous production-adjacent game days with scheduled replay of real incident traces (Speedscale-style capture and replay). [U]
- Compliance/SLA evidence reports for enterprise customers of agent vendors. [U]
- Cost guardrail angle: a retry-amplification and token-cost estimator tied to FinOps budgets (continuous value). [U]
- Broaden buyer to the many teams (not just 1,000+) building on gateways; shift to usage-based pricing below $500.

## Rubric (rating 0-10 x weight/10)
| Criterion | Weight | Rating | Points |
|---|---|---|---|
| Pain | 15 | 5 | 7.5 |
| WTP | 15 | 3 | 4.5 |
| Tech difficulty | 10 | 4 | 4.0 |
| Market | 10 | 3 | 3.0 |
| Whitespace | 10 | 3 | 3.0 |
| Timing | 10 | 6 | 6.0 |
| Feasibility | 10 | 7 | 7.0 |
| Moat | 10 | 2 | 2.0 |
| CAC | 5 | 3 | 1.5 |
| VC | 5 | 2 | 1.0 |
| **Total** | | | **39.5 / 100** |

Ratings are my judgement [U]; evidence basis is above. Verification note: arXiv IDs 2602.05066 and 2602.20021 surfaced in search and were checked via the arXiv API (titles "Agent-as-a-Proxy..." and "Agents of Chaos"); neither is used as evidence here. Gaps: no Gremlin/k6/BlazeMeter revenue, no Qoder/Vals/Harvey/Sierra/Decagon scale data, no Portkey check, no named-company incident cost.
