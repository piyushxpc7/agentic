# W1: Verification and competitor scan for "WindTunnel" (as of 2026-12-05)
Tags: [V] opened and read the page; [S] seen only in search snippet; [U] unverified / background knowledge only.

## Part 1: Claim verification

(a) Qoder 20M tasks/day post: VERIFIED [V]
- Title: "Serverless Harness: How Qoder's Managed Cloud Agent Architecture Evolved to Handle 20 Million Tasks a Day". URL https://blog.qoder.com/qoder-cloud-agents-serverless-harness. The page itself says dated 2026-12-01.
- Claims: daily tasks grew ~100x, from the hundred-thousand range to >20M. After 3+ months in production: P99 session startup <500 ms, one user can run 10,000 concurrent tasks, sandbox cost ~1% of the always-on baseline, orphaned sandboxes <1 in 100,000. Streaming DB writes fell below 1% of previous volume.
- Failure handling described: stateless workers resume from durable DB history after a crash; per-tenant queue suspend/redelivery on rate limits instead of dead-lettering; a Redis dedup ledger for duplicate delivery; a fallback sandbox pool only after the primary is confirmed at ~90%; workspace disk kept after sandbox crash, with a snapshot before deletion.
- Testing: the page does NOT describe load-testing methodology or synthetic load results. Capacity was planned with a back-of-envelope model (5-8x peak/mean), validated by production operation, plus offline eval sets fed with production failures. Takeaway: the fleet-failure problems are real, and Qoder handled them by building in-house with no cited test harness. This is a data point for demand, but not evidence that anyone buys a harness.
- Caveat: internal benchmark (85.9 vs 70.2 points, 96.8% vs 77.7% invocation success) is vendor self-reported.

(b) "9.2x shorter sessions" in benchmark replays vs real sessions: NOT FOUND / NOT CONFIRMED
- Juncheng Yang's Harvard page (https://juncheng.seas.harvard.edu) [V]: no mention of benchmark replay or 9.2x. It lists a "FreeInference Agentic Dataset" (production coding-agent sessions across 13 harnesses; trace.agentic-system.org) and "LLM serving trace dataset" arXiv 2608.13573 marked "coming soon" (not checked).
- Closest real paper: arXiv 2611.12122 "System Optimizations for Cost-Efficient Agent Harnesses" (Park, Yu, Zhou, ..., Stoica, Cheung). arXiv API confirms the ID and title, published 2026-11-09 [V]. I read the full PDF text. It says benchmark traces (SWE-bench, Terminal-Bench 2, OfficeQA Pro) are "2 to 3x shorter than real-world traces in both token count and agent turns". Table 3: benchmark avg 19K-62K tokens and 8-72 steps; real traces TraceLab 99K / 84 steps, FreeInference 140K / 87 steps. The only "9.2" in the text is a cost/figure-axis number, not a session-length ratio. It also says longer sessions reach 10-100x the cost of short ones.
- Verdict: the claim "9.2x" is not supported by anything I opened. Do not cite it. Defensible substitute: "benchmark sessions are 2-3x shorter than real ones (arXiv 2611.12122)". I did not find another source after one extended search (results: arXiv 2608.00101, 2608.15127, 2606.30560, none showing 9.2x [S]).

(c) Vals AI Valkyrie: VERIFIED [V]
- "Valkyrie: A distributed system for running evaluations at scale", Jarett Forzano, dated 12/04/2026, https://www.vals.ai/blogs/valkyrie (index: https://www.vals.ai/blog).
- Per-run job, one sandbox per task, one priority queue across runs, sandbox starts only when provider has capacity, custom model gateway over >12 providers, per-project spend limit, careful transient retries (grading resumes rather than rerunning). CLI/TUI/Python SDK. Open source, AGPL-3.0. Pricing: bring your own keys now; passthrough pricing planned, no prices given.
- Testing of Valkyrie itself is not described. Also seen [S]: docs.valkyrie.vals.ai, and a CAIS 2026 demo listing (validated on SWE-bench Verified and Terminal-Bench 2.0).
- Relevance: it is an eval-runner, not a chaos tool. It is a free in-house alternative for the "concurrency / rate-limit-aware queue" part only.

(d) Other named tools
- Databricks agent load testing: VERIFIED [V] https://docs.databricks.com/aws/en/agents/custom-agents/load-test-agent-app (page last updated Oct 8, 2026). Locust-based ramp-to-saturation for Databricks Apps agents, mock LLM (configurable chunk delay/count), Claude Code `/load-testing` skill, HTML dashboard (QPS, latency, TTFT, failure rate). Lives in databricks/app-templates [S]. No fault injection, retry storms, or provider rate-limit emulation mentioned. Single-platform.
- Red Hat: the claim as phrased is NOT CONFIRMED. No "Red Hat open-source agent load-testing tool" found. What exists: GuideLLM (github.com/vllm-project/guidellm; LLM-serving benchmark) used in Red Hat's agentic benchmarking blog (Sep 15, 2026) [V], which ran concurrent agents (1/5/10) on OpenShift AI via GuideLLM workers and mentions a standalone, unnamed sandbox-benchmark tool; no fault injection. Also Hyperfoil (general load tool) and openshift-psap/llm-load-test [S]. Treat "Red Hat agent load-testing tool" as likely a mislabel for GuideLLM/agentic-benchmark series.
- Speedscale: VERIFIED [V via search+docs snippets] https://docs.speedscale.com/guides/mocking/llm-simulation/ . proxymock records LLM calls (OpenAI, Anthropic, Gemini, xAI, OpenRouter auto-detected), replays with no keys, redacts secrets; Speedscale Cloud does k8s capture/replay. Also a blog "LLM simulation: missing runtime for enterprise AI agents" [S]. Record/replay mocks, not synthetic fault models (I found no 429/outage injection feature; not confirmed absent).

