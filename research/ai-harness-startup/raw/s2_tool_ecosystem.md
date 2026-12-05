# S2: Supply side of the agent tool ecosystem (MCP/API providers consumed by agents)

Tags: [V] verified at URL, [S] secondary/blog, [U] my assumption. About 17 tool calls; WebSearch returns summaries, so many [V] are search-result-level, not page-level. Searches that failed are said so.

## Key market facts found
- Anthropic acquired Stainless on 2026-05-18 and will wind down ALL hosted Stainless products, including the SDK generator. Stainless generated every official Anthropic SDK and supplied OpenAI, Google and Cloudflare [V] https://www.anthropic.com/news/anthropic-acquires-stainless ; price ">$300M" is [S] and disputed (Gigazine says undisclosed). The hosted OpenAPI-to-MCP supplier tier was therefore reduced to one funded player (Speakeasy) overnight.
- Speakeasy has pivoted to an "AI control plane" with an MCP gateway and Insights [S] https://www.speakeasy.com/docs/ai-control-plane/observe/mcp-and-tools . Pricing is unclear: Fern (a competitor) says Enterprise-only; a third party cites $600/mo per language for SDKs [S]. I found no hosted-MCP price. No 2026 Speakeasy funding or acquisition found.
- The MCP spec 2026-07-28 removed sessions, the initialize handshake and the session-id header. The protocol version now goes on every request, with a 12-month minimum deprecation window. Servers on the new revision may not work with older clients [S] https://blog.modelcontextprotocol.io/posts/2026-07-28/ , https://aaif.io/blog/mcp-2026-07-28-whats-changing-and-how-to-migrate . I could not confirm the final text beyond blogs. This is a real forced-migration event for providers.
- Arxiv (IDs verified via the arXiv API, all published 2026): 2602.14878 "MCP Tool Descriptions Are Smelly!" (856 tools, 103 servers; augmenting descriptions improves agent performance but costs context). 2602.18914 "From Docs to Descriptions" (10,831 servers; 73% repeated tool names per the abstract; smells shift tool selection by about +11.6% and +8.8%, p<0.001). 2606.04769 "Description-Code Inconsistency in Real-world MCP Servers". Tool quality is a measured, pervasive problem, not an anecdote.

## Hypotheses, one-line verdicts
1. **MCP schema-drift monitor / tool-catalog lockfile.** Pain is real: tools break silently and uptime checks stay green [S] https://dev.to/nesquikm/my-mcp-tools-broke-silently-schema-drift-is-the-new-dependency-hell-5c49 . But at least four free or indie tools exist (FlareCanary, DriftGuard, MCP Sentinel, MCPWatch from $19/mo) [S]. Price point is $19-49/mo. REJECT: crowded and sub-$100.
2. **Provider-side "how agents fail on your tools" analytics.** Occupied: PostHog MCP Analytics (beta; 1M events/mo free; captures params, errors and agent intent) [V] https://posthog.com/mcp-analytics ; AgentCat (formerly MCPcat) Free / $160/mo Growth with error grouping [V] https://agentcat.com/pricing/ ; Agnost, Speakeasy Insights, Tyk, Boomi. REJECT: this is observability, which is already ruled occupied.
3. **x402 / pay-per-call metering for tool providers.** Cloudflare ships a `paidTool` helper [V] https://developers.cloudflare.com/agents/x402/charge-for-mcp-tools/ . Prices are $0.005-0.05 per call. I found NO revenue or volume figures; sources say "thousands of servers, almost nobody paying" [S]. REJECT: no demand evidence, and the rails belong to Cloudflare, Stripe and Coinbase.
4. **Security scanning of third-party MCP servers/skills.** Occupied and incident-driven: Snyk ToxicSkills (76 malicious payloads in 3,984 skills; mcp-scan) [V] https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/ ; Unit 42 found scanner bypass by file padding [S]; Manifold ($8M, scores 7,700+ registry servers) [S]; Runlayer ($11M seed), Helmet ($9M) [V] https://techcrunch.com/2025/11/17/mcp-ai-agent-security-startup-runlayer-launches-with-8-unicorns-11m-from-khoslas-keith-rabois-and-felicis ; plus 10+ OSS scanners. REJECT (already on the rejected list as the MCP security gateway).
5. **Agent-grade tool compiler for existing APIs.** See deep check A.
6. **Client x model compatibility matrix CI.** See deep check B.
7. **Agent-aware rate limiting and billing policy for API providers** (Moesif, Zuplo, Cloudflare, Kong all sell this) [S]. REJECT: gateways are occupied.
8. **Skill/plugin registry trust scores.** Manifold, Snyk and the registries themselves cover it. REJECT.
9. **Tool-description linter as a standalone product.** It's a feature of 5, and OSS from the papers will appear. Fold into 5.
10. **Idempotency/pagination "agent-safe API" certifier.** Rejected: close to the rejected Settle/exactly-once, and there's no buyer evidence.

