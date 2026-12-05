# R2-A6: Model-migration and agent-release safety (trace-replay simulator) — H7/H14

Date: 2026-12-05. About 46 searches/fetches. Every fact carries a URL. Items marked UNVERIFIED are single-source or have conflicting sources. Search-engine summaries were not always backed by the full page, so each claim is only as good as its cited URL.

## VERDICT: MERGE (score 55/100). Do not run it as a standalone company.

The pain is real and quantified. But a funded competitor already ships exactly this product (Raindrop Simulations, Sept-Nov 2026). Platforms with large distribution (Datadog, LangSmith, Arize) cover the cheap version. Labs ship free migration tooling. Treat it as a wedge feature inside another product, or narrow it to a segment the incumbents don't serve (see section 6).

---

## 1. Pain evidence

**Release and deprecation cadence (real, and accelerating)**
- Fast Company says Anthropic's frontier cadence went from about 1 model per 46 days in H1 2026 to about 1 per 26 days in H2. OpenAI went 46 to 51 days. The same piece says much of the speedup is repackaging. https://fastcompany.com/91611158/why-ai-model-releases-feel-nonstop
- The Register describes Anthropic as roughly quarterly in 2025 and almost monthly in 2026. https://www.theregister.com/a/5298448
- Anthropic commits to at least 60 days' notice before retiring a public model. https://platform.claude.com/docs/about-claude/model-deprecations
  - Opus 3 retired 2026-01-05.
  - Haiku 3.5 retired 2026-02-19.
  - Sonnet 4 and Opus 4 were scheduled for 2026-06-15.
  - Opus 4.1 was scheduled for 2026-08-05.
  - The Sonnet 4.5 and Opus 4.5 dates conflict between sources. Check the live page.
- OpenAI shutdowns found at https://developers.openai.com/api/docs/deprecations:
  - Older GPT-5 and o3 snapshots shut down 2026-12-11. This is 6 days from today.
  - Fine-tuned gpt-3.5 and gpt-4 snapshots shut down 2026-10-23.
  - The Evals dashboard and API, plus /v1/prompts, shut down 2026-11-30. OpenAI points users to Promptfoo. https://developers.openai.com/cookbook/examples/evaluation/moving-from-openai-evals-to-promptfoo
- Google: Gemini 2.0 Flash shut down 2026-06-01. The 2.5 retirement dates differ between the Gemini API and Vertex. https://ai.google.dev/gemini-api/docs/deprecations and https://discuss.ai.google.dev/t/gemini-2-5-flash-lite-retirement-date-different-for-gemini-api-vs-vertex-ai/177897

**Quantified migration pain (strongest numbers)**
- VB Pulse, September 2026, n=109 respondents. https://venturebeat.com/vb-pulse-agentic-orchestration-report-september-2026
  - 68 of the 109 (62%) had swapped the model in a production AI system within 12 months.
  - Of those 68 swappers: 41% said the new model was as good or better, 38% saw a performance drop and reworked the app, and 21% reverted.
  - So 59% reworked or reverted.
  - Effort: 19% called it almost none, 25% a few days, 29% a few weeks, 12% more than a month, and 9% stopped before finishing.
  - Caveats: the sample is self-selected, and subgroups of about 34 are imprecise by roughly ±15 points.
- The October VB Pulse edition reportedly found the swap took weeks of engineering for 69% of those who did it. I only saw that figure in a search summary. https://venturebeat.com/vb-pulse-agentic-orchestration-report-october-2026
- Bain, press release dated about 2026-11-23, 150 CFOs and finance leaders at companies with over $1B revenue. https://www.bain.com/insights/ai-agents-are-spending-are-cfos-in-control/
  - 77% report unexpected agentic AI costs.
  - Only 9% have fully implemented cost/performance-based model selection.
  - Only 17% can automatically slow or stop an agent at its limits.
  - Bain notes the survey does not establish cause and effect. The cost pain is real but not specific to migration.
- Amplify/Notion/Vercel survey, n=1,048. Evaluation is the top stack challenge at 20%, orchestration/agents is 18%, and inference cost/speed is 16%. https://www.amplifypartners.com/blog-posts/the-2026-ai-engineering-report
- LangChain State of Agent Engineering: 32% cite quality as the top production barrier. https://langchain.com/state-of-agent-engineering

