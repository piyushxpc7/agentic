# Alternative AI-agent-infrastructure theses: demand & competition (as of 2026-12-05)

Method: 38 WebSearch queries + 3 WebFetch. Every fact has a URL. "unknown" = not found. Search-tool summaries were
secondary; items marked (unverified) rest on blogs/aggregators. Scores are my judgement for 2 bootstrapped engineers in India selling remotely.

## Summary table
| Thesis | Score /10 | One-line verdict |
|---|---|---|
| A. Conformance / Jepsen for agent stacks | 4 | Real gap, but no visible buyer budget; OSS + official conformance repo crowd the low end; services-only |
| B. MCP quality & security gateway | 2 | Extremely crowded, heavily funded, platform vendors shipping free/bundled |
| C. Agent spend / runaway-loop control | 4 | Loudest pain, but gateways/FinOps vendors + model providers already cover; hard to charge for |
| D. Agent verification for finance back-office | 5 | Strongest willingness-to-pay and a clear "deterministic check" angle, but data-access/trust hurdles and crowded funded incumbents |

---
## A. Conformance testing / "Jepsen for agent stacks"

**Landscape**
- Official MCP conformance framework (MIT, "work in progress/unstable"): https://github.com/modelcontextprotocol/conformance ; official Inspector: https://github.com/modelcontextprotocol/inspector
- mcp-tester (Rust, spec 2025-11-25 conformance across Core/Tools/Resources/Prompts/Tasks): https://docs.rs/crate/mcp-tester/latest/source/README.md ; tooltest CLI: https://docs.rs/crate/tooltest/0.3.0
- MCP Test Harness (pytest-style, chaos faults: delay/503/truncation/schema drift, conformance badge, JUnit/SARIF, CI gate). MIT, 11 stars, 2 forks, no pricing/commercial offer: https://github.com/vaquarkhan/mcp-test-harness  (WebFetch confirmed stars/license)
- Closest well-funded adjacent: Patronus AI $50M Series B (Jun 2026), pivot to simulated "digital world" environments to stress-test agents, total $70M: https://techcrunch.com/2026/06/25/patronus-ai-lands-50m-to-build-digital-worlds-that-stress-test-ai-agents/ , https://thenextweb.com/news/patronus-ai-50m-series-b-agent-simulation . Pricing: unknown (undisclosed at 2025 Percival launch: https://venturebeat.com/ai/patronus-ai-debuts-percival-to-help-enterprises-monitor-failing-ai-agents-at-scale)
- Braintrust (evals/observability) $80M Series B at $800M post (Feb 2026): https://siliconangle.com/2026/02/17/braintrust-breaks-80m-series-b-funding-round-become-observability-layer-ai/ ; Pro $249/mo (unverified directory): https://www.stork.ai/en/braintrust
- Jepsen-style incumbent in adjacent space: Antithesis (deterministic simulation testing) $105M Series A led by Jane Street, $525M post: https://www.aap.com.au/aapreleases/cision20251203ae37581 ; positions for AI-generated code: https://sacra.com/c/antithesis/ . Pricing: unknown.
- Durable-execution crash testing mostly appears as tutorials/books (Temporal, DBOS, Restate): https://leanpub.com/crash-proof-ai-agents ; https://akka.io/guides/agent-fails-mid-task . I found no search hit for a product called "Jepsen for agents".

