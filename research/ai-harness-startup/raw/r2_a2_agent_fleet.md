# R2-A2: Agent-Fleet Infrastructure (H3/H30) — Parallel Long-Running Coding Agents

Date: 2026-12-05. Method: 42 WebSearch queries + 9 WebFetch reads. Every fact carries a URL. Tags: [V] = read on primary/near-primary page; [S] = secondary/snippet only; [U] = unverified or conflicting. Search tool returned summaries, so many numbers are [S] unless stated.

---

## 1. Real pain evidence (2026)

### 1a. Volume of agent PRs is now huge
- GitHub Octoverse 2026 (reported by press, primary not opened) [S]: agents started >40% of PRs in Sept 2026, up from 17% in March; ~110M agent-started PRs in one month; 1.3B merged PRs over the year; agent-involved PR 2-week merge rate 83% (Feb) -> 90% (Sep) vs ~86% non-agent. https://visualstudiomagazine.com/articles/2026/10/29/github-octoverse-agents-started-more-than-40-percent-of-september-pull-requests.aspx
- Jellyfish [S]: top AI adopters ~1.8x PR throughput, autonomous agents generating 21% of their PRs; ~24% cycle-time drop 0%->100% adoption; no significant link to revert rates. https://jellyfish.co/2026-state-of-engineering-management/ and https://jellyfish.co/ai-engineering-trends/
- Stack Overflow 2026 survey (Oct 2026) [S]: 66% use coding assistants/agents, 26.2% automated agent workflows; April pulse: agent use 59%, Claude Code 55%. https://theregister.com/software/2026/10/10/stack-overflow-survey-finds-devs-hooked-on-ai-but-not-totally-sold-on-its-judgment/5301662 and https://devopsdigest.com/developers-positive-about-ai-trust-remains-conditional

