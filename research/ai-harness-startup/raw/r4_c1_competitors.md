# R4 C1: Hostile competitive teardown of H1 (Harness Ablation Lab), as of 2026-12-05

Tags: [V] verified on the fetched page, [S] from a search snippet or secondary summary, [U] unverified or conflicting.
About 60 web calls were made. Every fact carries a URL.

## VERDICT: CLOSED for the generic idea, NARROW for a differentiated wedge

The one-liner "replay your repo's merged PRs under different agent configs and tell us which is best" already exists in at least four shipped forms. Three of them launched between Oct and Dec 2026. A hostile reading is that H1 is a late entrant to a category with a funded commercial incumbent, a fresh OSS leader, and a first-party platform feature.

## 1. Closest competitors (ordered by closeness)

### 1a. Faros AI "Time Machine" (commercial, closest on the pitch)
- It converts merged PRs and work items into replayable tasks. It "tests the whole route: model, harness, reasoning level, skills, agent context, and routing rules". [V] https://www.faros.ai/blog/faros-time-machine
- It scores blind with a weighted checklist and an AI evaluator. It re-evaluates as models, tools and code change, and a new model is run on the same tasks. [V] https://www.faros.ai/solutions/build-your-own-bench
- Its own test used 211 tasks across 12 repos and 7 routes. The best route matched or beat quality at about 50% lower cost per task. [V] same URL.
- Customer logos shown: Autodesk, Coursera, Discord, Ironclad, SmartBear and others. These are self-reported. [V] same URL.
- Funding: the last confirmed round is a $20M Series A in June 2023. [S] https://www.cbinsights.com/company/faros/financials A $25M Series B in June 2026 appears only on PitchBook. [U] https://pitchbook.com/profiles/company/435439-81
- Gaps versus H1:
  - Its oracle is a judge checklist; the blog does not say tests are used.
  - There is no leave-one-out ablation of individual rules or MCP servers.
  - AGENTS.md and MCP are not named as variables.
  - It is a SaaS sold through demos and sales.
  - The blog is dated 2026-10-26, and the "evaluate on your codebase" blog is dated 2026-11-20.
  - https://www.faros.ai/blog/how-to-evaluate-ai-agents-on-your-codebase

### 1b. RELAI "Agent Eval Loop" (open source, fresh, closest on mechanism)
- It is Apache-2.0, with 190 stars and 18 forks. It builds evals from merged PRs and has them checked and frozen. It scores agents on solved, merge-ready, trustworthy and cost. It then edits "instruction files, skills or subagents" and keeps a change only if it helps "beyond run-to-run noise". [V] https://github.com/relai-ai/agent-eval-loop
- Product Hunt: 222 points, #3 for the day, launched on or about 2026-12-05. Company founder is Soheil Feizi. [V] https://www.producthunt.com/posts/1324683
- Companion paper: MergeReady-Bench, arXiv 2612.02506, submitted 2026-11-30. [V] https://arxiv.org/abs/2612.02506
  - 50 tasks from 20 repos, 900 attempts. 400 solved but only 172 merge-ready.
  - Cost varied 13x across agents while merge-ready rates stayed at 11-26%.
  - Repo effects (3-40%) exceeded agent effects.
  - On 7 Vue tasks, a workflow file plus a read-only reviewer subagent lifted merge-ready from 23% to 49%.
- RELAI funding: $6.9M total. The pre-seed was $5.4M, led by .406 Ventures, announced 2026-06-10. [V] https://siliconangle.com/2026/06/10/exclusive-relai-raises-6-9m-enable-verifiable-continuous-learning-ai-agents/
- Gaps versus H1:
  - Its README does not mention MCP, effort or model as optimization knobs, and the example keeps the model fixed.
  - It does not say how it behaves on a model release.
  - It names no statistical test.
  - These gaps are small and fixable in a sprint.

