# r3_b5 Contrarian discovery (2026-12-05)

Tags: [V] = page fetched and read (or primary quote in search result); [S] = search-result snippet or secondary summary only; [U] = my inference / unverified.
Search count: ~45 WebSearch + 9 WebFetch. Search tool returns synthesized summaries, so many facts are [S]. YC's own RFS pages could not be fetched directly; I used secondary mirrors (modelence, explainx) which quote them.
Score = sum(weight x 0-10 subscore)/10 using weights Pain15 WTP15 Tech10 Market10 White10 Timing10 Feas10 Moat10 CAC5 VC5.
T40 reference: score.py has no T40 row (list stops at T32). My same-rubric proxy for T40 = 62.5 (vector 7,6,7,7,4,7,6,6,6,6), [U]. Treat comparisons as +-5.

## 0. Bottom line
No hypothesis clearly beats T40. One (H1) ties it and is best seen as T40's beachhead (same replay engine, narrower customer with public cost pain). One (H4) has the highest whitespace and is structurally vendor-adversarial but pain/WTP are thin. Everything else is crowded, absorbable, or small. Evidence is thin on WTP for all of them; nobody published willingness-to-pay numbers for these categories.

## 1. Where capital and builders are moving (signals)
- YC Summer 2026 "Software for Agents" (Aaron Epstein): durable runtime, memory, tool integration, multi-agent coordination, observability, safety. Mostly the categories already rejected. [V via modelence] https://modelence.com/yc-rfs-summer-2026/software-for-agents
- YC Fall 2026 RFS 13 ideas incl. #3 Cloud for Small Software, #4 Multiplayer AI (join/monitor/redirect/hand off live agent sessions), #13 Self-Maintaining APIs ("Dependabot for APIs"). [V via explainx] https://explainx.ai/blog/yc-requests-for-startups-fall-2026 ; #13 detail https://modelence.com/yc-rfs-fall-2026/self-maintaining-apis [S]
- YC Winter 2027 RFS (11 items) is physical/hardware/finance/owned-models; no agent-infra item visible (3 ideas per category paywalled). [S] https://linas.substack.com/p/yc-winter-2027-requests-for-startups
- a16z Big Ideas 2026 (Malika Aubakirova): agent-speed traffic looks like DDoS to legacy DBs/rate limiters; fan-out of 5,000 sub-tasks; "bottleneck becomes coordination: routing, locking, state management, policy enforcement". [V] https://a16z.com/newsletter/big-ideas-2026-part-1/
- Sequoia places harnesses in the application layer (Claude Code, Manus, Factory), not infra; stresses "sell work, not software". [S] https://sequoiacap.com/article/2026-this-is-agi
- Greylock led Niteshift $7M seed (June 2026): model-agnostic cloud for coding agents; Jerry Chen: "As the frontier labs move up the stack... unbundling their agents from the infrastructure they run on"; founder: "Everybody's worried about getting stepped on by these giants." Neutrality thesis is funded. [S] https://greylock.com/blog/introducing-niteshift-the-full-stack-cloud-for-coding-agents/ , https://app.dealroom.co/news/note/niteshift-raises-7m-seed-to-give-coding-agents-a-model-agnostic-cloud
- Nov 2026 rounds: Plurai $13M seed led by Team8, agent simulation (11 Nov) [S] https://dealroom.co/news/172033-plurai-raises-13m-seed-to-stress-test-ai-agents-before-launch/ ; Graphon Labs $35M Series A led by RRE, model-neutral memory (10 Nov) [S] https://thenextweb.com/news/graphon-labs-35m-series-a-ai-agent-memory ; Inkbox (YC S26) $5.3M seed, agent email/phone/identity [S] https://www.ycombinator.com/companies/inkbox ; Restate $20M Series A durable execution (Sept; Redpoint listed) and Sapiom $35M A (Aug; Dragonfly lead, Accel participating) [S] https://pulse2.com/sapiom-raises-35-million-series-a-to-scale-ai-agent-infrastructure/ . Phaze $8.8M a16z seed appears in one aggregator only [U]. All of these sit in categories already rejected/occupied (evals/simulation, memory, durable execution, payments, identity). I found no Oct-Dec 2026 announcement from Accel/Lightspeed/Index/Benchmark/Redpoint for a genuinely new category [S].
- GitHub (week 18-25 Nov 2026): last30days-skill +5,448 stars, ffmpeg-skill +3,891 (machine-readable contract + MCP), open-code-review +3,015 (keeps deterministic rules separate from LLM findings), modern-web-guidance-src +2,694 (current web guidance vs stale model knowledge). Skills/guidance packs dominate; stars are attention, not adoption. [V via secondary] https://www.shareuhack.com/en/posts/github-trending-weekly-2026-11-25
- Product Hunt snapshots: Plurai Simulation #1, Kilo Code v7 (parallel agents, multi-model compare) #1, Spacefast by Automattic, Tracea. Undated snapshots. [S] https://www.producthunt.com/
- Show HN Dec 2026: could not find specific posts via the search tool. [U]