## Deep check A: "ToolCI", agent-grade tool surface compiler with a cross-model eval gate
- **What.** The input is an OpenAPI spec or an existing MCP server. The output is a curated, task-oriented tool surface of 10-30 tools, not 1:1 endpoint mapping. It includes rewritten descriptions, typed and actionable error messages, pagination and truncation defaults, and a hosted remote MCP endpoint. The gate: on every spec change, run synthetic tasks against 3-5 frontier and small models and block releases that reduce tool-selection or argument accuracy. This is the one part nobody sells, and it's what gives the product a moat.
- **Buyer and $.** SaaS companies exposing MCP: DevRel or platform leads at API-first companies with 50-500 endpoints. Evidence they pay: Stainless was sold for a reported >$300M [S], so the market was real enough to acquire. Speakeasy sells SDK generation at about $600/mo per language [S]. The Stainless wind-down orphans its hosted users, which is a time-limited migration window (its MCP generation was free [S], so some of those users had no budget). Consequence of bad tools: 2602.18914 quantifies the tool-selection loss [V].
- **Competitors.** Speakeasy (the only funded successor; enterprise sales motion; priced out of small SaaS). Postman (MCP generator, not verified; I didn't search it). Cloudflare "Code Mode" and OSS generators (AWS Labs OpenAPI MCP server, Apache 2.0) [S] cover the free tier. Composio sells 230+ prebuilt connectors but serves the consumer side, and raised a $25M Series A [S]. Apify's compiler charges $0.49/run [S]. Smithery and Glama: I could not get pricing. The search failed on them, so treat their coverage as unknown [U].
- **Absorption risk: HIGH.** Anthropic now owns the best generator and may fold its logic into the Claude API or Claude Code. Cloudflare, Speakeasy and Postman can add an eval gate. Stronger agents can also use code-execution style tool access (call the OpenAPI directly), which weakens "curated surface" value. This conflicts with the must-get-more-valuable-as-agents-improve criterion: curated surfaces matter less for smarter models. The partial counter is that tool-change regression gating and cross-model assurance matter more as the model set fragments [U].
- **30-day MVP.** Week 1: ingest OpenAPI, LLM-assisted grouping into task-level tools, description rewriting using the smell rubric from 2602.14878. Week 2: Cloudflare Workers hosted MCP endpoint with a spec-diff watcher. Week 3: eval harness (auto-generated tasks from the spec examples, run on 3 models via the customer's key, score selection and argument accuracy). Week 4: GitHub Action that comments score deltas on spec PRs, plus a public "tool quality score" for 200 popular public APIs.
- **Go-to-market from public channels.** Publish a scorecard of public MCP servers (re-using the smell metrics) with a fix PR for each. Post on r/mcp and HN, and target Stainless-migration threads on GitHub. List on MCP registries. Price: $99 / $299 / $999 per month by endpoint count [U].
- **Kill reasons.** (1) Anthropic folds this into the Claude platform after the Stainless deal. (2) Under 3 of 20 public-comparison API teams pay after a free scorecard. (3) Evals prove noisy, so the gate can't give a trustworthy pass/fail. (4) Code-mode agents make curated surfaces unnecessary.

Score A (rating x weight / 10):
| Dim | Rating | Weight | Pts |
|---|---|---|---|
| Pain | 6 | 15 | 9.0 |
| WTP | 5 | 15 | 7.5 |
| TechDiff | 6 | 10 | 6.0 |
| Market | 6 | 10 | 6.0 |
| Whitespace | 6 | 10 | 6.0 |
| Timing | 8 | 10 | 8.0 |
| Feasibility | 6 | 10 | 6.0 |
| Moat | 4 | 10 | 4.0 |
| CAC | 5 | 5 | 2.5 |
| VC | 5 | 5 | 2.5 |
| **Total** | | | **57.5** |

## Deep check B: client x model compatibility matrix CI for MCP servers
- **What.** On each provider deploy, run the server against a matrix of real clients (Claude, ChatGPT, Cursor, VS Code) and spec revisions (2025-11-25 vs 2026-07-28), checking OAuth, tool listing, and call behavior and schema acceptance in each client's real constraints.
- **Evidence.** The 2026-07-28 break is real [S]. Stacklok warns that new servers may not work with older clients and vice versa [S via the blog search]. Providers also report "unknown tool" failures from catalog drift behind load balancers [S] https://docs.narrative.io/reference/architecture/agent-conversations/errors/mcp-unknown-tool .
- **Weaknesses.** The pain is episodic, concentrated around spec migrations, and goes away once SDKs are upgraded. There's an official conformance effort I didn't verify [U]. Anyone can DIY it with the SDK's test client. No hard $ cost found. The clients are closed, so real-client automation is brittle, and clients will ship their own validators.
- **Absorption risk: HIGH** (MCP maintainers, SDKs, Cloudflare, Speakeasy).

Score B: Pain 5 -> 7.5; WTP 4 -> 6.0; TechDiff 5 -> 5.0; Market 5 -> 5.0; Whitespace 5 -> 5.0; Timing 8 -> 8.0; Feasibility 8 -> 8.0; Moat 3 -> 3.0; CAC 4 -> 2.0; VC 3 -> 1.5. **Total 47.0.**

## Conclusion
Weighted ranking: A 57.5, B 47.0. Nothing else in this angle is above about 45. A is a hypothesis, not a validated winner. It's marginally better than the 51.5 CI fallback only if the Stainless-orphan demand is real. Evidence for that demand is thin: Stainless's MCP generation was free [S], so its users may not pay. The strongest unclaimed pieces are (a) the cross-model regression gate for tool changes and (b) self-serve pricing below Speakeasy's enterprise motion. The biggest structural risk is the criterion itself: tool-surface curation is a crutch for weaker agents, so I don't expect it to get more valuable with smarter ones. Treat A as a fallback to fund a 2-week demand test using the public scorecard, not as a conviction pick.

## Who already covers each gap
| Gap | Covered by | Free/cheap substitute |
|---|---|---|
| Schema drift | FlareCanary, DriftGuard, MCP Sentinel (all [S]) | OSS lockfiles |
| Compat/versioning | Nobody dedicated; spec-level 12-month deprecation | SDK test clients |
| Metering/billing | Cloudflare paidTool, Moesif, Schematic, Zuplo [S] | Stripe |
| Security scanning | Snyk, Manifold, Runlayer, Helmet | 10+ OSS scanners |
| OpenAPI to agent-grade tools | Speakeasy (enterprise), Postman (unchecked); Stainless winding down | AWS Labs OSS, Apify $0.49/run |
| Failure monitoring | PostHog, AgentCat, Agnost, Speakeasy Insights | Grafana/Prometheus |