### 1c. Tessl (funded, adjacent, moving toward H1)
- "Repo evals" build scenarios from commits or PRs: `tessl scenario generate org/repo --commits/--prs`. They compare baseline vs with-context, with `--context` globs, `--model`, `--agent`, `--variant-json` and `--runs` up to 10. [V] https://docs.tessl.io/improving-your-skills/evaluating-your-codebase
- Scoring is a judge against a weighted rubric, not tests. Rules and MCP servers are not ablated individually. [V] same URL.
- Its cost page says "Repeat evaluations when you update a model", and states it does not offer scheduled re-optimization. [V] https://tessl.io/cost-optimization
- Funding: $125M total, a $25M seed in April 2024 and a $100M Series A in November 2024, at about $750M valuation. [S] https://techcrunch.com/2024/11/14/tessl-raises-125m-at-at-500m-valuation-to-build-ai-that-writes-and-maintains-code/ No newer round was found. [S] https://codemyspec.com/blog/tessl-review
- Pricing: Free with 1,000 credits, Team $100/mo, Enterprise custom. [S] same search; the codemyspec review gives no Tessl price.

### 1d. GitHub Copilot Evals (first-party absorption, already shipped)
- Public preview since 2026-11-17. It lets you "create an eval for a skill, custom agent, or MCP tool", run it, and "compare runs from before and after a customization change". The engine is Vally. [V] https://blog.github.com/changelog/2026-11-17-github-copilot-evals-is-now-in-public-preview/
- Limits [V]: https://agentpatterns.ai/tools/copilot/copilot-evals-first-party-harness/
  - It is tied to Copilot surfaces.
  - There is no repo-history task mining; tasks are authored by the user.
  - `runs` defaults to 1 and no confidence intervals are described.
  - It is source-available, pre-1.0, and has no cost cap.
- Graders include workspace commands such as `npm test`, so a test oracle is supported. Read this as a template for what GitHub can add next: PR mining plus statistics.

### 1e. Others in the same space
- codeprobe: Apache-2.0 CLI. It mines merged PRs, pins agent, model, preamble and MCP surface per config, and reports pairwise deltas with confidence intervals. It has 11 stars. [V] https://github.com/sjarmak/codeprobe
- reforge, RepoAgentBench, agent-evals: alpha OSS tools that build tasks from your repo and compare agents. [S] https://github.com/filipjevtic/reforge , https://pypi.org/project/repoagentbench/
- Vercel agent-eval: 284 stars. An experiment can install an MCP server and compare pass rates; `disableBundledSkills` toggles skills. It is built for framework authors. [V] https://github.com/vercel-labs/agent-eval Vercel's post "AGENTS.md outperforms skills" reports 100% vs 79% on its own Next.js 16 evals. [S] https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals
- Harbor / Terminal-Bench: the standard task format with test verifiers. It supports Claude Code, Codex, OpenHands and mini-swe-agent. Sponsors include Anthropic, OpenAI and Google compute. [S] https://www.tbench.ai/news/terminal-bench-3-0 It is the likely substrate for any entrant. https://www.mintlify.com/harbor-framework/harbor
- Netlify AXIS: it measures how well a service works for agents, not repo config. [S] https://github.com/netlify/axis
- GEPA gskill and optimize_anything: automated optimization of CLAUDE.md or AGENTS.md. SpecterOps used it on an AGENTS.md. [S] https://github.com/gepa-ai/gepa , https://specterops.io/blog/2026/06/09/prompt-engineering-security-agents-gepa
- Arize Prompt Learning: +10-15% on Cline by optimizing its rule files. [S] https://arize.com/blog/optimizing-coding-agent-rules-claude-md-agents-md-clinerules-cursor-rules-for-improved-accuracy/
- CodexOpt (PyPI): a third-party optimizer for Codex AGENTS.md and SKILL.md. Page could not be fetched. [S] https://pypi.org/project/codexopt/
- Specific Labs Real-SWE (YC F25): a benchmark from private codebases, for labs. [S] https://www.ycombinator.com/launches/TpS-real-swe-a-coding-benchmark-built-from-private-company-codebases
- SWE-smith, SWE-bench-Live, SWE-rebench and SWE-Bench++ provide the task-mining tech. The pipelines are public and Python-centric. [S] https://github.com/SWE-bench/SWE-smith , https://arxiv.org/html/2505.20411v2 , https://arxiv.org/html/2512.17419v1
- OpenHands benchmarks and Index: infrastructure, no per-repo product. [S] https://github.com/OpenHands/benchmarks

### Not found
- "Gauge" and "Lightsage": no relevant product found in the two searches run. [U]
- No YC W26/S26/F26 company on per-repo agent-config evals was found in one search. The nearest hits were Specific Labs (F25), ZeroEval (S25) and Canary (W26, QA). [S] https://www.ycombinator.com/companies/canary
- Codeflash: no funding data surfaced. [U]