## 2. What hurt operators running agents (pain evidence)
- Cognition (Apr 2026): containers share a kernel so VM-level isolation needed (>1 year microVM work); session state lost across async waits, snapshot/restore "longest infrastructure project"; orchestration >3 quarters; each integration has own auth/permissions; "a large cloud data platform company abandoned its attempt". Vendor post, incentive to emphasize difficulty. [V] https://cognition.com/blog/what-we-learned-building-cloud-agents
- Cursor (Jan 2026): agents held locks too long or crashed holding them; 20 agents slowed to throughput of 2-3; optimistic concurrency simpler; drift/churn without hierarchy; "multi-agent coordination remains a hard problem"; planners don't wake when tasks complete. No dollar figures. [V] https://cursor.com/blog/scaling-agents
- Uber (Aug 2026): WAU 7x, agentic requests 9.4x Feb-Aug; >70% of PRs agent-attributed; MCP schemas add ~50-70K tokens per session with 100+ tools; cache expiry on idle gaps forces full-price rebuilds; compaction at 400K tokens; open items: skill "papercuts" from traces, model-migration quality. Total AI spend "relatively stabilized since April". [V] https://www.uber.com/blog/efficient-software-factory/
- SignalFire CTO piece: one team 150+ agents, 20B tokens/day; review bottleneck; handoffs lose context; tools "to exercise judgment over 40 parallel agent outputs barely exist". [V] https://www.signalfire.com/blog/how-modern-ctos-actually-run-ai-agents-at-scale
- AI Engineer World's Fair 2026 trends: skills must be rewritten after each model release ("skills hell"); loop reliability unsolved; harness engineering. [V] https://latent.space/p/aiewf26trends
- ETH study: repository context files gave no task-success gain and raised inference cost >20%. [S] https://arxiv.org/html/2602.11988v1
- PocketOS (Apr 2026): Cursor agent on Claude Opus 4.6 deleted prod DB and volume backups via one Railway API call in 9 seconds; backups co-located; Railway later restored data and widened delayed-delete. [S] https://www.tomshardware.com/tech-industry/artificial-intelligence/claude-powered-ai-coding-agent-deletes-entire-company-database-in-9-seconds-backups-zapped-after-cursor-tool-powered-by-anthropics-claude-goes-rogue
- Bug bounties: HackerOne March 2026 46,947 submissions (+76% YoY), valid share flat ~25%; curl ended its bounty; Google and Node paused programs. [S] https://www.computing.co.uk/news/2026/security/bug-bounty-platforms-battle-ai-slop , https://hackaday.com/2026/01/26/the-curl-project-drops-bug-bounties-due-to-ai-slop
- Triple outage (ChatGPT, Claude, Grok/Gemini) 3 Sept 2026; commentary that a failed request may be minutes of tool work. [S] https://www.forrester.com/blogs/the-triple-ai-outage-is-a-wake-up-call-for-enterprises/

## 3. Hypotheses (ranked)

### H1. Harness Ablation Lab: repo-replay A/B of coding-agent configuration (AGENTS.md, skills, MCP servers, hooks, model) -- score 60
- Customer: eng leaders/platform teams with 30-300 developers on Claude Code/Codex/Cursor (Uber/Salesforce-style, but smaller; Series A-C startups).
- Workflow: they add AGENTS.md rules, skills, MCP servers by folklore; after each model release skills regress; nobody knows which pieces help.
- $ consequence: ETH: context files no gain, +20%+ cost [S]. Uber: 50-70K tokens/session schema overhead [V]. Salesforce: over-contexting degrades quality, token spend treated as engineering problem [S] https://www.salesforce.com/news/stories/agentic-shift-for-salesforce-engineers/ . Dollar figure for a 100-dev team: [U] (not found).
- Competitors searched: SkillCI (OSS Go, skill regression in CI) [S] https://pkg.go.dev/github.com/kabirnarang39/skillci ; Anthropic skill-creator benchmark mode [S] https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills ; Anthropic tool search (-85% tool-definition tokens) [S] https://www.anthropic.com/engineering/advanced-tool-use ; papers on automated harness evolution, no mature product found [S] https://arxiv.org/html/2604.25850v2 ; Raindrop/Braintrust partially.
- Absorption risk: medium-high. Anthropic ships tool search and skill benchmarks; lab tools only test their own model. Neutral cross-vendor (Claude vs Codex vs Cursor config) is the defensible part.
- 30-day MVP: CLI mines last N merged PRs/issues with passing tests from a repo, runs configs headless against Claude Code/Codex with the customer's key, reports pass@1, tokens, wall time per config with ablation of each rule/skill/MCP server. Outreach: eng leads posting on token spend.
- Grows with models: every release changes which skills/rules are harmful; more vendors/tools to compare.
- Overlap warning: shares replay engine with T40 and Raindrop-style replay; I would not run it as a separate company, use as T40's coding-agent wedge.
- Vector 6,5,8,6,5,7,8,4,6,5.

