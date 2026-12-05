# R2-A5: Mechanism-combination product hypotheses (2026 research)

Date: 2026-12-05. Method: read `01_research_papers.csv` (244 rows) and `raw/deep_read_effects.md`, then ran about 20 arXiv API queries and 3 id_list verification batches. Every arXiv ID below was re-checked against the arXiv API (title and abstract returned, all IDs begin with 26). Competitor evidence comes from WebSearch. The shared web-search budget ran out part-way through. Hypotheses H2 and H6-H10 therefore have fewer than the requested 3 competitor searches. These gaps are marked **[SEARCH-GAP]**. No claim from those hypotheses should be treated as a completed competitor sweep.

Labels: **[V]** = abstract read via API. **[W]** = web result, vendor or blog claim, unverified. **[A]** = my analysis or assumption.

## 0. Cross-cutting findings

1. **Common substrate.** Most hypotheses need one engine: capture production traces at the model and tool boundary, then run a divergence-aware replay. Chronicle (2609.20625 [V]) shows the cut-point idea. The recorded boundaries are served from the record, and the complementary subset runs live with new code. The open problem is what happens when a new model, prompt or router takes a different path from the recording. NVIDIA's own replay docs say a changed tool choice means you must capture a new live run, not rely on static replay ([NVIDIA Dynamo agent trace replay](https://docs.nvidia.com/dynamo/user-guides/agents/agent-simulation) [W]). Replay-fidelity work (2611.11216 [V]) finds hidden state and RNG make replays admissible in only 42 of 71 cases until RNG is reset, and 68 of 71 after. The sellable product is therefore the **divergence-aware replay engine**, with an explicit "coverage" number for how much of a replay was on-record and how much was simulated. Nobody sells that.
2. **Tension with the "world model of APIs" idea.** The Agent-Editing World Model paper (2609.28416 [V]) argues that reconstructing high-entropy, execution-dependent tool responses offers limited value when real feedback is available. So the simulator should be record-first (keyed, canonicalised, stateful fixtures built from traces). Generative simulation should fill gaps only, and every simulated step must be flagged as lower confidence. Pure LLM-simulated tools should not be the core.
3. **The research baseline is crowded in the obvious places.** Direct research competitors are Chronicle, AgentAssay (2603.02601 [V]: SPRT verdicts, trace-first zero-cost testing), the item-level migration study (2608.17719 [V]), the Bayesian migration framework (2604.27082 [V]) and the Reasoning Provenance "Mock" mode (2603.21692 [V]). OSS record/replay also exists: agentape, agent-vcr, agentrr, pytest-agentcontract, evalcraft, Stepfork ([search result list](https://pypi.org/project/pytest-agentcontract) [W]). A plain "VCR for agents" is therefore not a company. The whitespace is in the combinations below.
4. **Nothing here clears a build bar above about 70.** Scores are my judgment, and no candidate is a clean win. See the ranking in section 12.

## 1. H1: Divergence-aware Upgrade Gate ("trace-to-simulator")

**(1) Product.** A CI gate that replays a customer's recorded production agent traces on a candidate model or prompt, serving recorded tool responses where the new run matches and falling back to flagged, stateful simulated responses where it diverges, and returns per-trace-cluster regression verdicts with a replay-coverage figure and a dollar delta.

**(2) Mechanisms.**
- Cut-point replay, Chronicle **2609.20625**: record at non-deterministic boundaries and run a chosen subset live with new code. It supplies the replay core and the envelope format.
- Trace-first statistical verdicts, AgentAssay **2603.02601**: PASS/FAIL/INCONCLUSIVE via SPRT and behavioural fingerprints. It supplies the gate logic and the cost control.
- Item-level migration regression, **2608.17719**: aggregate gains of up to 7.3 points hide up to 8.3% of items that reliably regress. It supplies the product's key claim, per-cluster regressions rather than a single aggregate score.
- Replay fidelity, **2611.11216**: RNG and hidden-state reset. It supplies fidelity checks and a "replay certificate". The 2611.05650 [V] reporting standard asks for the same thing.
- Trace-derived deterministic fixtures: **2608.02680** TraceCompiler recovers producer-consumer dependencies with 0.928 precision and 0.943 recall on 15,775 def-use edges. It lets us build value-binding rules so recorded responses can be re-keyed when argument values change.
- Caution: 2609.28416. Generative tool simulation has limited value, so it is used only to fill gaps.

**(3) Buyer and pain.** Head of AI or platform engineering at a company running a production agent on a hosted LLM, with a support, ops or finance workflow. Vendors deprecate model versions every few months, and every migration needs a regression pass. Today that is 1-3 engineer-weeks per migration, I assume $10-30k in fully loaded cost [A]. Silent regressions have an unbounded downside, such as wrong refunds or wrong ticket routing. The "aggregate hides item regressions" result [V] supports the pain. The dollar figures are my assumptions, not sourced.

**(4) Competitor/OSS searches (3).**
- Replay of production traces on a new model: Chronicle, the Reasoning Provenance paper, NVIDIA Dynamo trace replay (serving benchmark only), Stepfork on the [HF forum](https://discuss.huggingface.co/t/how-do-you-reproduce-llm-agent-failures-i-built-an-open-source-python-tool-for-offline-replay-and-pytest-testing/190525).
- OSS VCR tools: [agentape](https://github.com/matsurih/agentape), [agrepl](https://github.com/Taiwrash/agrepl), [evalcraft](https://github.com/beyhangl/evalcraft), [pytest-agentcontract](https://pypi.org/project/pytest-agentcontract), [agent-vcr](https://pypi.org/project/localab-vcr/), [agentrr](https://pypi.org/project/agentrr/0.1.0a1/).
- Eval and observability platforms: [Braintrust vs LangSmith vs Arize comparison](https://www.zenml.io/blog/langsmith-vs-braintrust). They offer dataset experiments, playgrounds and some replay. They do not offer tool-state-aware divergence handling [W]. The vendors' own marketing is the only source I found, so this is unverified.

**(5) Absorption risk.** HIGH for the replay-with-model-swap basics. LangSmith, Braintrust and Arize will ship "replay trace on model X". LOW to MEDIUM for the divergence-aware, stateful-fixture, coverage-certified version. Model labs will not do cross-vendor gating. Prior rejection T14 (TDAD agent CI) said eval vendors are consolidating, and this overlaps with it [A].

**(6) Gets more valuable as models improve?** Yes. More model releases mean more migrations, and per-item regression is a real phenomenon [V]. Moderate positive.

**(7) 30-day MVP.**
- Week 1: an OpenTelemetry or proxy trace ingester (OpenAI/Anthropic-compatible) that captures request, response and tool I/O, with a canonical hash of arguments.
- Week 2: a replay runner. It serves recorded tool responses keyed by canonical call. Misses are classified as "unseen call", and the report lists them without simulating.
- Week 3: statistical verdicts per trace cluster (SPRT or a bootstrap), a coverage score, and a report that shows cost per task.
- Week 4: GitHub Action and one design-partner migration. Simulated gap-filling is a later phase.
- Day-30 deliverable: "your Sonnet-to-X migration, 412 traces, 71% on-record coverage, 6 clusters regress, $/task -34%".

**(8) Score 65/100.** Pain 11/15, WTP 10/15, Tech 7/10, Market 7/10, Whitespace 5/10, Timing 8/10, Feasibility 6/10, Moat 5/10, CAC 3/5, VC 3/5. Main risks: episodic usage, since migrations are not monthly; and heavy overlap with the eval vendors.

## 2. H2: Downshift Compiler ("port this agent to a cheaper or newer model")

**(1) Product.** Takes production traces, derives behavioural tests from them, then iteratively recompiles prompts and tool descriptions for a target (cheaper or newer) model until the trace-derived tests pass, and ships the patch with a replay-verified regression report.

**(2) Mechanisms.**
- TDAD compile loop, **2603.08806**: PromptSmith refines prompts until visible tests pass. Hidden tests and mutation scores measure generalisation. $2-3 per spec version. Code is Apache-2.0 [from deep_read]. It supplies the optimiser loop with anti-overfitting checks.
- Trace-mined tests: AgenTest **2610.28116** mines business rules into Given-When-Then specs, but from prompts and tool definitions, not from traces [V]. Trace evidence has to come from our side. TraceCompiler **2608.02680** gives the dependency evidence.
- Compile deterministic structure into small-model harnesses, SGDe **2604.17450**: a teacher compiles DAGs, prompts and code for a small model [V]. It supplies the downshift technique.
- Replay gate and statistics, H1 mechanisms (2609.20625, 2603.02601).
- Agent architecture cost-success data, **2611.12953**: used for target selection [A, abstract skimmed only].

**(3) Buyer and pain.** Same team as H1, with an extra lever. The cost story is "move step X from a frontier model to a model 5-25x cheaper". The Planner-as-Router paper (2609.32917 [V]) cites a 25x price gap and a 44% cost cut for 2.9 points of accuracy. Also relevant: engineering time on prompt rework at each migration.

**(4) Competitor searches [SEARCH-GAP: 1 dedicated search plus H1 evidence].**
- [MLflow prompt rewrite (GEPA-based, experimental)](https://mlflow.org/docs/latest/genai/prompt-registry/rewrite-prompts/) and [DSPy GEPA](https://dspy.ai/getting-started/gepa-optimization/). Both are free OSS and aimed at exactly this task [W]. Treat whitespace as thin.
- Not searched: OpenAI prompt optimizer and Anthropic prompt improver, which I expect to exist for migration. Verify.
- H1 replay competitors also apply.

**(5) Absorption.** HIGH from labs for single-vendor migrations, because they own the prompt tools. LOWER for cross-vendor migration where the lab has no incentive. OSS GEPA also lowers pricing power.

**(6) More valuable as models improve?** Yes, up to the point where models become robust enough to need no prompt porting. More models and more price tiers means more porting demand. Moderate.

**(7) 30-day MVP.**
- Week 1: reuse H1 ingestion.
- Week 2: a test synthesiser that turns clustered traces into assertions (tool-order, argument-schema, final-answer rubric), using TDAD's visible and hidden split.
- Week 3: a GEPA or TDAD-style loop against the target model.
- Week 4: a report with before and after cost per task, plus hidden-set pass rate.
- Pricing: per-migration fee, $1-3k, which is lumpy.

**(8) Score 64/100.** Pain 10, WTP 10, Tech 7, Market 7, Whitespace 5, Timing 8, Feasibility 6, Moat 5, CAC 3, VC 3.

## 3. H3: Counterfactual Router (trace-replay-verified, cache-aware step routing)

**(1) Product.** Takes a week of a customer's agent traces and returns a per-step routing policy, tested by replay on candidate cheaper models, with a verified dollar saving, a quality-loss confidence bound, and the prompt-cache switching penalty included in the cost model.

**(2) Mechanisms.**
- Step-level routing, AgentRouter **2609.22951**: per-step classifier, 72% cost reduction with 97.3% quality retained, on the authors' own benchmark [V, self-reported].
- Plan-time routing, Planner-as-Router **2609.32917**: cost cut of 44% against all-frontier for 2.9 points of accuracy [V].
- History-aware multi-turn routing: MTRouter **2604.23530** [V]; **2610.19292** shows that history helps and that changing models sacrifices prompt-cache reuse [V].
- Switch penalty, ShadowPrefill **2611.13176**: prefix hit rate falls from 80-89% to 44-65% after a model switch, and switch calls take 1.5-3.2x as long [V]. It supplies the cost-model term nobody includes.
- Routing benchmark validity, TwinRouterBench **2605.18859** [V by search listing]: isolated one-shot routing evaluations miss later-step damage.
- Replay core, H1 (2609.20625), to measure damage to downstream steps.
- Escalation signal: "Ask Your Advisor" **2610.13870** [V] for executor-advisor consults.
- Verification portfolios: **2609.10969** VP-CONTROL, for verifier cost [V].

**(3) Buyer and pain.** Teams with $10k-$200k per month of agent inference, such as support, coding and research agents. Dollar consequence: if 40-70% of steps are routable, savings are $4k-140k per month [A]. The Splunk guide describes "replay a sample on a cheaper model, move a step only when cost per accepted task drops" [W]. Pricing model: a share of verified savings, or a flat $1-2k per month. A report-first entry ("send traces, get a savings report") makes the first sale easy.

**(4) Competitor searches (3).**
- [Not Diamond, Martian, OpenRouter auto](https://www.notdiamond.ai/pricing). Not Diamond trains custom routers on customer evals [W]. Their units are requests, not traces with downstream-step damage.
- [RouteLLM](https://github.com/lm-sys/RouteLLM) is OSS, per-request, with no cache awareness [W].
- [Splunk](https://www.splunk.com/en_us/blog/artificial-intelligence/reduce-agent-cost-by-model-routing.html) and [trace-based routing posts](https://dev.to/_862f933aa9477a9d2d/cutting-agent-costs-with-trace-based-model-routing-nb8) show the idea is known [W]. [Agentic Routing: The Harness-Native Data Flywheel (2607.11399)](https://huggingface.co/papers/2607.11399.md) is research on exactly this flywheel.

**(5) Absorption.** MEDIUM. A lab gateway cannot route across competitors. Incumbent gateways (Portkey, LiteLLM, Cloudflare) can add "trace-based routing recommendations". The prior FinOps rejection (T11) applies here: limits are bundled and vendors are consolidating. The defence is that this is a verified-savings analysis and not a limit or budget tool.

**(6) More valuable as models improve?** Yes, since model count and price dispersion keep growing. Counter-risk: if tiny models become uniformly good, routing gaps narrow. Net positive.

**(7) 30-day MVP.**
- Week 1: reuse H1 ingestion.
- Week 2: offline step classification features (the five features from AgentRouter, rebuilt by us, no training of foundation models).
- Week 3: replay-based evaluation of "downgrade step class X" on candidate models with the cache-switch cost model, using pre-switch and post-switch prefix lengths from traces.
- Week 4: policy export (LiteLLM or gateway config) and a savings report.
- Day-30 deliverable: "$X per month saved at ≤1.5 point loss, 95% CI".

**(8) Score 68/100.** Pain 12, WTP 11, Tech 7, Market 8, Whitespace 5, Timing 8, Feasibility 7, Moat 4, CAC 3, VC 3. Highest-scoring idea mainly because the report-first sale fits remote outreach and the dollar value is directly measurable.

## 4. H4: Crystallizer (trace-to-deterministic-workflow compiler with monitored fallback)

**(1) Product.** Finds repeated agent runs in production traces, compiles the stable subgraph into a deterministic workflow with typed argument bindings, runs it without the LLM, and monitors it with trace-derived contracts. On a violation it falls back to the full agent, and it demotes workflows that regress.

**(2) Mechanisms.**
- Trace-to-workflow compile, TraceCompiler **2608.02680** [V]: hard edges only with evidence tuples, bindings classified as constants, user inputs, copied outputs, transforms or residual LLM decisions.
- Record and deterministic replay, LOOP Skill Engine **2605.14237** [V]: self-reported 99% success and 99% token reduction on periodic tasks (authors' claim).
- Promotion and demotion lifecycle, Progressive Crystallization **2607.07052** [V]: production AIOps, deterministic share 0% to 45% over eight months, per-incident agent cost down by more than 70% while incident volume doubled.
- Compiled AI **2604.05150** [V]: generate code once, execute deterministically.
- Contract monitors for the guard: AgentLTL **2607.02599** [V] and Symbolic Temporal Supervision **2609.18128** [V by search listing].
- Skill mining caveat: **2610.05777** [V]: usefulness of mined skills depends on the enterprise domain and on whether success labels exist.
- Speculation barrier knowledge (TomasuLLM 2609.38201 [V]): non-idempotent network sends are barriers. This tells the compiler which steps cannot be re-run on fallback.

**(3) Buyer and pain.** Operations and back-office teams running high-volume repeated agent tasks (ticket triage, reconciliation, KYC document handling, AIOps). Pain: per-run LLM cost, latency, run-to-run variance and audit difficulty. Evidence: 70%+ cost reduction at one AIOps deployment [V, single case]. Dollar value: at 100k runs per month and about $0.10 per run, that is about $10k per month and 60-90% of it is saveable [A].

**(4) Competitor searches (3).**
- [Stagehand caching and auto-heal](https://docs.stagehand.dev/v3/best-practices/deterministic-agent) (browser agents only) [W]. [Skyvern's explore/replay split via YC launch](https://www.ycombinator.com/launches/Odo-skyvern-asking-ai-to-build-scrapers-should-be-easy-right): 2.7x cheaper per run, vendor-reported [W].
- General search on compiled workflows, including [Tom Tunguz on hybrid state-machine agents](https://tomtunguz.com/hybrid-state-machine-agents/index.md) and [Compiled AI 2604.05150](https://arxiv.org/pdf/2604.05150): the pattern is widely discussed [W].
- [UiPath hybrid automation](https://diginomica.com/uipath-explains-hybrid-automation-architecture-why-agents-need-workflows-not-other-way-around.md): the incumbent says agents need workflows. No evidence UiPath auto-converts runs into workflows [W].

**(5) Absorption.** MEDIUM. Browserbase and Skyvern own the browser slice. UiPath and ServiceNow could add run-to-workflow conversion. Labs could ship "agent skills" with cached plans. Open slice: API and tool-call workflows (non-browser), cross-framework, with a demotion-on-regression guard.

**(6) More valuable as models improve?** Mixed. Cheaper tokens reduce the cost saving. Higher reliability and audit demand grows, and better models propose better compiled flows. Neutral to slightly positive. This is the weakest point against the "must improve with models" criterion.

**(7) 30-day MVP.**
- Week 1: ingest OpenTelemetry-style tool-call traces and cluster by intent.
- Week 2: dependency-edge extraction using TraceCompiler's unique-attribution rule (our reimplementation), bindings classifier, and a generated Python or YAML workflow.
- Week 3: shadow mode only. Run the workflow beside the agent and diff outputs and effects, with no production authority.
- Week 4: promote one workflow behind a feature flag, with a fallback hook.
- Safety: only compile read-only or idempotent steps first.

**(8) Score 66/100.** Pain 11, WTP 11, Tech 8, Market 7, Whitespace 5, Timing 8, Feasibility 6, Moat 4, CAC 3, VC 3. Market and Moat are held down by the cheaper-tokens tension in (6).

## 5. H5: Spec Mining for Agents ("Daikon for agent traces")

**(1) Product.** Mines candidate behavioural invariants and temporal rules from a customer's production traces (such as "refund is never issued before order lookup"), shows them for human accept or reject, then turns accepted rules into CI tests and runtime monitors.

**(2) Mechanisms.**
- Temporal trace verification, AgentLTL **2607.02599** [V]: measures, enforces and trains procedural compliance. It supplies the rule language and trace checker.
- First-order temporal enforcement, **2610.04611** [V] and Symbolic Temporal Supervision **2609.18128**: enforcement semantics.
- Dependency evidence, TraceCompiler **2608.02680**: evidence-tuple discipline, with ambiguous relations marked "suspected".
- Business-rule mining and Given-When-Then, AgenTest **2610.28116** [V]: mines from prompts, tool definitions and domain knowledge. Mining from observed behaviour is the open step.
- Test-driven agent definition, TDAD **2603.08806**: the visible-hidden test split to validate mined rules.
- Monitor coverage limit: **2608.01388** "Why Formal Monitors Fail" [from local DB, not re-verified via API]. Maat v2 retracted its v1 headline gains and 37% of governed halts were false alarms [from the local deep read]. Both support a human-review step and shadow mode first.
- Counterexample generation to prune invalid mined invariants (the ICST 2026 Daikon follow-up cited by the search; [W], not an arXiv ID).

**(3) Buyer and pain.** Teams that cannot write specs for agents they already run. Pain: the eval vendors need hand-made datasets or scorers. A regulated customer (fintech, insurance) needs documented behavioural rules. Dollar consequence: policy violations (wrong refunds, skipped KYC steps) and audit prep time. WTP is moderate and compliance-driven. EU AI Act timelines have slipped (per the local thesis notes), so urgency is weaker.

**(4) Competitor searches (3).**
- [Spec-mining search](https://arxiv.org/pdf/2610.28116): AgentPex, AgenTest, Spec-Driven PBT, Daikon follow-ups. None mine from agent traces [W]. This is the main whitespace claim, and my search only confirms the absence of an obvious hit. It is not proof.
- [Agent-C](https://arxiv.org/abs/2512.23738v1) (temporal enforcement, OSS), AgentSpec, Sponsio, LLMrv, TRAC (2605.16198 [V]) enforce hand-written specs [W].
- [LangSmith Insights and Braintrust Loop](https://www.braintrust.dev/blog/loop) auto-generate datasets and scorers from traces [W]. They are closer in spirit than I would like. Their output is test cases and scorers, not temporal invariants with human sign-off.

**(5) Absorption.** MEDIUM. Eval vendors can add "suggest rules". The temporal-logic side is niche, which may be both protection and a ceiling.

**(6) More valuable as models improve?** Slightly. More autonomy means more need to constrain it, and more traces to mine. Moderate.

**(7) 30-day MVP.**
- Week 1: ingest traces and normalise tool-call sequences.
- Week 2: a small pattern miner for precedence ("A before B"), absence ("never X after Y"), argument relations ("amount ≤ order total"). Use support and confidence thresholds.
- Week 3: review UI (a simple web page) and export to pytest or YAML.
- Week 4: shadow-mode monitor with a violation report on held-out traces.
- Do not claim formal guarantees.

**(8) Score 61/100.** Pain 8, WTP 7, Tech 7, Market 7, Whitespace 7, Timing 7, Feasibility 7, Moat 5, CAC 3, VC 3.

## 6. H6: Agent Bisect (executed-counterfactual incident replay)

**(1) Product.** When an agent metric drops, it automatically bisects across the version envelope (model snapshot, prompt hash, tool-schema hash, context-compaction setting) by replaying affected traces, and returns the change that caused it, with an executed-intervention certificate.

**(2) Mechanisms.**
- Executed counterfactual standard, **2611.05650** [V]: attribution claims need intervention-verified evidence with a measured replay certificate.
- Causal Agent Replay, **2606.08275** [V]: do-operations on steps and re-execution, with a Shapley-style estimator. Existing step-level LLM-judge attribution is about 14% on Who&When [V].
- ReplayRCA, **2610.41025** [V]: scores diagnosis by intervention.
- Cut-point replay, Chronicle **2609.20625**; replay fidelity, **2611.11216**.
- Model-vs-harness localisation, **2607.28802** [V]: decides which intervention helps (post-training or harness change).
- Fork and checkpoint primitives, Crab **2604.28138** and TimeTravelContainer **2611.32255** [V], for stateful sandbox agents. Skip these for API-only agents.
- Run-to-run variance: **2609.33812** [V] shows identical runs give different results, so each bisect step needs repeats.

**(3) Buyer and pain.** Agent engineering teams with weekly incidents. Cost: 4-16 engineer-hours per regression hunt [A]. Dollar value is modest per incident but frequent.

**(4) Competitor searches (2 completed, 1 missing) [SEARCH-GAP].**
- [Blog posts on multi-axis agent bisection](https://tianpan.co/blog/2026/05/10/multi-axis-agent-bisection-regression-lives-in-interaction): the manual practice exists and notes single-axis bisection gives false negatives when a bug only appears in a model-by-tool cross-product [W]. The practitioner pain is confirmed.
- [Causal Agent Replay](https://arxiv.org/pdf/2606.08275) has open-source code per the search summary [W]; DoVer; CausalFlow [W].
- Not searched: Docent, Raindrop, observability vendors' RCA features.

**(5) Absorption.** MEDIUM-HIGH. Observability vendors can add "compare versions". The multi-axis, certificate-backed bisect is a feature of H1's engine, not a stand-alone company.

**(6) More valuable as models improve?** Neutral to positive. More version churn means more regressions to localise.

**(7) 30-day MVP.** Version-envelope logging SDK (model snapshot, prompt hash, tool-schema hash), replay runner from H1, a bisect driver over the axes with repeated trials, and a report. Week 4: one design-partner incident.

**(8) Score 60/100.** Pain 9, WTP 8, Tech 7, Market 7, Whitespace 6, Timing 7, Feasibility 6, Moat 4, CAC 3, VC 3. Best used as H1's second feature.

## 7. H7: Cache-and-Context Layout Optimizer (replay-validated)

**(1) Product.** Analyses an agent's requests to find why prompt-cache hits are low, then proposes and replay-validates a request layout (stable prefix ordering, breakpoint placement, compaction timing that does not invalidate the prefix) with a dollar estimate.

**(2) Mechanisms.**
- Mis-integration detection, CacheLint **2610.34817** [V]: 0.71 precision and 0.78 recall on 120 labelled mis-integrations, and 32 found across 571 agent projects at 0.86 precision. Most failures are silent.
- Cache-aware compression, DMC-5 **2611.30412** [V].
- Compaction quality testing: CompAct-Bench **2611.25673** [V], workflow-aware compression **2611.08865** [V], and "Less Context, Better Agents" **2606.10209** [V].
- Cache vs routing interaction: ShadowPrefill **2611.13176**, 2610.19292.
- Replay to validate quality after layout change: H1.

**(3) Buyer and pain.** Agent teams with large input-token bills. Cache read pricing is a fraction of normal input pricing, so silent misses are directly wasted spend [A: provider-specific discount level not verified here].

**(4) Competitor searches [SEARCH-GAP: 1 search].**
- [CacheCatch](https://socket.dev/npm/package/cachecatch) audit CLI, cachelens, prompt-cache-optimizer, Prefixwise; [LiteLLM prompt caching alerts](https://docs.litellm.ai/blog/prompt-caching-alerts); [Datadog caching monitoring](https://datadoghq.com/blog/monitor-prompt-caching-optimize-token-usage); OpenAI's own cache diagnostics [W]. Whitespace is thin and several free tools exist.

**(5) Absorption.** HIGH. Providers add automatic caching and diagnostics. Gateways and Datadog already ship hit-rate monitoring. The prior FinOps and compaction rejections (T11, T18) apply.

**(6) More valuable as models improve?** Probably not. Providers fix it, and contexts grow, which cuts both ways. Weak.

**(7) 30-day MVP.** Static analysis plus request-log analysis to a "recoverable spend" report, then a layout patch suggestion. Easy to build, easy to copy.

**(8) Score 57/100.** Pain 8, WTP 7, Tech 6, Market 8, Whitespace 4, Timing 7, Feasibility 8, Moat 3, CAC 4, VC 2. I would sell this as a feature of H3, not alone.

## 8. H8: Safe Speculative Prefetch for latency-critical agents (voice and support)

**(1) Product.** A middleware that predicts the next read-only tool calls from mined patterns and from partial input, executes them during LLM generation or speech, caches the results with commit-time validation, and automatically blocks speculation on non-idempotent or irreversible tools.

**(2) Mechanisms.**
- Pattern-aware speculation, PASTE **2603.18897** [V] (48.5% task-time reduction and 1.8x tool throughput per search summary, [W]) and B-PASTE **2604.16469** [V].
- Out-of-order speculation with commit validation, TomasuLLM **2609.38201** [V]: 1.31x on SWE-bench Verified, zero false accepts in 4,010 audited commits, but remote endpoints are barriers and sub-second reads rarely break even.
- Dollar-priced speculation, **2606.07846** [V]: a Beta-Binomial success estimate, an expected-value rule and a latency-vs-cost dial.
- Voice-agent speculation from partial ASR, **2610.07641** [V].
- Reversibility classes, **2611.22075** [V]: 536 tools across 20 MCP servers classified. It supplies the safety classifier for what may be speculated.
- Effect anomalies at the agent-tool boundary, **2609.15397** [V].

**(3) Buyer and pain.** Voice-agent and real-time support vendors, where each extra 300-800 ms hurts conversion and CSAT [A]. WTP is plausible but the gain is limited to slow tools. TomasuLLM's own result says speculation pays only for long tools.

**(4) Competitor searches [SEARCH-GAP: 1 search].**
- Small OSS: [spex](https://github.com/cchang3906/spex), roboticus-agent speculative.rs, devboy-mcp speculation.rs [W]. No startup found in my one search.
- Not searched: Vapi, Retell, LiveKit, Redis semantic cache. Verify before relying on whitespace.

**(5) Absorption.** MEDIUM. Voice platforms can build it in-house. Serving providers may ship parallel tool dispatch (the OpenAI and Anthropic APIs already allow parallel tool calls [A]).

**(6) More valuable as models improve?** Partly. Faster models shrink the LLM wait that speculation hides, while the tool wait remains. Neutral.

**(7) 30-day MVP.** A Python proxy library: mine tool-call bigrams and trigrams from traces, read-only whitelist from a reversibility classifier, prefetch plus result cache with argument-hash validation, and a dollar and latency report. One design-partner voice agent.

**(8) Score 54/100.** Pain 7, WTP 7, Tech 6, Market 6, Whitespace 6, Timing 7, Feasibility 6, Moat 4, CAC 3, VC 2.

## 9. H9: Tool Drift Sentinel (recorded-response contracts plus replay impact)

**(1) Product.** Continuously probes a customer's third-party APIs and MCP servers, compares response shape and semantics against contracts mined from recorded traces, and when drift appears, replays affected traces to say which agent workflows would break and by how much.

**(2) Mechanisms.**
- Observation contracts that regress with model changes, ContractBench **2605.17281** [V]: no evaluated model clears 80%, and compliance is not improved by larger or newer models.
- Boundary anomalies, **2609.15397**: tool calls succeed while workflows fail.
- Registry drift identity checks, ProbeID **2610.33633** [V]: canonicalised responses to schema-valid probes.
- Silent information loss across LLM API translators, **2611.15543** [V by search listing].
- Trace-derived contracts (H5) and replay impact (H1).

**(3) Buyer and pain.** Agent companies integrating many SaaS APIs or MCP servers. A silent change produces "no results" answers rather than errors, as the practitioner posts say [W].

**(4) Competitor searches [SEARCH-GAP: 1 search].**
- [ai-tool-guard drift detection](https://ai-tool-guard.readthedocs.io/en/latest/guides/mcp-drift-detection/), [Bellwether response fingerprints](https://cdn.jsdelivr.net/npm/@dotsetlabs/bellwether@2.1.3/dist/baseline/response-fingerprint.d.ts), FlareCanary, Rumbliq, watchflow [W]. Schema drift is covered. The impact-on-agent-workflows via replay step is the only gap.
- Prior rejections: MCP and security gateways (adjacent).

**(5) Absorption.** HIGH from API monitoring vendors (Postman, Checkly) and MCP gateways.

**(6) More valuable as models improve?** Neutral. API drift is independent of models.

**(7) 30-day MVP.** A scheduled prober, response-shape and value-distribution fingerprints, GitHub issue on drift, plus a replay-impact estimate from H1. Cheap to build.

**(8) Score 54/100.** Pain 8, WTP 6, Tech 5, Market 6, Whitespace 5, Timing 7, Feasibility 8, Moat 3, CAC 4, VC 2.

## 10. H10: Skill CI (mine, gate by replay, monitor, retire)

**(1) Product.** Mines reusable skills from a team's own production traces, gates each candidate skill by replaying held-out traces with and without it, signs off only those with measured gain, and retires skills that later regress.

**(2) Mechanisms.**
- Production-trace skill mining, **2610.05777** [V]: mining value depends on success labels and on skill form.
- Telemetry-to-skill, TeleTune **2610.05437** [V]; Skill-V verifiable skill library **2610.11781** [from local DB]; SKILL-DISCO **2606.26669** [V]; "Learning by Doing" verified-trace skills **2611.01386** [V].
- Harness optimisation from traces, AutoSaddler **2608.23041** [V].
- Replay gate (H1) and statistical verdicts (2603.02601).
- Skill control-flow integrity, **2611.24185** [V by search listing]: procedural skills move control flow into prompt text, a new attack surface.

**(3) Buyer and pain.** Enterprises with many agents that already accumulate skill files. Pain: skills get promoted without evidence, and stale or harmful skills persist. The prior T19 rejection noted that labs and observability vendors hold the traces. Here the customer holds their own traces, so that objection is weaker.

**(4) Competitor searches [SEARCH-GAP: 1 search].**
- [Zep Agent Skills](https://arxiv.org/pdf/2611.01386) per the search summary: compile, curate and distribute skills from traces [W; the product claim is from a search summary and I did not confirm it separately]. [Trace2Skill and SKILL-DISCO](https://arxiv.org/pdf/2606.26669) are research.
- Anthropic's SKILL.md standard exists, but I found no lab product that mines skills automatically [W].

**(5) Absorption.** HIGH from labs and memory vendors, who can add skill mining. The replay-gated promotion is the differentiator but small.

**(6) More valuable as models improve?** Yes, in that better models make skills more usable. But better models also need fewer skills. Mixed.

**(7) 30-day MVP.** Skill proposals from trace clusters, A/B replay on held-out traces, a promotion report, and a skill-file linter. Week 4: one design partner.

**(8) Score 57/100.** Pain 7, WTP 6, Tech 7, Market 7, Whitespace 6, Timing 7, Feasibility 6, Moat 5, CAC 3, VC 3.

## 11. Considered and dropped (not scored)

- **Recovery-policy tuner** (repair vs replan vs abandon thresholds, 2611.19663 [V]; fork and counterfactual replay 2609.33875 [V], TwinCheck 2609.26911 [V]). Strong theory, but it needs forkable stateful environments, so it is not a 30-day build, and it sits near the rejected sandbox, checkpoint and recovery theses (T05, T22).
- **A2A counterparty simulator and claim verifier** (2610.19342 [V]: no agent verifies a peer's factual claim; MPAC 2604.09744 [V]). Market is too early, which matches prior rejection T29.
- **Capability-manifest synthesis from traces** (ChainCaps 2605.26542, AgentCap 2611.00729). This addresses the manifest-quality weakness (27.3% blocked with naive manifests, from the local deep read), but it falls inside the rejected permission-gateway category (T06).

## 12. Ranking and summary

| Rank | ID | Hypothesis | Score |
|---|---|---|---|
| 1 | H3 | Counterfactual Router (replay-verified, cache-aware step routing) | 68 |
| 2 | H4 | Crystallizer (trace-to-deterministic-workflow with fallback) | 66 |
| 3 | H1 | Divergence-aware Upgrade Gate (trace-to-simulator) | 65 |
| 4 | H2 | Downshift Compiler (port to cheaper or newer model) | 64 |
| 5 | H5 | Spec Mining for agents | 61 |
| 6 | H6 | Agent Bisect | 60 |
| 7 | H7 | Cache and Context Layout Optimizer | 57 |
| 7 | H10 | Skill CI | 57 |
| 9 | H8 | Safe Speculative Prefetch | 54 |
| 9 | H9 | Tool Drift Sentinel | 54 |

**Build recommendation [A].** H1, H2, H3, H6 and H7 share one engine: trace capture plus divergence-aware replay with a coverage number. Build the engine once. Lead with H3 as the first SKU, because a "send us redacted traces, get a verified savings report" offer suits remote outreach and prices against measurable dollars. Use H1 and H2 as the upsell when the customer's next model deprecation arrives.

**Honest limits.**
- No hypothesis scores above about 70. All of them compete with eval and observability vendors that are well funded and already offer partial replay.
- Most efficacy numbers cited are self-reported by paper authors.
- Several competitor sweeps are incomplete (H2, H6 to H10) because the web-search budget ran out.
- The dollar figures labelled [A] are my assumptions, not sourced.
- None of the cited papers measures a live production SaaS integration, and the deep-read notes make the same point for the effect-safety papers.
- The model names in some abstracts (for example GPT-5.6 Sol) are as printed in the abstracts, and I did not independently verify those models.