**Pain evidence**: "the resumed run looks fine while doing something the original never did" and idempotency/dedup tables bolted on around agents (secondary summaries of https://dev.to/piotrwachowski/your-ai-agent-just-crashed-at-step-9-of-12-heres-how-to-make-that-not-matter-1ijb , https://thenewstack.io/durable-ai-agent-operations/?p=22842020). MCP OAuth measurement: 119 OAuth-enabled MCP servers tested, all had >=1 flaw, 9 CVEs: https://arxiv.org/html/2605.22333v1. Gartner: >40% of agentic projects canceled by end-2027 (costs, unclear value, risk controls): https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
**Willingness to pay**: No evidence found of anyone paying for agent-stack certification. Money flows to evals/observability (Braintrust, Patronus) and generic DST (Antithesis), not conformance reports. Certification-report pricing: unknown.
**Platform risk**: Medium-high. MCP project owns the conformance suite (official repo); frameworks/clouds add tests. Fault injection is also a feature Braintrust/Patronus/Antithesis could add. The buyer (framework authors, MCP server vendors) is small and used to free OSS.
**Feasibility (2 bootstrapped, India)**: Technically good fit (deep-engineering, sells to engineers, low infra cost). GTM weak: services/consulting model doesn't scale; a "badge" has value only if a standard body or big buyer demands it.
**Score 4/10**: genuine whitespace, but whitespace without a funded buyer. Could be a wedge/lead-gen for another product, not a company.

---
## B. MCP server quality & security gateway

**Landscape (funding / pricing)**
- Runlayer: $11M seed (Nov 2025) https://techcrunch.com/2025/11/17/mcp-ai-agent-security-startup-runlayer-launches-with-8-unicorns-11m-from-khoslas-keith-rabois-and-felicis ; $30M Series A (Jun 2026, Felicis) https://www.securityweek.com/runlayer-raises-30-million-in-series-a-funding/ ; pricing unknown (pricing page fetch 404).
- Obot: $35M seed (Sep 2025, Mayfield/Nexus) https://siliconangle.com/2025/09/23/obot-ai-raises-35m-help-companies-manage-standardized-access-ai-agents ; Community free (<=100 users) , Enterprise quote-only https://cybersectools.com/tools/obot-mcp-gateway.md , https://sourceforge.net/software/product/Obot-MCP-Gateway
- MintMCP (reportedly now "Mintive"): quote-only, per-user + platform fee https://mintmcp.com/pricing ; rename claim https://eseospace.com/blog/mintive-mcp/ (unverified)
- Arcade: $12M seed + $60M Series A (SYN Ventures, Morgan Stanley, Wipro), acquired Smithery https://www.hpcwire.com/bigdatawire/this-just-in/arcade-secures-60m-to-scale-authorization-and-governance-for-ai-agents/ , https://arcade.dev/blog/smithery-joins-arcade
- Composio: $25M Series A (Lightspeed), $29M total https://lsvp.com/stories/investing-in-composio-building-the-backbone-of-ai-agent-intelligence/
- Helmet Security $9M https://siliconangle.com/2025/12/04/helmet-security-lands-9m-protect-enterprises-mcp-based-ai-security-risks/ ; Cisco open-source MCP Scanner https://blogs.cisco.com/?p=480263 ; Snyk absorbed Invariant MCP-Scan https://labs.cloudsecurityalliance.org/agentic/csa-research-note-riskrubric-mcp-scanner-spec-20260327/ ; Javelin https://www.helpnetsecurity.com/2025/08/20/javelin-mcp-security/ ; MCPTotal https://www.csoonline.com/article/4072584/mcptotal-launches-to-power-secure-enterprise-mcp-workflows.html
- Portkey (Bengaluru; AI+MCP gateway) acquired by Palo Alto Networks, closed May 29 2026 https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-portkey-to-secure-ai-agents
- Platforms: Cloudflare MCP Server Portals GA Sep 24 2026 (Access, DLP, logging) https://developers.cloudflare.com/changelog/post/2026-09-24-mcp-portals-ga/ ; Docker MCP Enterprise Gateway (invite/sales) https://www.docker.com/products/mcp-enterprise-gateway/ ; Kong MCP gateway (AI Gateway Enterprise, Oct 2025) https://konghq.com/blog/product-releases/enterprise-mcp-gateway ; Apigee MCP (OAuth 2.1/OIDC; hybrid Sep 2026) https://cloud.google.com/blog/products/ai-machine-learning/mcp-support-for-apigee ; AWS AgentCore Gateway + Policy https://aws.amazon.com/blogs/machine-learning/govern-ai-agent-tool-access-with-amazon-bedrock-agentcore-gateway/ ; Microsoft Agent 365 / Entra Agent ID https://learn.microsoft.com/en-us/microsoft-agent-365/admin/capabilities-entra
- Pomerium: Zero $9/user/mo ($7 annual), Enterprise custom (secondary, verify) https://eseospace.com/blog/pomerium-mcp/ ; Klavis funding: unknown.

**Pain evidence**: WorkOS: 53% of OSS MCP servers use static keys/PATs, 8.5% OAuth https://workos.com/blog/mcp-authorization-failures ; BlueRock scan: 41% no auth (same source). Solo.io "MCP authorization is a non-starter for enterprise" https://solo.io/blog/mcp-authorization-is-a-non-starter-for-enterprise . Stacklok survey (secondhand): 49% cite security/compliance as top challenge https://forkast.news/?p=128418 . 30+ MCP CVEs Jan-Mar 2026 (CSA note above).
**Willingness to pay**: Strong - VC rounds ($11M->$30M Runlayer, $35M Obot, $60M Arcade) and a PANW acquisition show enterprise budget exists. But budget is going to funded security vendors and existing platform contracts. Per-seat pricing seen only at $7-9/user (Pomerium) and quote-only elsewhere.
**Platform risk**: Very high / already realised. Cloudflare, Docker, Kong, Google, AWS, Microsoft, PANW all ship it; OSS gateways (Obot MIT, Docker MIT). Cisco and Snyk give scanners away.
**Feasibility**: Needs enterprise security trust (SOC 2, references, pentests), long sales cycles, support - poor for 2 bootstrapped engineers against $30-70M competitors.
**Score 2/10**: Demand is real; that is exactly why there is no room.

---
## C. Agent spend & runaway-loop control (FinOps for agents)

**Landscape**
- Revenium: $13.5M seed (Nov 2025, Two Bear/WestWave); real-time metering, can block on budget breach https://pulse2.com/revenium-13-5-million-seed-funding/ ; pricing unknown.
- Paid.ai: $21M seed (Lightspeed), ~$33M total; outcome-based billing (for agent *vendors*, adjacent) https://techcrunch.com/2025/09/28/paid-the-ai-agent-results-based-billing-startup-from-manny-medina-raises-huge-21m-seed
- Pay-i, rebranded Ascerta: $4.9M seed (May 2025) https://www.crowdfundinsider.com/2025/05/239931-pay-i-lands-4-9m-to-tackle-genai-issues/ ; $18M Series A (Dell Tech Capital), $22.9M total, moving toward "business ROI" https://www.geekwire.com/2026/pay-i-rebrands-as-ascerta-and-raises-18m-to-help-enterprises-track-ai-business-value/
- Helicone acquired by Mintlify (Mar 2026), now maintenance mode https://www.helicone.ai/blog/joining-mintlify ; Portkey -> PANW (above). LiteLLM: per-key/team budgets free in OSS; per-model budgets, tiers, temp budget increases Enterprise; price "talk to sales" https://docs.litellm.ai/docs/enterprise , https://www.litellm.ai/pricing
- OpenRouter: $113M Series B at $1.3B (CapitalG, May 2026) https://techcrunch.com/2026/05/26/openrouter-more-than-doubles-valuation-to-1-3b-in-a-year ; a Stripe $7B acquisition is claimed by one aggregator only (unverified) https://cryptobriefing.com/stripe-acquires-openrouter-7b-ai-routing/
- CloudZero AI: no results found (unknown).
- Model providers: Anthropic Console workspace spend limits, per-user limits for Claude Code https://platform.claude.com/docs/en/manage-claude/workspaces ; OpenAI project budgets: unknown (not found). Claude Agent SDK max_budget_usd (secondary: https://forum.langchain.com/t/how-are-you-capping-spend-on-langchain-langgraph-agents-in-production/4917)
- LangGraph: recursion limit 25 steps (step cap, not dollars) https://docs.langchain.com/oss/javascript/langgraph/errors/GRAPH_RECURSION_LIMIT.md (page returned empty; claim via secondary https://dzone.com/articles/warning-never-stops-agent). AWS Well-Architected agentic lens has cost best practices https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentcost07-bp01.md

**Pain evidence**: LangChain forum, 2026: "an agent gets stuck in a loop and burns through API credits before anyone notices" (DeboJolaosho, Jun 13 2026), "most frameworks rely on the LLM to 'notice' it's looping" (Devaretanmay, Jul 7 2026), "treat agent runs like cloud instances with a kill switch" (anasgoblins) - verified via WebFetch https://forum.langchain.com/t/how-are-you-handling-runaway-agent-costs/3913 . Anecdotes: "$47,000 / 11 days" LangChain A2A loop (unverified, widely repeated) https://dev.to/waxell/the-47000-agent-loop-why-token-budget-alerts-arent-budget-enforcement-389i ; $10,000 Bedrock bill https://builder.aws.com/content/3FemiD2KFjeKbKBfOuXWze0ILIF/woke-up-to-a-dollar10000-aws-bill-how-to-stop-runaway-amazon-bedrock-agent-loops-before-they-drain-your-wallet ; InfoQ Jul 2026: billing alerts lag ~a day https://infoq.com/news/2026/07/ai-agents-billing-guardrails/ . FinOps Foundation State of FinOps 2026: 98% manage AI spend (up from 31% in 2024), AI cost mgmt top desired skill https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1
**Willingness to pay**: Funded vendors exist (Revenium, Ascerta) but note Ascerta pivoted from cost tracking to ROI and Helicone/Portkey were absorbed - signals standalone cost-control is weak as a business. Anecdotes are individual devs ($200-$4k), who pay little. No data on enterprise price points (unknown).
**Platform risk**: High. Anthropic/OpenAI limits, cloud budgets, LiteLLM OSS, agent SDKs (max budget) and gateways (PANW/Portkey, Cloudflare) cover the base case; LangChain could add a native budget middleware trivially.
**Feasibility**: Easy to build an OSS SDK/proxy (good for 2 engineers; India + Portkey precedent shows it's doable), hard to monetise; low-ACV self-serve dev tools face OSS and "free from the platform".
**Score 4/10**: Highest-intensity, most-visible pain; weakest moat/monetisation. A circuit-breaker library could be a distribution wedge only.

---
## D. Agent work verification for regulated back-office (finance ops / AP / reconciliation)

**Landscape**
- Basis: $100M Series B at $1.15B (Feb 2026, Accel), $138M total; agents for accounting firms https://www.cpapracticeadvisor.com/2026/02/24/basis-raises-100-million-to-deploy-ai-agents-for-accounting-firms/178759/
- Rillet: $70M Series B Aug 2025 (a16z/ICONIQ) https://news.crunchbase.com/fintech/startup-rillet-ai-seriesb-a16z-iconiq/ ; later $100M at $1B (Series C) https://thenextweb.com/news/rillet-100m-series-c-1bn-accounting-ai ; SOC 2 Type II + SOC 1 Type II https://rillet.com/product/enterprise-security
- Numeric: $51M Series B (IVP, Nov 2025), $89M total https://numeric.io/blog/numeric-raises-51m-series-b
- Trullion: NetSuite/SFTP integrations, funding unknown https://trullion.com/integrations/
- Ramp Agents for Controllers (Jul 2025) and AP (Oct 2025): invoice coding, approval, payment; claims 99% policy-accuracy (self-reported) https://ramp.com/blog/ap-agents-announcement ; https://www.cpapracticeadvisor.com/2025/10/07/ramp-launches-accounts-payable-agents/170422/ . Brex: no data gathered (unknown).
- Pricing of these: unknown (not found).

**Pain evidence**: Practitioner guidance says keep AI out of posting: turn off auto-posting until back-tested two quarters; separate drafter from poster; confirm journal ID/posting status and surface ERP rejections as exceptions https://resources.rework.com/guides/controller-playbooks/ai-in-controller-workflow , https://versich.com/blog/use-ai-journal-entry-drafts-without-giving-up-finance-approval/ , https://www.bakertilly.com/events/ai-agents-month-end-close-controls . Agent-in-ERP evidence requirement for auditors: Baker Tilly webinar above. All vendor/advisor content; no independent audit-firm or regulator standard found.
**Willingness to pay**: Strongest of the four - finance-AI vendors raised >$300M combined in 12 months (above). But money is going to *full-stack* agents, which bundle their own checks; a standalone verifier's buyer is unclear (the agent vendor? the controller? the auditor?). Standalone verifier pricing: unknown.
**Platform risk**: Medium. Basis/Rillet/Ramp/Numeric will build verification in-house (it is their liability); NetSuite/Oracle/SAP could ship native agent audit trails. Foundation labs less likely to ship ERP-specific rules. Opportunity: sell to agent builders/in-house teams (mid-market using Claude/MCP against NetSuite) a deterministic pre-post validator (duplicate detection, period/lock checks, GL-mapping, 3-way match, immutability log) - GURUS describes MCP+NetSuite agents already https://gurussolutions.com/blog/ai-journal-entry-audit-netsuite ; Zone argues agents should run as SuiteApps https://www.zoneandco.com/articles/autonomous-accounting-in-netsuite-guide
**Feasibility**: Hurdles: outsiders need ERP API/sandbox access and customer trust; SOC 2 expectations (Rillet has SOC 1/2); US/finance domain knowledge and CPA credibility are lacking in a 2-engineer India team; US data-residency/liability concerns. Mitigations: a customer-hosted open-core verifier/NetSuite SuiteApp, rules-as-code, sold via NetSuite partners/fractional-CFO firms. Partner-program details: unknown (not found).
**Score 5/10**: best money and a crisp "deterministic" wedge fitting an engineering team; offset by access, trust and incumbents bundling it.

---
## Cross-cutting takeaway
Ranked: D (5) > A (4) = C (4) > B (2). None clears ~6; D is the only one where a buyer demonstrably holds budget and the product (deterministic gating before irreversible write) is not a free platform feature. A and C are better as OSS wedges. Caveats: heavy reliance on search-tool summaries and vendor/blog sources; funding figures cross-checked only where two sources agreed; "Stripe acquires OpenRouter" and "$47K loop" are unverified.