### H4. Neutral endpoint auditor: silent model change detection plus billed-token verification -- score 55.5
- Customer: companies spending $10k+/month on frontier APIs; secondarily procurement/CFO of AI-native firms.
- Workflow: reasoning tokens are billed but hidden; providers change models/routing without notice; customers cannot verify either.
- $ consequence: position paper (ICML 2026) says hidden reasoning tokens can exceed visible answer tokens by more than 10x and users cannot verify billing; a third-party auditor (CoIn) reported up to 94.7% detection of token-count inflation [S] https://icml.cc/virtual/2026/poster/67170 , https://arxiv.org/html/2505.18471v1 . No documented customer disputes found [S]. Actual overbilling magnitude: [U].
- Competitors: AIStupidLevel (OSS benchmark+router), DriftWatch (commercial), Artificial Analysis, practitioner canary scripts [S] https://dev.to/isray_notarray/is-ai-getting-quietly-dumber-a-247-benchmark-that-catches-llm-degradation-2g6p ; none looked dominant.
- Absorption: structurally hard for vendors to credibly self-audit (adversarial-to-vendor, the one genuinely neutrality-native idea here). Risk is not absorption but weak WTP and weak recurring pain; providers could expose reasoning-token detail.
- 30-day MVP: proxy/log reader that reconciles client-side counts against invoices, plus canary prompts on the customer's actual endpoints with change-point alerts and fingerprint of model identity. Free tier sells itself via a public tracker.
- Grows with models: more hidden compute per call, more internal routing by labs, more variants.
- Vector 5,4,6,5,7,6,7,6,5,5.

### H2. Inbound-agent verifier for maintainers and bounty programs (auto-reproduce submissions) -- score 51.5
- Customer: security teams running bounty/VDP programs, large OSS foundations; (not individual maintainers: no budget).
- Workflow: agent-written reports/PRs flood intake; valid share ~25%.
- $ consequence: HackerOne +76% YoY submissions at ~25% valid; programs paused/closed (curl, Google, Node) [S] links above. Triage cost per report: [U].
- Competitors: HackerOne Hai agentic validation, Bugcrowd pre-submission validation and rate limits, HackenProof 70% auto-triage [S] https://www.helpnetsecurity.com/2026/11/03/kara-sprague-hackerone-ai-bug-bounty/ ; no funded standalone startup found [S].
- Absorption: high; platforms own the data and workflow.
- 30-day MVP: GitHub App that runs reported PoC in an isolated container and posts pass/fail evidence; target 1-2 language ecosystems.
- Grows with models: stronger models produce more plausible slop; verification gets more valuable.
- Weakness: customer is not agent builders; buyers outside "AI infra" budget; sells to security orgs.
- Vector 7,4,6,4,4,8,6,4,3,3.

### H3. Contract-drift sentinel for third-party APIs/MCP servers agents consume, with auto-fix PRs -- score 50
- Customer: teams whose agents or code call many third-party APIs/MCP servers.
- Pain: MCP tool description/schema changes silently alter agent behavior; CI does not cover servers you do not own [S] https://dev.to/flarecanary/mcp-servers-are-apis-monitor-them-like-apis-3af1 . A "44% changed contract in 36 hours" claim is single-source, ignore [U].
- $ consequence: not quantified anywhere I found [U].
- Competitors: Okapi, APIDrift, FlareCanary, Bellwether, mcp-contract, mcpdiff, Refold ($6.5M seed), Fern/Stainless provider-side [S] https://www.ycombinator.com/rfs ; YC F26 RFS #13 invites entrants.
- Absorption: provider-side SDK generators and Dependabot-like features; crowded already.
- MVP: 30 days is easy (poll tools/list + OpenAPI diff + behavioral probes). Hard part is the fix-PR.
- Grows with models: more tool calls per agent; but more intelligent agents also self-repair.
- Vector 5,3,6,5,3,7,9,3,6,4.