## 2. Absorption and incumbents

| Player | Status | URL |
|---|---|---|
| GitHub | Shipped Copilot Evals (skills/agents/MCP) on 2026-11-17. [V] | https://blog.github.com/changelog/2026-11-17-github-copilot-evals-is-now-in-public-preview/ |
| Anthropic | skill-creator (March 2026) adds evals, benchmark mode, and baseline-vs-skill A/B. [S] `/doctor` can audit CLAUDE.md, AGENTS.md, rules, skills and subagents and suggests slimming CLAUDE.md. `/skill-doctor` shows per-skill context cost. [S] No PR-replay or auto-optimization found. | https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills , https://code.claude.com/docs/en/troubleshooting , https://flaviocopes.com/claude-code-prompt-audit.md |
| OpenAI Codex | No official optimizer found. Third-party CodexOpt exists. [S] | https://developers.openai.com/blog/skills-agents-sdk |
| Google Gemini CLI | Behavioral evals aimed at the CLI's own maintainers. [S] No customer-repo eval found. | https://geminicli.com/docs/behavioral-evals/ |
| Cursor | CursorBench is internal. Bugbot auto-learns and tests rules, but for review only (110K repos, 44K rules). [S] | https://cursor.com/blog/bugbot-learning |
| Factory | Static "Agent Readiness" scoring; raised $200M at $5B on 2026-09-15. [S] | https://docs.factory.ai/agent-readiness/overview , https://thenextweb.com/news/factory-200m-5bn-valuation-ai-coding-agents |
| Augment, Amp, Devin/Windsurf | Rules and memory features only. No empirical config evals found. Amp says evals are mainly regression tests. [S] | https://ampcode.com/news/model-evaluation , https://docs.devin.ai/onboard-devin/agents-md |

- Analytics vendors (DX, Jellyfish, Swarmia, LinearB): evidence is observational or quasi-experimental; no randomized replay experiments found. [S] https://thenewstack.io/ai-productivity-measurement-gap/ Faros is the exception, since it has crossed into replay.
- Incentives. Labs benchmark their own harness and model. The only cross-vendor comparison found is Artificial Analysis, which runs each agent on its own harness. [S] https://artificialanalysis.ai/agents/coding-agents/comparisons/codex-vs-claude-code Anthropic and OpenAI are unlikely to build a neutral cross-vendor tool. They each already ship single-vendor tooling, and GitHub (multi-model) shipped Copilot Evals. The neutral-arbiter argument still has some force, but it is weaker than assumed because Faros, RELAI and codeprobe are already vendor-neutral.

## 3. Evidence claims

### ETH study (VERIFIED)
- arXiv 2602.11988, "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?" Authors: Thibaud Gloaguen, Niels Mündler, Mark Niklas Müller, Veselin Raychev, Martin Vechev (ETH SRI Lab and LogicStar AI), submitted 2026-02-12, accepted at ICLR 2026. [V] https://arxiv.org/abs/2602.11988
- Results: context files generally do not improve task success (the arXiv abstract says they tend to reduce it), and they raise inference cost by over 20%. Both LLM-written and developer-written files induce broader exploration. [V] https://export.arxiv.org/api/query?search_query=all:AGENTS.md+AND+all:context+files and https://iclr.cc/virtual/2026/10018749 (the ICLR page was only seen in a snippet)
- Benchmarks: SWE-bench Lite and a new AGENTbench of 138 issues across 12 repos. [S] same search snippets.
- Note: the claim is "no gain, +20% cost", with the abstract even saying slightly negative. Developer-written files showed slight gains per a LinkedIn summary [S]. The "+20%" figure is a mean, not a per-repo guarantee.

### Uber MCP overhead (VERIFIED)
- The Uber engineering post says "with over 100 tools installed, this pre-loading added approximately 50K-70K tokens of schema overhead to the initial prompt". [V] https://www.uber.com/gb/en/blog/efficient-software-factory/
- Press coverage: https://www.thestack.technology/1-000-mcp-servers-zero-schema-bloat-ubers-assault-on-ai-costs (2026-09-16)
- Uber fixed it with a central MCP gateway and command-line tools, not by experiment. It also sets central defaults: compaction at 400K tokens and reasoning effort "medium". [V] https://venturebeat.com/infrastructure/uber-blew-through-its-ai-budget-then-dialed-back-context-and-reasoning-in-its-ai-coding-tools VentureBeat says Uber A/B tests these defaults across cohorts. The Uber post does not mention it. This shows large orgs make these choices by internal experiments, not a vendor product.