## Part 2: Competitors and substitutes

| Tool | What it does | Pricing | Cross-provider agent-fleet failure sim? |
|---|---|---|---|
| Antithesis | Deterministic simulation + property tests + fault injection in a hypervisor; reproducible bugs [S, antithesis.com] | Teams $2,999/mo incl. 2,400 compute-hrs, $2.50/hr extra (pricing page snippet); AWS Marketplace contract | No. General distributed-system DST; needs your system containerized. Could be used to test an agent platform's own services, but no LLM-provider models. Strongest "build with" substitute for infra bugs. |
| Patronus AI | Generative simulators / "digital worlds" / RL environments for training and stress-testing agents [S]; $50M Series B (TechCrunch 2026-06-25) | Not found | No. Tests agent behavior/quality, not fleet infrastructure. |
| Plurai | Agent simulation: digital twin of agent+environment from KB/tools/policies; simulated tests, evaluators, guardrails; $13M seed led by Team8, announced ~Nov 11, 2026 [S: dealroom, unite.ai, pulse2] | Not found | No (behavioral/correctness). |
| Veris AI | Simulated mock environments (email servers etc.) to test and RL-train agents; $8.5M seed [S: The New Stack, tool directory] | Not found | No (behavioral). |
| Gremlin | Commercial chaos engineering: host/container/k8s faults, reliability scoring [S] | Quote-based, per-target; 30-day trial; free tier conflicting [S] | No LLM-provider awareness found; can inject network/latency/CPU faults generally. |
| Chaos Mesh | CNCF open-source k8s chaos (pod kill, network, IO, time) [U, background knowledge] | Free OSS | Infra faults only; no LLM semantics. |
| Toxiproxy | OSS TCP proxy injecting latency/timeouts/resets [U] | Free OSS | Can approximate outages/timeouts; no 429 bodies, token streaming, retry-after semantics. Build-it-yourself substitute. |
| k6 / Locust | OSS load generators (k6 Grafana; Locust Python) [U]; Locust used in Databricks template [V]; llmsim uses k6 [S] | Free OSS (k6 cloud paid; not checked) | No fault models; user writes scripts. Main substitute for the load half. |
| LiteLLM mocks | `mock_response`, `mock_testing_fallbacks` (Router only; stripped from Proxy requests since v1.85.0) [S docs.litellm.ai] | Free OSS | Single-call/fallback tests only; no fleet, no reporting. |
| Fake LLM servers | llmsim (OpenAI-compatible simulator, k6 load tests), llmposter (failure simulation, 429 mapping), MS Dev Proxy LanguageModelRateLimitingPlugin [S] | Free OSS | Provider faults (429s) yes; fleet-level metrics (concurrency ceiling, retry amplification, checkpoint integrity, cost/task) no. Closest piece substitutes for the simulated-provider component. |
| vLLM / GuideLLM / AIPerf | Inference-serving benchmarks, trace replay (NVIDIA AIPerf, SemiAnalysis AgentX) [S/V] | Free OSS | Measures serving engines, not agent fleets or failures. |
| mcp-test-harness / mcp-drill | pytest-style MCP server testing (vaquarkhan/mcp-test-harness; docs list Chaos/Resiliency tabs, contents unchecked); mcp-drill proxies MCP traffic injecting timeouts/malformed/latency [S] | Free OSS | MCP tool-layer faults only; not LLM providers or fleet. arXiv 2610.32555 studies agents under MCP faults [S]. |
| Temporal / Restate | Durable execution; Temporal has a test environment with time skipping and replay testing [U, background knowledge; my search returned nothing on this, not verified] | OSS + cloud usage pricing (not checked) | Tests workflow logic, not provider/fleet capacity. Relevant because durable execution is how many fleets (and arguably Qoder-style design) get checkpoint safety. |
| Valkyrie, Databricks template, Speedscale | See Part 1 | Free/AGPL; free docs; Speedscale paid (not checked) | Partial: concurrency/rate-limit queueing, load ramp, record/replay mocks. None inject provider outages, retry storms, stale checkpoints. |

## Verdicts
- Load generation + mock LLM: covered (Locust/k6 + llmsim/Databricks template/Speedscale, all free).
- Generic infra chaos: covered (Gremlin, Chaos Mesh, Toxiproxy, Antithesis).
- Agent behavior simulation: covered and well funded (Patronus, Plurai, Veris). Not WindTunnel's lane.
- Agent-fleet failure testing as an integrated, provider-aware product (provider rate-limit/outage models with realistic 429/Retry-After/streaming semantics + retry-amplification and checkpoint-integrity reports + max sustainable concurrency and cost per completed task): NOT FOUND as a product in my searches. Verdict: **narrow wedge = a pre-built, provider-realistic fault library plus fleet-level SLO metrics (retry amplification, recovery time, checkpoint integrity, cost/completed task) that glues existing OSS pieces**. Everything else is covered; the wedge is thin because Locust+llmsim/llmposter+Toxiproxy gets ~60% of it for free, and Qoder-scale evidence shows the biggest players build in-house and validate in production.

## Caveats
- Search coverage was ~30 calls; absence of a product is "not found in these searches", not proof of absence. Not checked: Langfuse/LangSmith load features, Maxim/Coval/Cekura-style voice/agent sim vendors, AWS Fault Injection Service, Helicone/Portkey mock features, k6 and Temporal pricing, Plurai/Veris/Patronus pricing.
- Plurai funding amount confirmed across multiple outlets [S]; CB Insights shows $23M total, inconsistent.