### H5. Agent-proof recovery for long-tail dev platforms (off-platform immutable backups plus action rewind) -- score 47.5
- Customer: small startups on Railway/Supabase/Neon/Vercel using coding agents.
- Pain: PocketOS 9-second wipe; most recent separate backup 3 months old [S].
- Competitors: Rubrik Agent Rewind (enterprise, "no direct competitors" is vendor claim) [S] https://www.rubrik.com/blog/company/26/11/agent-rewind-undo-agent-action-keep-everyones-work ; platforms themselves (Railway fixed policy), Supabase/Neon branching.
- Absorption: very high; also sits near rejected undo/settlement items (earlier T03 scored low).
- Vector 6,3,5,5,3,7,7,3,5,3.

### H6. Cross-vendor agent-config governance (rules/skills/hooks sync plus drift CI) -- score 46.5
- Customer: teams mixing Claude Code/Codex/Cursor. Pain: config sprawl; "skills hell". Competitors: Ruler, rulesync, agent-rules-sync (OSS, free, CI drift checks) [S] https://docsearch.algolia.com/mcp/docs/repo/intellectronica/ruler . Free OSS plus vendor marketplaces cap WTP. Fold into H1 as a feature.
- Vector 5,3,4,5,3,7,9,2,6,3.

### H8. Counterparty-side agent admission control for API/SaaS providers (per-agent budgets, fan-out shaping) -- score 46.5
- Customer: API-first vendors receiving agent traffic (a16z framing [V]). Competitors: AWS AgentCore Gateway native rate limiting (Aug 2026), Gravitee, Zuplo, SatGate, Cloudflare [S] https://aws.amazon.com/blogs/machine-learning/configure-rate-limits-for-ai-traffic-on-agentcore-gateway/ . Overlaps rejected gateway/identity items; hyperscalers absorb. No pricing evidence found.
- Vector 4,4,5,6,3,6,6,4,4,5.

### H7. Cross-vendor multiplayer/handoff for live agent sessions -- score 44
- YC F26 #4 asks for it. Cursor Projects (multiplayer), Google GitHub Next Ace, Zed Delta, Agor (OSS), ccshare, mpai, continues/casr bridges exist [S] https://cursor.com/blog/projects-multiplayer . PostHog's own data says coding is still mostly solo [S] https://posthog.com/newsletter/multiplayer-ai.md . Handoff via transcripts is context injection, not migration [S]. Vendors will absorb; neutral wedge weak.
- Vector 4,3,6,5,3,6,6,3,5,4.

### H10. Provenance ledger for agent-written code (Agent Trace) -- score 42
- Cursor's Agent Trace is an open draft spec, on Thoughtworks Radar, supported by Cline/OpenCode/Git AI [S] https://github.com/cursor/agent-trace , https://www.thoughtworks.com/radar/platforms/agent-trace . No evidence anyone pays; spec explicitly excludes ownership/copyright. Possible compliance/M&A angle is [U].
- Vector 3,3,5,4,5,5,7,4,3,3.

### H9. Cloud for small software (YC F26 #3) -- score 40
- Replit $400M at $9B (Mar 2026), Vercel ~ $340M ARR est., Ample Computer, Hatchable, Compartment, Val Town (still seeking PMF per its own update) [S] https://sacra.com/research/340m-year-heroku-for-claude-code/ . Crowded and platform-absorbed.
- Vector 3,4,4,6,2,5,5,3,4,5.

## 4. Killed quickly (not scored)
- Prompt-cache keep-alive proxy (Uber idle-gap cache expiry): vendor TTL changes absorb; FinOps-adjacent.
- Cross-provider failover that preserves mid-run state: durable execution crowded (Restate $20M, Temporal); outage evidence mostly secondary.
- Judgment/review UI for 40 parallel outputs (SignalFire): close to rejected human-attention routing; Kilo Code etc. ship comparisons.
- Compliance evidence packs (YC F26 #12): enterprise GRC sale, violates no-enterprise constraint.

## 5. Ranked summary
1. H1 Harness Ablation Lab 60 (ties T40; use as its wedge)
2. H4 Neutral endpoint auditor 55.5 (best whitespace/neutrality, thin WTP)
3. H2 Inbound-agent verifier 51.5
4. H3 Contract-drift sentinel 50
5. H5 Agent-proof recovery 47.5
6. H6 Config governance 46.5
6. H8 Agent admission control 46.5
8. H7 Cross-vendor multiplayer 44
9. H10 Provenance ledger 42
10. H9 Cloud for small software 40
(T40 proxy 62.5)

## 6. Honest gaps
- Could not fetch YC primary pages, Show HN Dec 2026, or Oct-Dec firm-authored investment memos; search tool is synthesized and US-only.
- No WTP datapoints (price quotes, contracts) found for any category.
- Star counts and funding rounds mostly via aggregators.