### 1b. Review bottleneck (pain c) — strongest evidence
- Faros "Acceleration Whiplash" 2026 (22,000 devs, 4,000+ teams; compares each org's lowest vs highest AI-adoption period) [S]: median time in review +441.5%, time to first review +156.6%, PRs merged with no review +31.3%; later "Speed Trap" says unreviewed merges now 76.3%. https://faros.ai/blog/ai-acceleration-whiplash-takeaways , https://www.faros.ai/blog/ai-speed-trap-takeaways . Faros is a vendor selling analytics. Earlier 2025 Faros: +21% tasks, +98% PRs, +91% review time https://www.faros.ai/blog/ai-productivity-paradox-report-2025
- Bain 2026 Global Technology Report via CIO Dive [S]: ~21% more tasks, review time +91% (the number in the brief; it comes from the 2026 report, not 2025). https://www.ciodive.com/news/bain-co-technology-AI-coding-deployment/831938/
- LeadDev/CodeRabbit-sponsored survey, 377 respondents [S]: 45% name review capacity as top bottleneck; half see >=25% more PRs per dev; 67% say PRs grew; 38% say review cycles slowed vs 25% sped up; 47% let the same agent review its own code. https://leaddev.com/wp-content/uploads/2026/11/FINALL-AI-Code-Review-Report-2026.pdf , https://venturebeat.com/technology/nearly-half-of-surveyed-engineers-and-leaders-say-the-ai-agents-that-write-their-code-also-review-it (vendor-sponsored, small sample)
- LinearB 2026 benchmarks (8.1M PRs, 4,813 teams) [S]: AI PRs merged within 30 days 32.7% vs 84.4% manual; "5.3x longer review wait" appears only on a third-party blog [U]. https://linearb.io/resources/engineering-benchmarks-report
- Atlassian AI SDLC index [S]: CI wait ~86.5 hrs/dev/yr (equal to review wait); AI spend per unit output +4.5x Apr-Sep 2026. https://atlassian.com/blog/ai-sdlc-index
- Practitioner: "My four agents finished in 25 minutes. Reviewing and merging their work took me three hours." https://pub.towardsai.net/i-ran-4-claude-code-agents-in-parallel-the-bottleneck-was-me-f596bc7f393e [S, anecdote]

### 1c. Merge / conflict hell (pain a)
- AgenticFlict (arXiv 2604.03551, AIware 2026) [V abstract]: 142K+ agent PRs, 107K processed by deterministic merge simulation, 29K+ with conflicts = 27.67% conflict rate; 336K conflict regions; varies by agent. https://arxiv.org/abs/2604.03551 . Caveat: simulated merges against base, not necessarily real-time concurrency.
- CooperBench (arXiv 2601.13295) [S]: 600+ collaborative tasks, 12 libraries; two-agent teams succeed far less than one agent doing both (~25% for GPT-5 / Sonnet 4.5). https://arxiv.org/abs/2601.13295
- Cohesion-aware partitioning (arXiv 2606.00953) [S]: naive file-based parallelism +60% cost for only +3.2% pass rate because cross-file type contracts break. https://arxiv.org/pdf/2606.00953
- Practitioner posts: worktrees prevent file collisions but defer conflicts to merge time; semantic conflicts compile and pass lint. https://augmentcode.com/guides/git-worktrees-parallel-ai-agent-execution , https://dev.to/seakai/the-3-failure-modes-we-hit-running-21-ai-agents-on-one-codebase-p09 , duplicate CI from parallel pushes is a named failure mode. All blogs, mostly vendor-adjacent; practical ceiling reported "3-5 parallel tasks". No rigorous 2026 measurement of conflict rate among truly concurrent fleets found.
- GitHub's own docs warn: "Agents working in parallel can create merge conflicts if they touch the same files. Be thoughtful about partitioning work." https://github.blog/ai-and-ml/github-copilot/how-to-orchestrate-agents-using-mission-control/
- Mergify State of Merge Queues 2026 (~153K merges, ~160 teams, 90 days) [V]: AI-assisted PRs broke main 1.9% vs 4.4% for non-AI (counter-intuitive; observational); teams of 40+ break main 12.5%; 94% of private merges not batched; AI PRs in ~1 of 7 private merges. https://mergify.com/blog/state-of-merge-queues-2026 (vendor data). Note: this DISCONFIRMS "agent PRs break main more".

### 1d. CI cost / latency (pain b)
- Anthropic engineering post [V]: CI job volume +25x in six months, test count 10x, ~8x code/quarter vs 2021-25, Claude authors 80% of it; test-impact-selection listener lagged up to 20 min; three patches lasted 70, 29 days, <1 day; redesign took 3 weeks for 1 engineer. https://claude.com/blog/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic
- Pydantic/Logfire [V]: merged PRs 2,032 per 30 days (Aug 2026) vs 365 same window 2025; CI cost $3.8K (Apr) -> $10.8K (Jul) -> $18.2K (Aug), then $5.7K (Sep) after moving to RunsOn on AWS (Graviton + Spot); 1.6M runner-minutes in Sept. https://pydantic.dev/articles/ai-oh-my-ci.md . Key insight: the fix was runner cost (commodity), not smarter selection.
- arXiv study of 61,837 CI runs from agent PRs [S]: higher agent PR frequency correlates with lower workflow success. https://arxiv.org/html/2604.18334
- Linear: CI is the bottleneck for developers and agents. https://linear.app/now/ci-bottleneck-reworked [S]
- Test coverage: agents include test changes in only 49.6% of code-changing PRs (arXiv 2607.18057, 4,882 PRs) [S]. https://arxiv.org/pdf/2607.18057
- Flaky tests: rigorous figure is modest, ~2.5% of productive dev time in one industrial case; 9.8-16.3% of failed pipeline runs involved undetected flaky failures (2026 TSE study). https://portal.fis.tum.de/en/publications/cost-of-flaky-tests-in-continuous-integration-an-industrial-case-/ [S]. Trunk analyzed 20.2M CI jobs https://hackernoon.com/lite/we-analyzed-202-million-ci-jobs-in-trunk-flaky-tests-heres-what-we-learned-part-1 [S]

### 1e. Provenance / rollback (pain f)
- New Stack May 2026: teams cannot reconstruct what an agent-authored MR consumed or who approved it; agent often runs on a shared service token; reverts become "manual archaeology". https://thenewstack.io/agentic-cicd-audit-compliance-gap/ [S, opinion]. Only OSS point tools found (agentdiff https://docs.rs/agentdiff , Asqav, Matrix Scroll). No funded product. Pain is real but a compliance/regulated-buyer pain, with no hard $ evidence.

### 1f. Environment reproducibility (pain d), repo knowledge (e)
- Only anecdotal: shared mutable state (build caches, test DBs) causes races between agents (Augment guide above). No quantified 2026 data found. Not pursued deeply; sandboxes/dev-env is the crowded category the brief already rejected.

---

## 2. Competitors and incumbents

| Player | Funding / status | Price | Agent-native or retrofitted | What it does NOT do |
|---|---|---|---|---|
| Graphite | Acquired by Cursor Dec 2025 (TechCrunch/SiliconANGLE; both investors incl. a16z, Accel); keeps operating standalone. https://techcrunch.com/2025/12/19/cursor-continues-acquisition-spree-with-graphite-deal | Team $40/seat/mo annual incl. merge queue; seat counts anyone whose PR Graphite reviews https://graphite.com/docs/billing-plans [S] | Retrofitted (stacked PRs + queue), now agent-integrated (Cursor Cloud Agents inside Graphite, Mar 2026 https://graphite.com/blog/cursor-cloud-agents) | No published semantic-conflict prediction across concurrent agent branches; no CI cost layer |
| Mergify | Funding not found [U]. Pricing: Free; Max $21/active seat/mo https://mergify.com/pricing [S] | per seat | Retrofitted; publishing agent-throughput content https://mergify.com/blog/merge-queues-and-ai-coding-agents | Queue is CI-result based; no pre-dispatch conflict planning |
| Trunk | $25M Series A 2022 (~$28.5M total); no later round found. https://www.cbinsights.com/company/trunk-technologies [S] | Free <=5 committers; paid custom | Retrofitted | Flaky tests + queue; little agent-specific |
| Aviator | Funding not found [U]. Positioning: "AI made code easier to write, not easier to ship"; Aviator Verify (checks PR vs acceptance criteria, keeps evidence), Runbooks (agent-created stacked PRs), MergeQueue "1,000+ PRs/day" https://www.aviator.co [V] | Not public | Pivoting to agent-native | Closest direct competitor to risk-tiered review + merge; no conflict prediction seen |
| GitHub merge queue + Copilot | Platform. Agent Merge (Oct 28, 2026): "Watch and fix" auto-fixes failing Actions and merge conflicts in cloud env, combinable with auto-merge; paid Copilot plans https://blog.github.com/changelog/2026-10-28-agent-merge-watches-and-fixes-pull-requests-in-the-cloud/ [V]. Async merge API GA, stacked PRs public preview Aug 2026 https://github.blog/changelog/2026-10-01-github-async-merge-api-generally-available [S] | Bundled | Native | Textual conflict + CI fix per PR; does not plan across a fleet or detect semantic conflicts |
| GitHub Copilot app / Agent HQ / Mission Control | Parallel sessions, each in own worktree (Build 2026) https://github.blog/2026-06-02-github-copilot-app-the-agent-native-desktop-experience/ [S] | Paid Copilot | Native | Docs tell humans to partition tasks themselves |
| CircleCI Chunk | Autonomous CI fix agent; Chunk Sidecars (Jun 2026) validate agent work pre-push, free to CircleCI users https://circleci.com/chunk/ , https://infoq.com/news/2026/06/circleci-chunk-sidecars [S] | Free/bundled | Agent-native add-on to retrofitted CI | CircleCI-only |
| Nx Cloud | Self-Healing CI, AI credits (~$0.00055 each), free on all plans [S, pricing pages conflict] https://nx.dev/docs/features/ci-features/self-healing-ci | credits | Agent-native feature | Nx workspaces only |
| Depot | $10M Series A Mar 2026 (Felicis, YC) https://depot.dev/blog/depot-raises-series-a [S]; Blacksmith $10M Series A (GV) 2025 https://www.techcrunch.com/2025/09/17/google-ventures-doubles-down-on-dev-tool-startup-blacksmith-just-4-months-after-its-seed-round/ ; WarpBuild small/unclear [U]; RunsOn (OSS-ish self-host, Pydantic's pick) | Blacksmith ~$0.0025-0.004/min, 50% below GH, 3,000 free min [S, rates conflict] | Retrofitted runner commodity | Pure compute/caching; race to the bottom on price |
| Develocity (Gradle) PTS | Per-committer annual quote https://gradle.com/pricing ; CloudBees Smart Tests (ex-Launchable) | Quote | Retrofitted ML test selection (Gradle/Maven) | JVM-centric; not agent-aware |
| BuildBuddy / EngFlow | EngFlow $18M Series A 2022; BuildBuddy ~$4.6M total [S CB Insights]; BuildBuddy "Remote Bazel with agents" https://www.buildbuddy.io/blog/remote-bazel-with-agents/ | Usage | Bazel-only | Requires Bazel adoption |
| CodeRabbit | $60M Series B Sep 2025 ($550M); $143M Series C Aug 2026 at $1.5B [S] https://thenextweb.com/news/coderabbit-raised-143m-to-read-the-code-ai-wrote | ~$12-48/dev/mo (sources conflict) | Review; now agent-positioned | No merge sequencing, CI cost |
| Greptile | ~$29M total [S] https://sacra.com/c/greptile ; $30/seat + $1 per review beyond 50 (Mar 2026) | | | |
| Qodo (PR-Agent OSS handed to community Apr 2026), Cursor Bugbot (usage-based ~$1-1.50/run per one source [U]) | | ~$30/user | | |
| Anthropic Claude Code Review | Launched Mar 9 2026; usage-billed, ~$15-25/review at launch https://code.claude.com/docs/en/code-review-costs [S] | Team/Enterprise | Platform-native | Review only |
| Conductor | $22M Series A Mar 2026 (Spark, Matrix) [S] https://thenewstack.io/?p=22823326 ; Meta acquisition claim Nov 2026 [U single aggregator] | Mac app | Agent-native orchestrator (worktrees, diff review) | Local; no org-level merge/CI governance |
| Superset (Elastic License), Vibe Kanban (sunsetting per a competitor page [U]), Parallel Code | OSS/early | | Agent-native | Same: single-user worktree managers |
| Factory | $150M Series C Apr 2026 ($1.5B); $200M at $5B Sep 2026 [S] https://www.thestar.com.my/tech/tech-news/2026/09/16/ai-coding-agent-startup-factory-triples-valuation-to-5-billion-in-latest-funding-round ; Cognition ~ $25B per one source [U] | Enterprise | Agent vendor | They ARE the fleet producers; will build their own integration layer |
| Tembo, Charlie, Sweep | Search returned nothing usable [U] | | | |
| Nerveplane (author-built, arXiv 2610.07261) | Research prototype; scheduling-based planner | n/a | Agent-native | Proves concept; indicates idea is "in the air" |
| Free local "Claude Code Merge Queue" / AgentMash | Indie/OSS tools in search results [S] https://itnext.io/make-your-agents-take-turns-pushing-code-3a8958b56f5b | free | Agent-native | Signals DIY substitutes and low WTP at the individual level |

Summary: queue/stack/review is occupied by Graphite (now Cursor), Mergify, Aviator, GitHub native. CI runners are a funded price war. Agent-aware CI repair is being given away free by CircleCI, Nx, GitHub. Open space: cross-agent pre-dispatch conflict/overlap planning and semantic-integration validation, which no incumbent has shipped (only the GitHub docs telling humans to partition).

---

## 3. Budget owner and measurable dollars

- Buyers: VP Eng / Head of Platform / DevEx lead / CTO at 20-300 dev orgs that already pay for CI minutes (GitHub Actions or runner vendors) and a PR tool (Graphite, Mergify, CodeRabbit).
- Existing spend categories and price points: merge-queue/PR tooling $21-40/seat/mo (Mergify, Graphite); AI review $12-48/seat or $1-25 per review (CodeRabbit, Greptile, Bugbot, Claude Code Review); CI runners (Blacksmith ~50% under GitHub); test selection per-committer annual quote (Develocity). A 30-dev team at $21-40/seat = $630-1,200/month, which sits in the target $500-2,000 band but only if you displace/extend a queue tool.
- Measurable $:
  - CI minutes: Pydantic went $3.8K -> $18.2K/month on a team that merged 2,032 PRs/30d [V]. Savings from runner swap were ~69% (that is commodity, not your product).
  - Reviewer hours: Atlassian ~86.5 hr/dev/yr lost to review wait [S]; at an assumed $100/hr loaded (my assumption) that is ~$8.6K/dev/yr; a 5% reclaim across 50 devs is ~$21K/yr. Treat as assumption-driven.
  - CircleCI vendor model: ~$900K/yr for 50 devs with unoptimised agentic CI [S, vendor model] https://circleci.com/landing-pages/assets/2026-q2-state-of-software-delivery-report.pdf
  - Incident cost: no measured agent-PR incident-cost data found [U].
- Weakness: no source shows a platform team with an explicit line item "agent-fleet merge/conflict" budget today. The money sits in existing seat/CI lines, which the incumbents already capture.

---

## 4. Research mechanisms (arXiv IDs seen; all start with 26)

From /home/user/harness-research/01_research_papers.csv (rows seen): 2603.18897 (parallelizing tool execution and LLM generation, PASTE), 2604.16469 (B-PASTE), 2605.13360 (Speculative Interaction Agents), 2605.22154 (IdleSpec), 2606.07846 (cost-aware speculative execution), 2609.03236 (Speculative Macro Commit), 2609.38201 (TomasuLLM out-of-order speculative execution), 2607.00269 (Mnemosyne workflow admission control), 2610.13356 (SWE-Critix verifier), 2611.41382 (deterministic conflict resolution for shared memory). The CSV has no paper specifically on semantic merge or test selection.

From my web searches:
- Conflict / coordination: 2610.07261 NP-Bench + Nerveplane scheduling planner: clean integration 1/9 -> 9/9 scenarios, merge conflicts 13 -> 0, benefit did not shrink with stronger models [V abstract]. 2605.20563 STORM: write-time conflict detection beats worktree baseline by +18.7 on Commit0-Lite [V abstract]. 2601.13295 CooperBench. 2603.21489 CAID (centralized delegation, branch-and-merge) [S]. 2606.00953 cohesion-aware partitioning [S]. 2611.00314 decentralized multi-agent coordination in shared codebases [S, snippet]. 2604.03551 AgenticFlict (dataset).
- Merge resolution: 2605.25890 Merge-Bench/LLMergeJ (7.9K hunks, 14B model ~49% exact match) [S]; 2605.17279 Rover [S]; 2607.27674 Java merge conflicts with calibrated judge (~55% match) [S]. Note: ML resolution stays roughly coin-flip; so resolution is not a reliable moat, prevention/scheduling is.
- Speculative execution: 2603.18897 PASTE (-48.5% task completion time, 1.8x tool throughput) [S]; 2605.13360; 2606.02483 Ghost Tool Calls (privacy of speculation) [S]. Relevance here is mostly agent latency, not fleet merge; could apply to "speculative CI" (start CI for likely-next-state) but I found no paper doing that.
- PR/test data: 2601.03556 tests in agentic PRs; 2607.18057 coverage of agentic PRs; 2607.12057 predicting acceptance and review effort; 2601.18749 and 2602.19441 (MSR '26 on AIDev, 932K agent PRs). Predictive test selection: no 2026 arXiv paper found specific to agent PRs.
- Enabler read: the strongest mechanism is declared-scope scheduling + producer/consumer merge ordering (2610.07261), cheap to implement without model training, consistent with the constraints. Its authors claim gains hold with stronger models, supporting value rising as agent count grows (single-source claim, a paper by a product author: bias risk).

---

## 5. Platform absorption risk

- High and already happening: GitHub Agent Merge (Oct 2026) auto-fixes CI and conflicts [V]; Copilot app with worktree-per-session, Mission Control, async merge API, native stacked PRs [S]; Cursor owns Graphite (queue + stacks + review) [S]; Anthropic built its own test-impact selection and sells Code Review [V/S]; CircleCI Chunk and Nx self-healing give CI repair away [S]; Factory/Cognition/Cursor have the funding to build fleet governance.
- Is the specific whitespace (cross-agent pre-dispatch scheduling / semantic integration gate) absorbable? Yes: Copilot Mission Control and Cursor+Graphite sit exactly at task dispatch and merge, and Cursor explicitly plans deeper Cursor-Graphite integration [S]. A planner is a feature for an orchestrator.
- Value-vs-model-quality: Agent PR volume keeps climbing (17% -> 40%+ of GitHub PRs in 6 months [S]), so pain scales up with model quality. But the incumbent distribution advantage also scales; and better models reduce textual conflicts and may self-coordinate (CooperBench shows coordination weakness today, [S]). Net: demand rises, defensibility does not.
- Counter-signal: neutral cross-vendor layer is valuable because orgs run mixed fleets (Claude Code + Codex + Cursor + Copilot; Stack Overflow shows broad multi-tool use [S]). Platform vendors each only see their own agents. This is the one structural argument for an independent player.

---

## 6. 30-day MVP feasibility and first-customer path

- Feasible build for 2 engineers (no model training): GitHub App that (1) ingests open agent PRs/branches and computes file/symbol/import-graph overlap and base-staleness; (2) posts a "conflict risk + merge order" check run; (3) optionally a lightweight merge-order controller that re-validates the integrated head (cheap pre-merge integration test of PR pairs) before the real queue merges; (4) dedupes redundant CI runs from rapid agent pushes. Use tree-sitter + git merge-tree for dry-run merges; an LLM only for explanations. Reproducing the 2610.07261-style planner needs a task-scope declaration surface (agents/issue templates), which is the hard adoption step.
- Signals of demand to validate quickly: DIY tooling (local merge queues, agent task claiming) in blogs; no paid product.
- First-customer path: (a) publish an open-source GitHub Action "agent-conflict-radar" and measure on public repos with heavy agent PRs (AIDev-style data; AgenticFlict gives 27.67% simulated-conflict benchmark to cite); (b) write a data post replicating conflict rates by agent; (c) outreach to teams already blogging about running many agents (Pydantic-style posts, dev.to authors); (d) GitHub Marketplace listing. Realistic: $500-2,000/mo needs ~25-100 seats at Mergify-like $21-40, or a flat team plan. Selling to teams that run 5+ concurrent agents is a small segment today (SO: 26% automated agent workflows [S]).
- Risk to timeline: reliable semantic-conflict detection without running tests is hard; MVP is probably "textual+structural overlap + ordering + re-validate", which is close to what Agent Merge/Graphite queues partially do.

---

## 7. Strongest reasons it fails

1. Platform absorption within 6-12 months: GitHub Agent Merge shipped Oct 2026; Cursor owns Graphite; Copilot app owns dispatch. A conflict-planner is a feature at those chokepoints.
2. Crowded, funded adjacent categories (Graphite/Cursor, Mergify, Aviator, Trunk, CodeRabbit $1.5B, Conductor $22M, Depot/Blacksmith) with price anchors of $21-40/seat; little room for a new seat-priced tool.
3. Evidence that agents hurt main less, not more: Mergify data shows AI PRs break main 1.9% vs 4.4% [V]; Octoverse agent merge rate 90% [S]. Conflicts exist (27.67% simulated), but many are textual and cheaply auto-resolved by Agent Merge. The painful tails (semantic conflicts) are anecdotal, not quantified.
4. The CI-cost win in the best case study was commodity runner swap (Pydantic), and CI repair is free from CircleCI/Nx/GitHub; test selection was built in-house by Anthropic. Smart selection is a feature of CI vendors or a bespoke platform-team build.
5. Review bottleneck data is vendor-sourced (Faros, LinearB, CodeRabbit-sponsored) and review tools are the best-funded segment; risk-tiered auto-merge with "verifiable evidence" collides with the Pruvz-style outcome-verification space already rejected and with Aviator Verify.
6. Narrow initial buyer: teams running many concurrent agents on one repo with a platform owner; most still run 1-4 agents (practitioner ceiling "3-5"). Enterprise-grade buyers (Factory/Cursor/Devin customers) want vendor-integrated solutions, and you have no enterprise connections.
7. Moat: scheduling/overlap analysis is replicable from a paper (2610.07261) in weeks; data network effect is thin at small scale.
8. Research is "in the air": a prototype product (Nerveplane) already exists; being second-ish with no distribution.

---

## Scoring (0-100)

| Criterion | Weight | Score | Justification |
|---|---|---|---|
| Pain | 15 | 12 | Review time +91% to +441% (Bain, Faros), 25x CI jobs at Anthropic, 27.67% simulated agent-PR conflicts; but vendor-sourced and mixed (AI PRs break main less). |
| WTP | 15 | 8 | Money exists in seat/CI lines ($21-40/seat, CI up 4.8x at Pydantic) but no evidence of a dedicated agent-fleet budget and free alternatives from GitHub/CircleCI/Nx. |
| Tech | 10 | 7 | Scope scheduling + dry-run merges is buildable without training; semantic detection and ML resolution remain ~50% accurate (Merge-Bench). |
| Market | 10 | 8 | Agents start >40% of GitHub PRs; large TAM across every GitHub org, though fleet-heavy segment is still small. |
| Whitespace | 10 | 4 | Queue, stacks, review, CI repair, runners all occupied; only cross-agent pre-dispatch planning is open and Nerveplane/GitHub docs point at it. |
| Timing | 10 | 8 | Pain is peaking now and rising; but GitHub Agent Merge and Cursor-Graphite show the window is closing. |
| Feasibility | 10 | 7 | GitHub App MVP in 30 days is realistic; reliable semantic checks and scope declaration adoption are not. |
| Moat | 10 | 3 | Algorithm replicable from papers; platform owns dispatch and merge; only cross-vendor neutrality helps. |
| CAC | 5 | 3 | GitHub Marketplace/OSS Action and public-repo data posts are cheap channels, but buyers are a niche. |
| VC | 5 | 3 | Large market and hot sector (CodeRabbit $1.5B, Factory $5B) but acquirer-shaped (Cursor-Graphite precedent) rather than independent-scale. |
| **Total** | **100** | **63** | |

## Verdict: MERGE-INTO-OTHER

Not a standalone PURSUE: the pain is real and growing, but every sub-problem (a, b, c) is either occupied by funded incumbents or being given away by the platforms; (d) and (e) are crowded or unquantified; (f) is real but a compliance niche without a funded buyer. Use as a module inside a neutral cross-vendor "agent fleet control plane" (or inside an outcome-evidence/governance thesis), not as the wedge.

If forced to name the single sharpest sub-wedge to keep: **a vendor-neutral pre-merge integration gate for agent branches: scope/overlap-based merge ordering plus re-validation of the combined head (semantic-conflict check) and CI dedupe, shipped as a free OSS GitHub Action first.** It is the only part with documented empirical support (arXiv 2610.07261, 2605.20563, 2604.03551) and no shipped incumbent equivalent, but treat it as a 30-day validation experiment (goal: 3 teams with 5+ concurrent agents willing to pay), not a company thesis.

Key open items to verify before trusting any score: Octoverse 2026 primary text; Faros 2026 report primary; Mergify and Aviator funding; Depot/Blacksmith 2026 pricing; Conductor-Meta claim; whether Copilot Agent Merge works with merge queue.