**Anecdotes of breakage**
- Claude Opus 4.7 migration: sources say non-default temperature/top_p/top_k return 400, the old thinking shape returns 400, and the tokenizer produces 1.0x-1.35x more tokens. These come from DEV posts and may be unverified. https://dev.to/gentic_news/claude-opus-47-3-breaking-changes-that-will-crash-your-code-16ob. See also https://dev.to/alanwest/migrating-to-claude-opus-47-broke-my-pipeline-heres-how-i-fixed-it-278j
- Behavioral regressions are reported across Opus 4.5, 4.7 and 5 on bug trackers and aggregators. The reports are mixed in quality. Anthropic reportedly said it made no model changes and is building easier ways to report regressions. https://claudeissues.com/issue/19467-significant-regression-in-claude-code-quality-after-recent-update-opus-4-5 and https://digg.com/tech/5c07qtgy
- GPT-4o and GPT-5: developers report that the replacement handles reasoning and tool calls differently, so swapping the model ID is the easy part. https://www.docker.com/blog/gpt5-api-deprecation-ai-app-failure/ and https://simonwillison.net/2025/Aug/8/surprise-deprecation-of-gpt-4o/
- Research confirms the effect. Multi-turn model switching causes measurable drift (https://arxiv.org/abs/2603.03111). Agents that swap models show behavior transfer and drift (arXiv 2610.19712, 2611.10628, validated in section 3).

**Cost-down stories (thin evidence)**
- Lindy moved all agent traffic from Anthropic to DeepSeek v4. Its CEO claims "millions" saved with performance up. The percentages are not given. https://thenewstack.io/lindy-deepseek-anthropic-switch/
- Routing claims of 82-95% savings are single-deployment blog posts (UNVERIFIED). https://dev.to/luke_veltrix/2day-ai-how-a-four-tier-model-hierarchy-reduced-agent-operating-costs-95-without-quality-loss-lhk
- Counterpoint: Braintrust argues cheaper models often just move cost into retries and human cleanup. https://www.braintrust.dev/evals/test-agent-cost-efficiency
- Splunk recommends replaying a sample of frontier-model steps on a cheaper model and comparing acceptance rate, retry rate and cost. https://www.splunk.com/en_us/blog/artificial-intelligence/reduce-agent-cost-by-model-routing.html

**How teams test upgrades today (workarounds)**
- Golden datasets drawn from production, pinned model versions, canary at about 1%, prompts kept outside code for rollback. https://www.arthur.ai/column/model-deprecation-version-drift-agents and https://my-slops.github.io/Blog/posts/2026/04/canary-gates-for-llm-model-upgrades
- Shadow traffic. Arize notes agents that act are dangerous in shadow mode, because a shadow run can issue the refund or send the email. https://arize.com/glossary/shadow-testing-llms-agents/. See also https://tianpan.co/blog/2026/04/19/shadow-traffic-ai-systems-production-replay
- OpenRouter publishes regression-testing and per-model migration guides, e.g. https://openrouter.ai/docs/guides/evaluate-and-optimize/model-migrations/claude-4-7
- VCR-style OSS libraries (see section 2).

## 2. Existing solutions, funding, pricing, gaps

| Player | Facts and URL | Gap vs. H7 |
|---|---|---|
| **Raindrop Simulations (DIRECT COMPETITOR)** | Series A led by CRV, 2026-09-17, total funding $50M. The Series A size is disputed ($35M vs $22.6M). Customers named: Vercel, Framer, Clay, plus unnamed Fortune 100 firms. Simulations replays production traffic and existing tests against a proposed agent change and runs anomaly detection. https://thenextweb.com/news/raindrop-series-a-50m-crv-agent-failures-simulations. A later report says public beta: "rebuilds production environment... test prompt edits, model swaps, new tools", with multiple runs for variance, and stateful synthetic copies of the services (https://thenewstack.io/?p=22842885; https://runtimewire.com/article/raindrop-raises-35m-series-a-launches-agent-simulations). I could not read either article body, so details are secondhand. | Occupies about 80% of the proposed product. Pricing is unknown to me. |
| Patronus AI | $50M Series B, 2026-06-25, about $70M total. Digital World Models: simulated websites and enterprise software, currently software engineering and finance. https://techcrunch.com/2026/06/25/patronus-ai-lands-50m-to-build-digital-worlds-that-stress-test-ai-agents/ | Targets lab and enterprise training/eval worlds, not replay of a customer's own traces. |
| Plurai | $13M seed led by Team8, announced 2026-11-11. "Digital twin" of tools, KBs and policies for pre-launch simulation. Free tier. No named customers. https://dealroom.co/news/172033-plurai-raises-13m-seed-to-stress-test-ai-agents-before-launch/ | Synthetic twin from specs, not from traces. |
| Datadog Agent Observability | One-click import of a production trace into a playground, replayed with alternative prompts/providers. Production-trace datasets. Online experiments that compare agent versions on live traffic (InfoQ, 2026-11). https://www.datadoghq.com/blog/llm-experiments.md and https://infoq.com/news/2026/11/datadog-ai-agent-observability | Huge distribution. The extent of tool-response replay is unclear. |
| LangSmith | Backtesting runs a new agent version on sampled production inputs and compares to a baseline. The candidate appears to run tools live, so results vary and side effects are not handled. https://docs.langchain.com/langsmith/run-backtests-new-agent. Pricing: Plus is $39 per seat. https://www.langchain.com/pricing-langsmith | Live tools, not simulated replay. This is the exact gap H7 targets. |
| LangGraph time travel | Replay re-executes nodes (LLM and API calls re-run). Fork supported. https://docs.langchain.com/oss/python/langgraph/use-time-travel | Debugging only. |
| Braintrust | $80M Series B at $800M post-money, 2026-02-17 (ICONIQ). https://siliconangle.com/2026/02/17/braintrust-lands-80m-series-b-funding-round-become-observability-layer-ai. Pricing: Starter $0, Pro $249/month, Enterprise custom. https://www.braintrust.dev/docs/plans-and-limits | Generic eval and observability. Per its own writing it is skeptical that model swaps save money. |
| Arize | $70M Series C in Feb 2025. A Dynatrace acquisition of Arize ($915M) is reported but UNVERIFIED and the dates conflict. https://arize.com/blog/arize-ai-raises-70m-series-c-to-build-the-gold-standard-for-ai-evaluation-observability. Shadow testing is documented. | |
| Langfuse | Acquired by ClickHouse, 2026-01-16, as ClickHouse raised $400M at $15B. https://langfuse.com/blog/announcing-acquisition | |
| Promptfoo | OpenAI announced the acquisition 2026-03-09. Last valued at $86M. https://openai.com/index/openai-to-acquire-promptfoo/ | Now the official migration path for OpenAI Evals users. |
| Humanloop | Founders and team acqui-hired by Anthropic in Aug 2025. Anthropic said it did not acquire the IP. Platform went offline 2025-09-08. https://techcrunch.com/2025/08/13/anthropic-nabs-humanloop-team-as-competition-for-enterprise-ai-talent-heats-up | |
| Statsig | Acquired by OpenAI for $1.1B (announced 2025-09-02). https://techcrunch.com/2025/09/02/openai-acquires-product-testing-startup-statsig-and-shakes-up-its-leadership-team/ | |
| LaunchDarkly AI Configs (now "AgentControl") | Guarded rollouts for AI Configs (July 2025): progressive traffic shift and auto-rollback. Experiments for model and prompt variants. https://launchdarkly.com/changelog/guarded-rollouts-for-ai-configs/ | Covers the canary/rollback hook. Live traffic only, with no pre-release replay. |
| HoneyHive | $7.4M seed total (Apr 2025). https://www.honeyhive.ai/blog/honeyhive-raises-7-4m | |
| Portkey | $15M Series A, Feb 2026. The acquirer after May 2026 is a conflict (Palo Alto Networks vs Mintlify). https://yourstory.com/2026/02/ai-application-infra-startup-portkey-raises-series-a-round-elevation-capital | Gateway. |
| Vellum | $20M Series A in July 2025 (https://builtin.com/articles/vellum-raises-20m-series-a-202050714). Its 2026 repositioning is confused across sources. | |
| Martian / Not Diamond | Martian $9M seed (https://www.maginative.com/article/martian-emerges-from-stealth-with-9m-seed-funding-to-bring-model-router-tech-to-enterprises). Not Diamond reportedly about $2.3M, UNVERIFIED. | Routers: they pick a model per request but do not validate multi-step trajectories. |
| NVIDIA Dynamo Agent Trace Replay | Replays serving workload only. Its own docs say a changed model response that selects a different tool needs a fresh live run. https://docs.nvidia.com/dynamo/agents/agent-simulation | Confirms the divergence problem. |
| VCR-style OSS | llmvcr, evalcraft, cendor-cassette, reel-vcr, coding-agent-vcr. Mostly young and pre-1.0. https://pypi.org/project/evalcraft/0.5.0/ and https://pypi.org/project/cendor-cassette/1.1.0/ | They replay the same call sequence. They do not handle a different call. |

Market context: one report says AI-agent evaluation and observability firms raised $272M through Sept 2026 versus $166M a year earlier. https://agentmarketcap.ai/blog/2026/04/10/ai-agent-eval-infrastructure-market-2026 (single source).

**Gap that remains.** The unclaimed corner is a trace-derived deterministic tool simulator with explicit divergence handling and a go/no-go gate that works with no live tool access. The academic work below says this is hard but feasible. Raindrop is closest and is already funded.

## 3. Research mechanisms (arXiv IDs checked against the arXiv API: all IDs start with 26)

Validated via https://export.arxiv.org/api/query?id_list=...

- **2606.05558** (published 2026-06-04): Autoregressive Diffusion World Models for Off-Policy Evaluation of LLM Agents. OPE of a new agent from pre-collected trajectories. https://arxiv.org/abs/2606.05558
- **2605.29500** (2026-05-28): Quotient DAGs for Off-Policy Evaluation. Reduces importance-sampling variance. https://arxiv.org/abs/2605.29500
- **2609.36264** (2026-09-28): OTROPE, robust OPE for LLMs under distribution shift.
- **2602.19218** (2026-02-22): Gecko, a simulation environment with stateful feedback for refining agent tool calls.
- **2604.10866** (2026-04-13): OccuBench. LLM "language environment simulators" for tool responses and fault injection. The abstract reports 85.7% pairwise ranking agreement (from the search summary, not verified in the abstract text I read).
- **2605.07247** (2026-05-08): EnvSimBench. Benchmark of how reliably LLMs simulate environment feedback. Failure modes: hallucination, state drift.
- **2607.16900** (2026-07-18): Simulate to Generalize. LLM world models for stateful API supervision.
- **2602.16246** (2026-02-18): Proxy State-Based Evaluation for multi-turn tool-calling agents, using LLM tool simulators.
- **2601.20090**: counterfactual generation for LLM-based control. Tangential.
- **2603.03111** (2026-03-03): Evaluating Performance Drift from Model Switching in Multi-Turn LLM Systems.
- **2610.19712** (2026-10-14): New Model, Old Habits. Behavior transfer under model swapping in multi-session agents.
- **2611.10628** (2026-11-07): Identity-preserving LLM agents under model transition.
- **2604.27789** (2026-04-30): Test Before You Deploy, on governing updates in the LLM supply chain. Format-compliance regressions.
- **2605.23459** (2026-05-22): AI Assurance. Argues model migration should be a first-class release event.
- **2610.09820** (2026-10-07): Impact of backbone evolution on LLM relevance assessments (regression defined as old correct, new wrong).
- **TwinCheck** (title found in the arXiv API; ID not retrieved): evidence-grounded negative-twin verification for stateful tool agents. https://neurips.cc/virtual/2026/168188

Not found on arXiv (title search returned nothing). These are NeurIPS/ICML 2026 virtual pages only:
- **RECAST**, https://neurips.cc/virtual/2026/165736. Turns a static trajectory into a queryable simulator. Reported: 2,103 simulators reconstructed, 96.3% of held-out tool calls answered correctly versus 0% for an LLM mock, 95.6% of trajectories converted versus 11.37% for hand-built simulators, 5 ms per call with zero LLM tokens. This is the closest published match to the H7 core (deterministic simulator from traces). Its abstract does not state limitations.
- **ARC-DR** ("Counterfactual Evaluation of Agents in Non-Resettable Environments"), https://neurips.cc/virtual/2026/168256. Re-runs the candidate live up to its first irreversible action, intercepts it, and corrects the remainder from logs. Across 24 variants it reports rank correlation 0.83 (95% CI [0.64, 0.92]). The authors call this optimistic because hyperparameters were tuned on the same variants. A static allowlist missed 14 of 20 implicit commits (irreversible actions) under adversarial probing. The authors list classifying side effects inside dynamically generated tool calls as open.

Takeaways for H7:
1. A trace-derived simulator is technically supported. RECAST shows high fidelity on held-out calls.
2. Ranking candidates by replay is imperfect (rho about 0.83 with wide CI) and gets worse when the new model's behavior diverges from the logged policy.
3. Logs-only OPE is impractical under large policy shifts (Causal Judge Evaluation, https://arxiv.org/html/2512.11150v3). That paper is 2025, so outside the 2026 filter, and I read it only through a search summary. A migration to a very different model is exactly that case.
4. Open problems that become product risk: side-effect classification and divergence handling.

## 4. Buyer, budget, evidence of payment

- Likely owner: the AI platform or ML engineering lead, or the team lead of an agent product. The VB Pulse swap data shows the work falls on engineering teams (weeks of effort). Source in section 1.
- Reference price points: Braintrust Pro $249/month and LangSmith Plus $39 per seat per month (URLs in section 2). A $500-2,000/month ask sits above Braintrust Pro and well above LangSmith. It would need to replace headcount-weeks, not tool seats.
- Evidence teams pay for pre-release agent testing:
  - Raindrop raised $50M total and counts Vercel, Framer, Clay and Fortune 100 firms as customers.
  - Patronus raised $50M, and its customers reportedly include frontier labs (the 15x revenue growth claim is UNVERIFIED).
  - Plurai raised a $13M seed.
  - Coval raised a $28M Series A for voice-agent testing. https://thenextweb.com/news/coval-28m-series-a-voice-ai-testing
  - Braintrust is valued at $800M.
  - These show investor appetite. They do not show willingness to pay from small teams. I found no public per-customer pricing for any replay product.
- Number of buyers: not measured. The VB data suggests that about 62% of enterprise AI teams swapped a model in 12 months (n=109, so rough). The total number of teams with stateful, tool-using production agents who would pay $500+/month is unknown. I did not find a credible count.
- Counter-evidence: teams already do canary + golden set + pinned versions, and several vendors give those away. OpenAI's own Evals was shut down, which suggests labs treat eval tooling as non-core, and that OpenAI chose to acquire Promptfoo rather than maintain Evals.

## 5. Absorption risk

- Labs: Anthropic ships a `/claude-api migrate` skill and a prompt improver, plus per-model migration guides. https://platform.claude.com/docs/en/about-claude/models/migration-guide.md and https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompt-improver. These handle code/API changes, not behavioral validation. OpenAI bought Promptfoo (evals and red-teaming) and Statsig (experimentation) and is folding both into its agent platform. Anthropic took the Humanloop team. Labs are therefore well positioned to add replay for their own models only, which leaves a cross-vendor neutrality argument.
- Eval and observability vendors: Datadog already offers trace-to-playground replay and online experiments on live traffic, LangSmith has backtesting, Arize documents shadow testing, and LaunchDarkly has guarded rollouts with auto-rollback. All of them could add tool-response mocking from recorded traces with modest engineering. Raindrop is already doing so.
- Does value rise with model progress? Yes on frequency: faster cadence means more migrations, and the VB data shows migration pain is common. But better models may also cut regressions per swap, and labs may reduce breaking changes. The structural problem is that the same acceleration also funds the incumbents.

## 6. 30-day MVP, first-customer path, why it fails

**MVP (two engineers, 30 days, no training)**
- Week 1: an OpenTelemetry/OpenInference (or LangSmith/Langfuse export) trace ingester that captures messages, tool calls and tool results. An SDK wrapper for the OpenAI and Anthropic clients.
- Week 2: the simulator. Key tool calls by (tool name, normalized arguments). Serve recorded results on an exact or fuzzy match. On a miss, apply a divergence policy: (a) fail the step and flag it, (b) fall back to nearest-neighbor result with a confidence mark, or (c) LLM-synthesized response flagged as synthetic. Never execute side-effecting tools live.
- Week 3: replay runner for candidate model, prompt or harness. Compare final state, tool-call set, outcome (judge plus rule checks), cost and latency over N runs for variance. Output a diff report and a go/no-go with a threshold.
- Week 4: CI hook (GitHub Action), a LaunchDarkly or flag-based canary/rollback webhook, and a design-partner run on real traces.
- Risks that must be shown, not hidden: the report must expose a divergence rate and coverage. RECAST-style fidelity is not obtainable in 30 days. Expect to ship an exact/fuzzy-match replayer, and be honest that it covers only the portion of the new model's behavior that stays on the recorded path.

**First-customer path**
- Target teams in the VB "swappers" group and teams with a hard deadline: users of OpenAI GPT-5/o3 snapshots shutting down 2026-12-11, and Claude 4.x/4.5 teams moving to the next Opus/Sonnet. Outreach angle: "migrate by the deadline with a regression report in a day".
- Offer a fixed-fee paid migration audit ($1-3k per migration) rather than a subscription. This tests willingness to pay and builds a trace library.
- Channels: agent-framework Discords, LangChain/LlamaIndex communities, HN/Show HN, LinkedIn DMs to AI platform leads at Series A-C agent companies. India-based founders can sell remotely to US/EU teams, but they face trust and data-access friction because raw production traces contain PII.

**Strongest reasons it fails**
1. A funded direct competitor (Raindrop, $50M total, named customers) already ships replay of production traffic with simulated services and model-swap testing.
2. Distribution: Datadog, LangSmith, Arize and Braintrust already hold the traces. A standalone tool needs customers to export sensitive traces.
3. Fidelity: replay stops being valid exactly when the new model behaves differently, which is the case being tested. ARC-DR's rank correlation was 0.83 with a wide confidence interval, and its allowlist missed 14 of 20 implicit irreversible actions under adversarial probing. A wrong go/no-go is worse than no tool.
4. Buyer is episodic. A migration happens a few times a year per team, so recurring revenue is weak unless bundled with ongoing monitoring.
5. Labs give away migration help (skills, guides, prompt improver) and may add first-party evaluation. Cost-saving downgrades also need quality evals, which the incumbents already sell.
6. Cheap substitutes: golden sets plus canary plus pinned versions cover most of the need for most teams.

## Scorecard (0-100)

| Criterion | Max | Score | Justification |
|---|---|---|---|
| Pain | 15 | 12 | VB Pulse shows 59% of swappers reworked or reverted (n=109). Frequent breakages and hard shutdown dates. Bain's 77% is cost pain in general, not migration. |
| Willingness to pay | 15 | 8 | Investors fund the category, but I found no price evidence for a replay product, and the incumbents bundle it. |
| Technical feasibility of core idea | 10 | 6 | RECAST shows the simulator is possible. Divergence and side effects are unsolved (ARC-DR). |
| Market size | 10 | 6 | Many teams swap models, but few have stateful tool-using agents big enough to pay $500+/month. Not measured. |
| Whitespace | 10 | 3 | Raindrop, Patronus, Plurai, Datadog and LangSmith overlap heavily. |
| Timing | 10 | 7 | Faster cadence and deadlines (Dec 11, Nov 30) help. Competitors already launched in Sept-Nov 2026. |
| 30-day feasibility | 10 | 6 | An exact-match replayer is doable. Credible divergence handling and a trusted verdict are not. |
| Moat | 10 | 3 | Trace-derived simulators can be rebuilt by any platform. Data moat only if customers share traces. |
| CAC | 5 | 2 | Crowded, sensitive-data sale to technical buyers. |
| VC-scale | 5 | 2 | Likely a feature of observability platforms. |
| **Total** | **100** | **55** | |

## Verdict: MERGE

Fold the trace-replay core into a broader product rather than lead with it. The wedge that survives is narrow: a fixed-price "deadline migration audit" for teams on deprecated snapshots, or a replay safety gate for side-effecting tool calls that other platforms cannot do safely. I would pursue the standalone product only if a design partner pays a non-trivial fee in the first 30 days and the partner's traces show a divergence rate low enough for replay to be meaningful.

## Unverified or conflicting items to recheck
- Anthropic retirement dates for Sonnet 4.5, Opus 4.5, Haiku 4.5 (the third-party dates conflict with the official page).
- Gemini 2.5 retirement dates (Gemini API vs Vertex).
- Arize/Dynatrace acquisition and Series D. Portkey acquirer. Not Diamond funding.
- The Raindrop Series A size ($22.6M vs $35M) and pricing. I could not read the TNW/New Stack bodies fully.
- Patronus 15x revenue claim.
- Search-summary claims about Opus 4.7 breaking changes came mostly from DEV posts. I could not fetch aiweekly.co (403).
