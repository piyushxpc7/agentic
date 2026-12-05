# R2-A4: Agent-facing side of the economy (research date 2026-12-05)
~44 searches/fetches. Labels: [V]=verified on a fetched page or consistent search snippet, [S]=secondary/vendor claim, [U]=unverified. Search tool returned summaries, not always primary pages; all figures [S] unless stated.

## Bottom line
- No sub-area clears PURSUE. Best is a narrow "agent front door for small API/SaaS providers" wedge (MERGE into a broader product). Everything adjacent is being absorbed by Cloudflare, Stripe(+Metronome), Adyen(+Orb), Zuplo, WorkOS, Akamai.
- Agent payment/commerce volume is still tiny: x402 ~131k tx/day, ~$28k/day in Feb 2026, peak day looked like testing [S: paymentsjournal.com/agentic-commerce-traffic-on-coinbases-protocol-has-yet-to-accelerate, 2026-03-11]. Later Chainalysis-cited counts (138.5M cumulative by Q3 2026; 87% of tx < $0.10) conflict across crypto-news sources [S/U]. Natural article: ~$28k/day worldwide agentic payments, no named customers [S: thenextweb.com Natural Series A].
- Cross-org A2A: standard is real (150+ orgs, v1.0, LF PR 2026-04-09 [S]) but evidence of cross-org production use is thin; practitioner write-up: production use mainly intra-org/platform-hosted [S: glukhov.org]. 

## (a) API/SaaS providers facing agent traffic
Pain evidence
- Rate limiting built for humans: Zuplo (2026-04-27) says agents chain 10-50 calls in seconds then idle; fixed windows fail; batch loops stay under per-minute limits for 24h; recommends circuit breaker + per-agent limit + token budget + quota [V fetch; no empirical data, vendor]. 
- Free-tier/signup abuse: WorkOS delete-and-recreate loop; Castle >3.5K malicious registrations in 2 weeks; "1 in 6 new AI-platform account attempts fraudulent" attributed to Stripe CEO via WorkOS [S, secondhand]; Okta "Free tokens for sale" research on resold API keys [S].
- Agent signup friction: agents hit 401 and cannot register. auth.md (WorkOS, 2026-05-21) and Zuplo auth.md implementation (2026-05-28), IETF draft Agent Enrollment Protocol (Sept 2026), Firecrawl/Cloudinary/Cosmic/TextMine self-signup endpoints [V]. Abuse controls in auth.md are thin (OTP claim, reduced pre-claim scope) -> gap for abuse scoring, but providers will build themselves.
- Traffic share: TollBit: AI bot visits 1:200 human (early 2025) -> ~1:31 late 2025 [S]; some agents present as plain Chromium (look human) [S]. Digiday: 42% of ChatGPT-User scrapes hit robots.txt-blocked sites [S].
- Identification: Web Bot Auth is IETF draft (WG adoption 2026-09-01 per ppc.land [S]); Cloudflare signed agents (ChatGPT agent, Goose, Browserbase, Anchor Browser), AWS WAF labels verified, AgentCore Browser signs [S]; Cloudflare agent registry format (2025-10-30) [V]; Visa TAP + Mastercard Agent Pay + Amex built on Web Bot Auth; Akamai-Visa (2025-12-17) [S]. No independent data on how many merchants/APIs verify.
Who pays / price points
- Metronome Startup plan 0.8% of billed volume + $0.04/1k events (Orb blog, competitor [S]); Stripe Billing usage up to 100M events/mo included [S]. Orb quotes only. Lago OSS (AGPL) self-host free [S]. Moesif/Zuplo/Kong bundle metering into gateway; Zuplo monetization described as private beta in one post [S]. Cloudflare AI Crawl Control on all plans, advanced = Enterprise Bot Mgmt; pay-per-crawl private beta; price not found [S].
Incumbents/consolidation: Stripe completed Metronome acquisition 2026-01-14 (reported ~$1B [S]); Adyen agreed to buy Orb 2026-06-11, closed 2026-07-01, ~$335M [S, multiple]; Kong launched Konnect Metering & Billing (2025) [S]; Stripe + Tempo MPP launched 2026-03-18 (Browserbase, PostalForm early users) [S]; Cloudflare 402 responses to all paid plans, "billion 402s/day" vendor claim [S].
Funding in agent-facing analytics/payments: Natural $30M Series A (Forerunner, 2026-07; total >$40M) [S]; Skyfire ~$9.5M seed total (a16z CSX, Coinbase Ventures; no 2026 round found) [S]; Paygentic $2M pre-seed (2025-10) [S]; Nevermined $4M (2025-01) [S]; Ralio $2.5M pre-seed (2026-04) [S]; Lightsage $4M seed (Nexus; agent discovery/analytics) [S]; Limy $10M, Scrunch $15M Series A, Voker $2.2M [S, from snippet, unverified details].
Absorption risk: HIGH. Gateways (Zuplo/Kong/Cloudflare) and billing (Stripe/Adyen) will ship per-agent limits, metering, auth.md endpoints as features.