### Other 2026 studies
- arXiv 2601.20404: AGENTS.md was associated with 28.6% lower median runtime and 16.6% lower output tokens over 124 PRs, a result that conflicts with the ETH study. [S] https://export.arxiv.org/api/query?search_query=all:AGENTS.md+AND+all:context+files
- arXiv 2607.27250: a two-agent ablation on 17 tasks (288 runs); context strategy had no measurable effect. [S] same URL.
- arXiv 2606.15828: "configuration smells" such as context bloat, found in 42% of files. [S] same URL.
- arXiv 2611.13709: instruction adherence varies by instruction type and agent. [S] same URL.
- SWE-Skills-Bench, arXiv 2603.15401: 39 of 49 skills gave zero pass-rate improvement [S, via secondary source]. https://arxiv.org/abs/2603.15401
- SkillsBench, arXiv 2602.12670: curated skills help inconsistently (+16.2 pp average per a citing paper), and self-generated skills help not at all. [S] https://huggingface.co/papers/2602.12670
- MCP tool-description study, arXiv 2602.14878: 856 tools across 103 servers. [S] https://arxiv.org/abs/2602.14878 Blog measurements of 22.9K to 55K tokens of MCP overhead are non-peer-reviewed. [S] https://pub.towardsai.net/how-much-context-do-mcp-servers-actually-cost-we-measured-38-900-tokens-bd6187ca140d
- Takeaway: evidence is contradictory across repos and agents. That supports the need for per-repo measurement, but the same evidence is the marketing of every competitor above.

## 4. Whitespace analysis

Already covered by others:
- PR mining plus replay: Faros, RELAI, Tessl, codeprobe, reforge.
- Cross-agent and cross-model comparison: Faros, Tessl, codeprobe.
- Automatic improvement of instruction files and skills with a noise gate: RELAI (OSS).
- First-party eval of skills, agents and MCP tools: GitHub.
- Self-hosting and BYO key: codeprobe, reforge, RELAI (all local OSS).

Possibly still open (all narrow):
1. Rigorous paired statistics: sequential testing, bandits, cost-aware Pareto. codeprobe has CIs, RELAI names no test, Copilot Evals defaults to 1 run, Faros and Tessl use judges.
2. Leave-one-out ablation attribution for individual rules and MCP servers. No competitor documents this. [S] Tessl's `--skill` subset is the nearest.
3. Hooks, subagents and effort as config dimensions. Faros covers reasoning level; RELAI covers subagents.
4. Test-oracle-first scoring. Faros, Tessl and RELAI lean on judges, but RELAI explicitly argues tests are insufficient (merge-ready 172 of 400 solved). That cuts against H1's key property.
5. Continuous re-run on model release as a managed trigger. Faros claims it; Tessl says manual.

How fast can others add the wedge? RELAI is a funded team, with a lead who has a paper and launched this week, and could add MCP, effort and statistics within weeks. Faros has a sales channel and enterprise logos and could add tests as a scoring input quickly. GitHub already ships the grader and engine, and PR mining plus runs>1 is a small step.

Risks to H1's own premise:
- The oracle validity concern is confirmed. RELAI found tests passing is not merge-readiness. [V] https://arxiv.org/abs/2612.02506
- The ETH finding (+20% cost, no gain) means the achievable savings from ablation may be modest, and the economic case rests on small deltas needing many runs.
- OSS commoditization: three free tools exist (RELAI at 190 stars, codeprobe, reforge), so a paid product must beat free.

## Verdict: CLOSED (generic) / NARROW (differentiated)
Do not build "H1 as written". If anything survives, it is a statistics-and-attribution-first product (paired CIs, per-rule ablation, MCP overhead accounting) sold into orgs that distrust judge-based scoring, and it would have to ship before RELAI and Faros close the same gaps.

CSV rows are in /home/user/harness-research/raw/competitors_r4.csv.