## (b) Cross-org agent-to-agent
- A2A: Linux Foundation 1-year PR (2026-04-09): 150+ orgs, v1.0, claims production in supply chain/finance/insurance/IT ops; no named case studies in snippets [S].
- Only concrete production write-up found: Eon "Buzz" (AAIF blog) - failures were gateway 60s timeout on non-streaming, silent remote error events, remote context overflow; identity of asker does not cross boundary (no first-class field), provenance lost across hops, extension URI meaning not discoverable, running v0.3 while v1.0 changed transport fields [V fetch]. These are intra-tenant-ish builds, cross-org not evidenced.
- Commerce protocols: ACP (OpenAI/Stripe) live in ChatGPT Instant Checkout, then shifted toward merchant checkouts Mar 2026 [S]; UCP (Shopify+Google; Etsy, Target, Walmart, Wayfair supporters) [S]; AP2 donated to FIDO Apr 2026, pilots (PayPal/Google, Mastercard Agent Pay in PayPal) [S]. Merchant fees/liability not specified in sources.
- Registries/directories: AGNTCY (Linux Foundation, OSS), OpenAgora, A2A Registry (Product Hunt-scale), Cloudflare registry format; no funding found for pure A2A registries [S]. Conformance: official a2a-tck (v0.3.0), a2a-inspector, third-party a2a-compliance monitor - free OSS, no startup found [S].
- Verdict: pain is real in theory (discovery/trust/dispute/audit) but no buyer today; WTP ~0 for registry/conformance; OSS+Linux Foundation own it.

## (c) Agent-driven commerce / procurement
- Merchant pain: liability sits with merchant (merchant of record) per OpenAI guidance [S via Riskified]; disputes hard because no browsing session evidence [S Chargeflow]; false declines of legit agent orders [S Chargebacks911]; "Adobe: AI-source retail traffic +393% YoY Q1 2026" is referred visits not purchases [S]. No public agent-order dispute data [S].
- Vendors already selling: Chargeflow, Chargebacks911, Riskified, Checkout.com guidance, Akamai/Cloudflare+Visa TAP. Shopify Agentic plan/Catalog for listing. 
- B2B RFQ: SAP/Capgemini RFQ Negotiation Agent Network, IBM watsonx RFx, GEP, Jaggaer - buy-side only; seller-side handling of inbound agent RFQs unexplored in sources; Gartner "90% of B2B buying via agents by 2028" is a forecast [S].
- Feasibility: needs payment/dispute data access and merchant trust; 30-day MVP weak. Volumes too low to pay $500-2k/mo.

## (d) Multi-agent coordination inside an org
- Pain evidence: LangChain forum thread (2026-03-17..11-06): 5 Claude Code agents on one repo lost ~24% of intended changes while build passed (single anecdote, builder of Klock) [V fetch]; ICML 2026 position paper "coordination failures = concurrency control" and CoAgent preprint (locks block long inference, OCC retries waste minutes) [S]; S-Bus preprint; MAST study (Berkeley, 14 failure modes, 150+ traces) [S]; many parallel-agent worktree tools (Superset, Worktrunk, Foremerge, wit, agent-coord, agent-coherence, Klock, Git Kura, Rift) [S] - crowded OSS, tiny.
- Existing tools: LangGraph reducers (in-graph only), Redis Streams/RabbitMQ, Temporal (OpenAI Agents SDK integration GA 2026-03-23; Temporal survey: daily agent use 47.3%->80.8% [S]; $300M Series D/$5B unverified [U]). 
- WTP: nobody found paying for a lock layer; buyers (platform teams) use Redis/Postgres/Temporal; coding-agent vendors (Anthropic, Cursor, Cognition) will build native worktree/merge queues. Absorption: HIGH.

## Scoring (weights Pain15 WTP15 Tech10 Market10 White10 Timing10 Feas10 Moat10 CAC5 VC5; score = weight x rating/10)
### 1. Agent Front Door for small API/SaaS (agent signup via auth.md + per-agent quotas/budgets/circuit breakers + abuse scoring + credit-based metering), sold as hosted layer to non-Zuplo shops
Pain 10/15, WTP 8/15 (Metronome-type pricing benchmark; small providers pay $50-500), Tech 7/10, Market 5/10, Whitespace 4/10 (Zuplo, WorkOS, Cloudflare, Stripe all moving), Timing 7/10, Feas 8/10, Moat 3/10, CAC 3/5 (self-serve devs, content), VC 2/5. Total ~57. Verdict: MERGE (as a module of a broader agent-cost/abuse product; wedge = agent free-tier abuse + runaway-loop protection for AI-native API sellers).
### 2. Multi-agent shared-resource coordination (OCC/lease SDK for coding and ops agents)
Pain 9, WTP 3, Tech 8, Market 4, White 3 (>8 OSS), Timing 6, Feas 9, Moat 2, CAC 3, VC 1 -> ~48. Verdict: REJECT as standalone (MERGE only as feature).
### 3. Merchant-side agent-order dispute/evidence + agent verification
Pain 7, WTP 6, Tech 6, Market 6, White 3, Timing 5, Feas 3, Moat 4, CAC 2, VC 3 -> ~45. Verdict: REJECT/MERGE (data access and incumbents).
(Not scored but rejected: A2A registry/conformance ~25; agent payment rails ~20 - Natural/Stripe/Skyfire/x402; billing engines - Stripe/Adyen consolidated.)
Note: scores are my judgement from secondary evidence; WTP for #1 is inferred from adjacent pricing, not from customer interviews.

## Recommended next step
Validate #1 with 15 cold outreaches to AI-native API sellers (scrapers, browser APIs, LLM wrappers) asking about free-tier abuse cost and agent-loop incidents before building.
