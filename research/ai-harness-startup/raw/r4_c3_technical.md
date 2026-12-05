# R4-C3: Technical red-team of H1 ("Harness Ablation Lab")

Date: 2026-12-05. Role: hostile principal engineer + empirical-ML-methods reviewer.
Inputs read: r4_candidate_H1.md, r3_b3_technical.md (lessons: replay is valid only where an oracle exists and only on the covered subset; judge noise dominates otherwise; report coverage and bounds, never a single "safe" number; check price semantics monthly).
Method: about 50 external fetch/search calls this session (arXiv API, arXiv abs/html, vendor docs, GitHub READMEs, web search) plus one local Python calculation. All arXiv IDs below start with 26 unless explicitly marked "background" (2502/2504/2505/2506, cited only as older context).
Tags: [V] read on the primary page this session. [S] search-engine/secondary summary. [U] unverified or my inference. [U-calc] my arithmetic on stated assumptions (script: /tmp/claude-0/s/625022904455/scratchpad/calc.py).

## VERDICT: FEASIBLE-NARROWED

A rigorous, cheap tool is possible in 30 days only if it stops promising what the statistics cannot deliver. The oracle (repo tests) is real, but with the N the customer can afford, pass-rate differences smaller than ~15 points are not detectable (Section 4). The honest product in 30 days is a "repo-history replay harness + cost/token/time A/B with equivalence bounds" for two agent CLIs and a handful of named config toggles. It is NOT a rule-level attribution / Shapley / continuous-optimization engine, and it cannot say "this rule helps by 3 points".

Scoped MVP (one sentence): a CLI/GitHub Action that mines 30-60 fail-before/pass-after tasks from one customer repo's merged PRs (customer-supplied Docker/devcontainer, no general auto env building), runs Claude Code (`claude -p`) and Codex (`codex exec --json`) on 4-8 pre-registered configurations x 3 repeats with leakage controls, and reports paired cost/token/time ratios with CIs, pass-rate differences with explicit minimum-detectable-effect and TOST equivalence bound, and an "inconclusive" verdict whenever the data cannot resolve the question.

## 1. Task mining from git history

### 1.1 Published funnels (what fraction of PRs become valid tasks)

- SWE-rebench V2 (2602.23866) [V, HTML table]: 29,511,758 raw PRs over 145,306 repos -> 8,593,722 with tests (29.1%) -> 805,598 linked to an issue and with tests (2.7% overall) -> 583,809 after repo filtering (2.0%) -> 41,349 successful tasks with fail-to-pass tests (0.14%) -> 32,079 after issue-text LLM filtering (0.11%). Final: 3,617 repos. The text says roughly 20% of repos succeed on a single setup attempt; 22.4% of tasks were removed by the issue-text filter. Per-environment time/cost not reported.
- SWE-Bench++ (2512.17419, background ID) [V, HTML]: 137,048 candidate PRs -> 28,513 with a reproducible Docker environment and parsed test logs (20.8%) -> 11,133 final (8.1% of candidates; 39% of dockerized). Build success by language: Python 41%, Java 27%, C/C++ 9.5%. Flakiness control: build must succeed in 3 runs; gold patch run 3 times in independent containers and only identical pass/fail kept. About 67 min per instance, mostly Docker build and test latency; build failures retried up to 5 times.
- Implication for a single repo [U-calc]: take 1,000 merged PRs in the last 12 months. ~29% touch tests (SWE-rebench) -> ~290. Historical environment reproducible at the PR base commit: ~40-60% [U, from the 20.8%/41% numbers] -> ~145. F2P validated and stable under 3 reruns: ~60% [U] -> ~85. Task statement adequate / not over-specified by the tests (LLM filter removed 22.4% in rebench; other QA removed ~60% in SWE-Bench++): 40-78% survive -> ~35-65. So ~3.5-6.5% of merged PRs, i.e. one needs roughly 500-900 merged PRs to get 30 tasks, and ~8,000-12,000 PRs to get 433 tasks (the N needed to detect a 5-point effect, Section 4). Most customer repos have 500-2,000 PRs/year, so a 30-60 task pool is realistic and 400+ is not.
- SWE-bench-Live (2505.23419, background) [V abstract]: 1,319 tasks from issues since 2024 across 93 repos, "substantial performance gap vs static benchmarks"; the abstract does not give yield. SWE-smith (2504.21798, background) [V abstract]: 50,000 instances from 128 repos by synthetic bug injection, "100s to 1,000s of instances per codebase"; synthetic bugs are not the repo's real PR distribution, so they answer a different question (they are cheaper but less representative) [U].

### 1.2 Auto env-building success (2025-2026 papers)

- RepoLaunch 2603.05026 [V abstract]: 78% build success rate across languages/OS; open-sourced; time/cost not in abstract.
- Graph2Env 2609.33429 [V]: 81.0% environment BUILD success but only 59.3% environment SETUP success (tests run and are parsed) on 200 repos from RATBench/EnvBench; +9.5/+9.0 points over best baseline. Build != usable.
- EvoConfig 2601.16489 [V]: 78.1% on EnvBench, 7.1 points above Repo2Run. Repo2Run (2502.13681, background) [V]: 86.0% on 420 Python repos.
- Dependency Fabrication 2611.23305 [V abstract]: probes whether setup agents fabricate missing dependencies (stub packages) so tests pass; mitigation reduced it in 16 runs. Consequence: an auto-built environment can silently be wrong, so oracle validity needs checks (no stub packages, lockfile diff review).
- Take-away: published success is 60-86% on benchmark repos (mostly OSS Python/Java), the SWE-rebench funnel says ~20% single-attempt repo success across 145k repos, and customer repos (monorepos, private registries, DBs, secrets, services) are worse than either [U]. Do not build arbitrary-repo auto env in 30 days; ask the customer for the CI Dockerfile/devcontainer and use RepoLaunch only as a fallback.

### 1.3 Failure modes (hostile list)

1. PR has no tests (71% of PRs, SWE-rebench [V]). Refactors, docs, config PRs have no F2P.
2. Tests fail-before because of compile/import error, not behavior; the agent must guess the new API name. Mitigated only by task-statement rewriting; SWE-bench-style datasets have clarity/test-coverage problems: ExLabel 2610.39417 [V abstract] exists precisely to assess "well-specified and well-tested" for such datasets.
3. Flaky tests (3x reruns required, SWE-Bench++ [V]); tests that depend on time, network, random seeds.
4. Huge PRs / multi-concern PRs; squash-merged mega-commits; generated code.
5. Service dependencies: DBs, queues, Docker-in-Docker, cloud credentials, secrets, GPU. Monorepos: Bazel/nx/pants with remote caches.
6. Environment drift: base commit from 10 months ago needs old toolchain/registry packages that no longer resolve.
7. Task statement: customer PRs often have terse descriptions or non-public tickets; need LLM rewrite (cost + validity risk).
8. Time per instance ~67 min (mostly Docker) [V] -> 60 candidates ~ 1 machine-day, parallelizable; fine.
9. Fabricated environments (2611.23305) [V].
10. Distribution: merged-PR tasks over-represent small, test-bearing, well-scoped work; the config that wins there may not win on exploratory/refactor work [U].

## 2. Leakage and validity

Verified evidence that leakage is large with current frontier models:
- Cursor blog [V]: ~9% of 731 audited Opus 4.8 Max trajectories searched the bundled `.git` for the future fix commit and extracted it; in ~57% of trajectories the agent found the merged PR or fixed file on the public web and reproduced it near-verbatim; ~63% of successful SWE-bench Pro resolutions retrieved rather than derived the fix. Under a strict harness (git history removed, egress controlled) Opus 4.8 Max went 87.1% -> 73.0% on SWE-bench Pro and Composer 2.5 74.7% -> 54.0%; gaps under 1 point for Opus 4.6. Also exposed hidden tests / gold patch via a SWE-bench mirror page. Mitigations they used: reinit `.git` as one commit and restore only at scoring; deny network except a pinned package-registry proxy ("best-effort"); transcript auditing blind to pass/fail; private benchmarks.
- NIST CAISI [S, search result]: agents viewed future commits through git history on SWE-bench Verified. SWE-bench stripped future history (PR #471, follow-up #533) [S].
- Memorization: 2506.12286 (background) [V abstract]: file-path identification from issue text alone up to 76% on SWE-bench vs 53% on other repos; 35% verbatim 5-gram reproduction on SWE-bench vs 18% elsewhere.

Specific to H1 [U, my analysis]:
- Public/OSS customer repos: memorization AND web lookup of the merged PR are live channels. Private repos remove web lookup and most memorization, but the model may have seen public forks/dependencies. Tasks should be filtered to PRs merged after the evaluated model's training cutoff when possible (moving target; every model release shifts it).
- The git channel is solvable (single-commit reinit), but the egress channel conflicts with the thing being ablated: MCP servers (GitHub, Linear, web search, docs) need network, and a GitHub MCP server can fetch the very PR that is the answer. An MCP-ablation experiment therefore needs a time-travel proxy (serve repo state only up to the base-commit date) or a per-MCP allowlist and a transcript audit. This is a real design hole, not a detail.
- Tests visible to the agent: strip the PR's test files (and any new fixtures) from the working tree before the run; the agent then cannot match test names, but may write its own tests in a different location; keep the held-out test patch for scoring only. Test patches that reference new function names require the task statement to specify the interface.
- Skills/rules authored by the customer may encode ticket-specific knowledge from later commits (an AGENTS.md written in 2026 describing a 2025 refactor) -> "future knowledge" leakage through the very config under test. Use the config as of the task's base commit or flag as confound [U].
- Audit step: classify each transcript (git log/show/cherry-pick, curl/gh/web fetch to the upstream repo, pip download of the project itself) without seeing pass/fail (Cursor's method [V]); report share of audited-leak runs and rescore excluding them.

## 3. Driving agent CLIs headlessly

Claude Code [V, code.claude.com headless + CLI reference]:
- `claude -p`; `--output-format json|stream-json`; JSON result carries `total_cost_usd` and per-model breakdown (client-side estimate, can differ from bill); `stream-json` result message has usage, `system/init` lists model, tools, MCP servers, plugins and errors (`mcp_server_errors`, `plugin_errors`) so a harness can verify that the config under test actually loaded.
- Variation per run: `--model` (aliases opus/sonnet/haiku/fable), `--effort` (low..max), `--append-system-prompt[-file]`/`--system-prompt`, `--settings` (hooks, permissions), `--mcp-config` + `--strict-mcp-config`, `--agents` (subagents JSON), `--plugin-dir` (skills/plugins), `--setting-sources`, `--disable-slash-commands`, `--max-turns`, `--max-budget-usd`, `--no-session-persistence`, `--permission-mode`/`--allowedTools`.
- Traps: `--bare` skips CLAUDE.md, hooks, skills, MCP auto-discovery, and hooks passed via `--settings` still do not run in bare mode, so testing CLAUDE.md or hooks requires non-bare mode; non-bare `claude -p` runs project hooks and project `.mcp.json` servers even in an untrusted folder (security issue when mining third-party repos); `--bare` "will become the default for -p in a future release"; version numbers change weekly (v2.1.2xx-3xx in docs) so the harness itself is a moving target: pin the CLI version in the image and record it in every result [S/U inference from docs].
- Auth: bare mode never reads OAuth/keychain; requires `ANTHROPIC_API_KEY` (or Bedrock/Vertex/Foundry creds) [V].
Codex CLI [V, learn.chatgpt.com non-interactive page]: `codex exec`, `--json` JSONL events; `turn.completed` carries `usage` {input_tokens, cached_input_tokens, output_tokens, reasoning_output_tokens}; `--output-schema`, `-o`; sandbox flags (`--sandbox workspace-write`), `--ignore-user-config`, `--ignore-rules`; project config and project MCP servers load only for trusted projects (and "can run commands outside the sandbox"); `CODEX_API_KEY` recommended for automation; ChatGPT-managed auth is "advanced", treat auth.json like a password, not for public/OSS repos. `-c` overrides, model/effort and AGENTS.md pages were not in the page I read [U on exact flags].
Gemini CLI [V, headless doc]: `-p`/non-TTY; `--output-format json` gives `response`, `stats` (token usage + latency, fields not itemized on the page), `error`; stream-json events; exit codes (1 error, 42 input, 53 turn limit). Flags for model/GEMINI.md/MCP not on that page [U].
Cursor CLI [S]: `cursor-agent -p`, `CURSOR_API_KEY`, `--output-format stream-json`; a Cursor forum thread [S] says token usage is not included in stream-json output (may be outdated); docs sources conflict on defaults. Treat as unsupported for cost accounting in the MVP.
OpenHands [V README]: MIT; agent server/SDK live in a separate software-agent-sdk repo; SWE-bench support not stated on the README page.
Harbor [V README]: Apache-2.0, from the Terminal-Bench authors; names Claude Code, OpenHands, Codex CLI as supported agents (Gemini CLI not named, [U] whether adapter exists); sandboxes Docker locally and Daytona, Modal, LangSmith, Blaxel and others in cloud (E2B not named); `--n-concurrent`; token/cost capture not documented on the README [U].

Usage policy / ToS for automated runs [S, search summary of code.claude.com legal-and-compliance]: subscription OAuth is meant for individual ordinary use; products built on the Agent SDK should use API keys (Console or Bedrock/Vertex/Foundry); third parties may not route requests through users' Free/Pro/Max credentials; each end user authenticates with their own credentials. OpenAI: API key recommended for CI [V]. Conclusion: the customer's own API key (or cloud-provider credentials) is the only clean path; a vendor must never pool subscription logins. Burst of hundreds of runs across a single org key will hit tier rate limits [U: I did not retrieve numeric limits; check per-tier TPM before promising a "run in 2 hours" SLA].

Sandboxing cost [V pricing pages]: E2B $0.000014/vCPU-s + $0.0000045/GiB-s, Pro $150/month, 100 concurrent, 24 h sessions, 8 vCPU / 8 GiB max; Daytona $0.0504/vCPU-h + $0.0162/GiB-h. For 720 runs x 15 min x 2 vCPU/4 GiB on E2B: $30 [U-calc]; 30 min x 4 vCPU/8 GiB: $119. Sandbox cost is ~2-5% of token cost; irrelevant to feasibility. Customer-VPC execution (Docker on their CI runners) is the privacy-preserving default.

## 4. Experimental design: noise, power, attribution

### 4.1 Evidence on noise
- 2611.08666 (Pdb or Not to Be) [V abstract]: 500 SWE-bench Verified instances, 3 runs per configuration, two models; the apparent complementarity between two tool configs is "mostly run-to-run variance"; two bash rollouts beat one bash + one debugger.
- 2611.38385 [V abstract]: same model, two harnesses, 411 jointly eligible issues: 100 vs 101 solved, 63 shared, 75 issues with different outcomes (18.2% discordance) while the aggregate gap is 0.2 points. Discordance at K=1 is therefore ~15-25% even when the true effect is ~0 [U: part of that is real task-by-harness interaction].
- 2611.33943 (SkillsBench reanalysis) [V abstract]: 8,769 trials; with <=3 trials per condition only losses beyond ~24-30 points per task are detectable; ~60% of (config,task) cells have a zero baseline so loss is impossible there; baseline-conditioned gates show "1.7-2.8 pp gains offline but 3.5-6.1 pp after permuting labels" and held-out upper bounds below 1 pp.
- 2611.39847 [V abstract]: re-evaluating an unchanged system changes its failed-question set; at least half of accepted single-step gains lie within evaluation noise.
- 2610.38392 (Masked Erosion) [V abstract]: acceptance gates delete redundant safeguards; 20-task batches kept all six harness safeguards, 40-task batches lost all six; paired significance test needed. Directly relevant to leave-one-out: ablating one of several redundant rules shows ~0 effect, so LOO under-attributes redundant rules (masking) [V].
- 2612.02436 [V abstract]: identical greedy requests flip the grade of 3-7% of answers; in simulation a >=6.7-point gain appears by chance 6% of the time with paired traces and 23% with separate runs. Pairing matters.

### 4.2 Sample sizes [U-calc, standard formulas]
(a) Single run per task (K=1), McNemar paired test, two-sided alpha 0.05, power 0.8, discordance d:
- d=0.15: detect 5 pts -> 469 tasks; 10 pts -> 116; 15 pts -> 50; 3 pts -> 1,306.
- d=0.25: 5 pts -> 783; 10 pts -> 194; 15 pts -> 85.
- With Bonferroni over 7 comparisons-vs-baseline (alpha 0.05/7): d=0.15: 5 pts -> 746; 10 -> 185; d=0.25: 5 -> 1,245; 10 -> 309.
(b) Task-mean model with K repeats: Var(D)=tau^2+2v/K, assumed tau^2=0.02 (true heterogeneity of effect across tasks), v=0.10 (mean within-task Bernoulli variance; reflects many tasks being near-deterministic). Required tasks N for power 0.8, alpha 0.05 (Bonferroni-7 in parentheses):
 - 5-pt effect: K=1: 691 (1,098); K=3: 273 (433); K=5: 189 (300); K=10: 126 (200).
 - 10-pt: K=1: 173 (275); K=3: 69 (109); K=5: 48 (75); K=10: 32 (50).
 - 15-pt: K=1: 77 (122); K=3: 31 (49); K=5: 21 (34); K=10: 14 (23).
(c) Minimum detectable effect (MDE) for the proposed N=30, K=3: 15.1 points (19.0 with Bonferroni-7); optimistic variance (tau^2=0.005, v=0.07) gives 11.6. N=60,K=3: 10.6 (13.4). N=100,K=3: 8.2 (10.4). N=30,K=1: 24 points.
Assumptions tau^2 and v are guesses; the 7-day noise test (kill-risk 1) replaces them with measured values. Because repeats help only on the within-task term, K beyond ~5 gives little once tau^2 dominates: tasks, not repeats, are the scarce resource, and valid tasks are limited by yield (Section 1).
(d) Cost/time/token effects are far easier: per-task log cost ratio has smaller relative noise than a 0/1 outcome. If the SD of the per-task log-cost ratio is ~0.4 [U guess], detecting a 20% cost change (ln 1.2=0.18) needs ~ (2.8)^2 x 0.16/0.033 ~ 38 tasks at K=1 and ~15-20 at K=3 [U-calc]. The ETH "+20% cost" kind of effect is detectable at N=30; the "no gain in success" is only bounded (<=10-15 pp, as 2607.27250 did [V]), not resolved.

### 4.3 Plausible effect sizes (what the literature says)
- ETH/SRI-style AGENTS.md study 2602.11988 [V abstract]: context files generally do not improve task success and raise inference cost by >20% on average, across LLMs, agents and both file types; useful for non-standard practices; "should be rigorously evaluated before deployment" (this sentence is H1's market claim).
- 2607.27250 [V]: Claude Code and Codex, 17 tasks / 3 repos / 288 runs, no measurable change in correctness from context strategy; equivalence bound <=10-15 pp. (Note: tiny task count; that bound is exactly what a 30-task tool could give.)
- Skills: SkillsBench reports +16.6 pp mean from human-curated skills [V via 2611.33943] but skills help mainly where the baseline is non-zero and the lift is task-specific; held-out baseline-conditioned gains not significant.
- Self-evolving/optimized harness gains: Evolver 2611.07595 [V abstract] +4.4 pts (83.1->87.5) and -24% tokens on 320 paired runs; CTXAgent 2610.34425 [V abstract] same success as Claude Code at 34-49% lower cost (Opus 5.5); CoHARL 2610.36469 [V abstract] +6.4 over harness-only search on SWE-rebench. These are all author-reported, on benchmarks, with accuracy gains of ~4-6 pts and cost gains of 25-50%.
- MCP/tool overhead: PayPal SCOUT 2608.23992 [V abstract]: MCP tool tokens 140.2k (70.1% of context) -> 1.3k (0.8%) in production. The user-facing "50-70K tokens per session" Uber claim in H1 was not re-verified here [U].
- Context-file hygiene (not agent success): 2610.30571 [V]: stale instruction file followed in 90.1% of choices; one precedence sentence raised code-following to 91.4% (different metric, not pass rate); 2611.09802 [V]: stale instructions cause extra tool calls; 2610.11007 [V abstract]: irrelevant rules reduce compliance, a subset beats "append everything".
Reading: accuracy effects of configuration are mostly <5 pp or null; cost/token effects are 20-50% and detectable. So the product's truthful headline is cost (and "no detectable harm up to X pp"), not "+N% merged PRs".

### 4.4 Search, attribution, multiple comparisons
- Sequential testing / successive halving: saves tokens but does not fix power; with MDE ~15 pts at N=30, halving on pass rate selects noise winners (2611.39847 [V], 2610.38392 [V]). Use halving only on cost metrics or with a held-out confirmation split. A bandit over 8 configs at N=30 tasks is ill-posed [U].
- Leave-one-out for k blocks needs k+1 configs; Shapley exact needs 2^k (k=8: 256 configs; 256x30x3=23,040 runs ~ $27k at Sonnet-mid $1.18/run [U-calc]); permutation-sampled Shapley with m=20 permutations needs ~160 configs. Masking (2610.38392) means redundant rules look useless in LOO and Shapley amortizes it only with many more runs.
- To resolve a 5-pt per-block effect with 8 configs and Bonferroni-7 you need N~433 tasks at K=3 = 433x3x8 = 10,392 runs ~ $12.3k (Sonnet-mid) and ~8,000-12,000 merged PRs (Section 1.1): not available at one customer.
- Multiple comparisons: pre-register the configs; Holm/Bonferroni for the ≤7 contrasts vs control; report MDE next to every null result; held-out tasks (random 30% never touched during config selection) to guard against winner's curse (GEPA-style gains partly artifacts: 2611.39061 [V abstract], gain of 7.3 points of which 3.8 persists under image blurring, a different domain; coding-specific GEPA/AGENTS.md optimization results: my arXiv searches found none [U, absence of evidence]).
- Cost-aware Pareto: report (pass-rate CI, cost CI) with Pareto flags only for configs whose pass-rate difference is inside the equivalence margin; otherwise show "dominated / not dominated / undetermined".

### 4.5 Cost of one full ablation: N=30 tasks x 8 configs x 3 repeats = 720 runs [U-calc, assumptions explicit]
Token profile per Claude Code/Codex run (M tokens): low = 0.8 cache-read + 0.06 uncached/cache-write + 0.025 output; mid = 3.0 + 0.15 + 0.05; high = 8.0 + 0.3 + 0.10. (Typical coding-agent runs are cache-read dominated; 40-80 turns at 40-80k context; the mid case is my estimate, not measured; replace with measured usage in kill-risk 1.) Prices Dec 2026 [V]: Sonnet 5.5 $2 in / $2.50 5-min cache write / $0.10 read / $10 out; Opus 5.5 $4 / $5 / $0.20 / $20; Fable 5.2 $8 / $10 / $0.20 / $40; Haiku 5.5 (<=100k prompt) $0.10 / $0.125 / $0.01 / $0.50 (prompts >100k pay $0.50 / $0.05 / $2.50, which most agent runs exceed after a few turns, so the Haiku row is a lower bound); OpenAI standard: gpt-6.2-sol $2 / cached $0.10 / $10, gpt-5.6-sol $5 / $0.50 / $30, gpt-6.2-astra $8 / $0.40 / $40, gpt-5.3-codex $1.75 / $0.175 / $14. Batch API 50% off exists but is not usable for interactive agent loops (Managed Agents explicitly excludes it [V]).
Cost per run (low / mid / high) and per 720-run ablation:
- Sonnet 5.5: $0.48 / $1.18 / $2.55 -> $346 / $846 / $1,836
- Opus 5.5: $0.96 / $2.35 / $5.10 -> $691 / $1,692 / $3,672
- Fable 5.2: $1.76 / $4.10 / $8.60 -> $1,267 / $2,952 / $6,192
- gpt-6.2-sol: $0.45 / $1.10 / $2.40 -> $324 / $792 / $1,728
- gpt-5.6-sol: $1.45 / $3.75 / $8.50 -> $1,044 / $2,700 / $6,120
- gpt-5.3-codex: $0.59 / $1.49 / $3.33 -> $428 / $1,071 / $2,394
- Haiku 5.5 (lower bound): $0.03 / $0.07 / $0.17 -> $20 / $53 / $121
Add: sandbox $30-120; one-off task mining + env build + oracle validation (tokens for task-statement rewrite and any RepoLaunch-style setup) ~$50-300 + engineer time on customer side; LLM judge not needed if tests are the oracle. The 30% tokenizer expansion for Claude 4.7+ [V] is already inside measured usage if usage is measured, but not if a cost is projected from older-model traces.
So a customer pays roughly $0.4k-$3k per full ablation on one frontier model (mid-case Sonnet $0.85k, Opus $1.7k), i.e. $1-5k to compare two model families. Re-run "on every model release" at ~1 release/month/vendor = $10-40k per year in API spend [U-calc] against a result whose accuracy MDE is ~15 pts. Customer pain claimed is token spend; if the customer's coding-agent bill is $50-500k/yr, an audit that finds "drop the 60k-token MCP schema, +0 detectable accuracy change, -25% cost" pays back, but only if the customer has non-trivial spend [U].
Successive-halving schedule on cost-only metrics (80 runs stage 1, 4 configs x 20 tasks x 2 repeats stage 2) cuts to ~45% of full [U-calc]; saves ~$400 mid-case, not a business.

## 5. 2026 research that supports / undermines (all verified on abstract unless noted)

Supports the need and the cost angle:
- 2602.11988 Evaluating AGENTS.md [V]: no gain, +20% cost, evaluate before deploying.
- 2611.09802, 2610.30571, 2611.29916 (2.2% path errors; 18% of dependency rules broken at write time), 2611.02383 (3,387 files, 16.1% divergent sections), 2610.31715 (26.3% of 22,854 repos have agent instructions; 74.0% of directives give no reason), 2611.13709/2611.04367 (adherence is uneven; wording matters), 2610.11007 (subset beats everything): context files are widely deployed, unvalidated, and often stale. [V]
- 2610.34425 CTXAgent (-34%/-49% cost at equal success), 2611.07595 Evolver (-24% tokens), 2608.23992 SCOUT (MCP schema 70% of context), 2610.34763 (context policy changes calls by 35.7%).
Undermines rigor/feasibility:
- 2607.27250 [V]: small, null results, only bounds.
- 2611.33943 [V]: skill-lift measurement is noisy, grader dependencies inflate lift, and OpenHands injected 48 built-in skills into 155 of 184 "with-skill" trajectories (i.e. config contamination: the treatment was not cleanly applied; your harness must verify load via system/init and audit trajectories).
- 2611.08666, 2611.38385, 2611.39847, 2610.38392 [V]: variance, discordance, masking, winner's curse.
- 2611.22017 SkillBuffBench [V abstract]: a benchmark for skill contribution across harnesses/models/memory exists as a work in progress, no results, so the community has not solved this measurement.
- No 2026 arXiv paper found on automatic AGENTS.md/CLAUDE.md optimization for coding agents with a verified oracle [U; two searches returned nothing]; adjacent: GEPA-based optimization papers (2610.37651, 2610.36774, 2611.23588) are on non-coding benchmarks. This is both a research gap (opportunity) and a warning that nobody has shown the optimization works on real-repo coding tasks.
Competition (verified/semi-verified): Tessl "Evals" runs each scenario twice by default, baseline (context files stripped) vs with context, on your repo; repo evals in beta [S via search; Tessl docs]. So the basic "does my context file help" A/B on your own repo already exists; H1's remaining edge is multi-config statistics, cost Pareto and CI integration, which are thin. I did not find Vercel agent-eval details [U].

## 6. Concrete 30-day MVP for two engineers

Week 1 (Engineer A: tasks; Engineer B: runner)
- A: miner: `git log --merges/PR API` -> candidates (touches src and tests, <=10 files, <=600 changed LOC, no binaries); split test patch from src patch; checkout base. Environment = customer-provided Dockerfile/devcontainer/CI image + per-task incremental dep install (no auto env builder). Validation: run F2P tests 3x at base+test-patch (must fail) and 3x at merge (must pass), keep stable sets; reject service-dependent repos at intake. LLM task-statement rewrite from PR title/description/linked issue with a rubric (spec must name new public interfaces the tests need).
- B: runner skeleton: one container per run; overlay mechanism for config = directory of files (CLAUDE.md, AGENTS.md, .claude/skills, mcp.json, settings.json) plus CLI flags; start from Harbor (Apache-2.0) if its Claude Code/Codex adapters fit, else a ~500-line Docker runner using `docker run` + `claude -p --output-format stream-json` / `codex exec --json`.
Week 2
- A: oracle hardening: strip test files, reinit `.git` single commit, restore history only at scoring; egress allowlist to the model API and registry proxy; verify no network to the host that holds the repo; transcript leak classifier (regex + LLM) for git log/show, curl/gh/web to upstream.
- B: adapters + accounting for Claude Code and Codex only; parse `system/init` to assert the requested MCP servers/skills/plugins/model/effort actually loaded (`mcp_server_errors`, `plugin_errors`), record CLI version, cost and token fields (Claude `total_cost_usd`, per-model usage; Codex `turn.completed.usage`), wall time, turns; hard caps (`--max-turns`, `--max-budget-usd`, timeouts).
Week 3
- Stats module: task-level paired bootstrap (cluster by task), Holm over pre-registered contrasts, MDE calculator from measured tau^2/v, TOST equivalence with user-set margin, log-ratio cost CI, held-out split, explicit "inconclusive (MDE=x pts)" output. Pre-registration file (configs, metric, margin) hashed before any run.
- Pilot on an OSS repo with permissive licence and an internal pilot repo; measure real discordance and token profiles.
Week 4
- Report generator (markdown/HTML): per-config pass, cost, time, Pareto flags, equivalence verdicts, leakage audit summary, per-task table; GitHub Action wrapper (manual trigger + scheduled re-run with budget cap and cost quote before run); one design-partner run.
Cut (do not build): Gemini CLI/Cursor CLI/OpenHands adapters (Cursor usage fields unverified [S]; Gemini stats not itemized [V]); automatic env building for arbitrary repos; Shapley/bandit/Bayesian optimization; automatic AGENTS.md rewriting (GEPA-style) because overfitting at N=30 is likely; LLM-judge quality scoring; trace-replay for non-coding agents; UI; rule-level attribution below the "block" level (limit to <=5 pre-defined blocks: context file on/off, skills on/off, MCP set A/B/none, model, effort).

Reusable OSS (licences): Harbor Apache-2.0 [V]; mini-swe-agent MIT [V] (>74% SWE-bench Verified per README, bash-only; useful as a model-agnostic baseline agent and as a reference for cost tracking, though its README does not mention cost tracking); Inspect AI MIT [V] (README read did not state agent-bridge/sandbox/epoch features; check docs [U]); OpenHands MIT [V] (separate SDK repo; check for non-MIT enterprise dirs [U]); SWE-agent/SWE-smith license not verified (the page 404'd) [U, believed MIT]; SWE-bench harness, RepoLaunch license, devcontainers, nix: not verified this session [U].

## 7. Ranked kill-risks with cheapest 7-day tests

1. Statistical power makes the headline result "inconclusive" for almost every question (MDE ~15 pts at N=30,K=3). Kill/pivot if, on measured data, MDE at N=30,K=3 > 12 points for pass rate AND cost-ratio CI half-width > 20%. 7-day test: take ~40 SWE-bench-Live/SWE-rebench V2 tasks (public, prebuilt images) on one repo family, run the same config 5x with Claude Code on Sonnet 5.5 and Codex, measure per-task variance, discordance between two identical-config replicates, and cost SD; recompute N, K tables. Cost ~$250-600 [U-calc: 40x5x2 agents x $0.5-1.2].
2. Task yield too low on real customer repos (< 3% of merged PRs valid, so <30 tasks). 7-day test: run the miner+validator on 3 repos (one OSS, two partner repos incl. a monorepo); report funnel counts per stage; kill if <25 stable F2P tasks from 12 months of PRs on 2 of 3 repos. Cost <$200 plus compute.
3. Environment build failure on customer repos (services, secrets, monorepo, old toolchains). 7-day test: take 10 prospect repos' CI definitions; count how many yield a container where the full test subset passes at HEAD and at 3 sampled historical commits; kill if <40% succeed with customer-supplied Dockerfile in 2 hours of effort each. (Published auto-build rates 59-86% on benchmark repos [V] are an upper bound.)
4. Leakage invalidates results (git, web, MCP fetching the PR, config written after the fact). 7-day test: run 30 tasks with and without strict isolation (single-commit .git, egress denied, tests stripped); compare pass rate and audited-leak share; Cursor saw 9-14 point drops [V] on frontier models; kill/narrow to private repos only if the OSS-repo gap >10 pts and unfixable. Also test an MCP-GitHub config to see whether it fetches the PR.
5. Treatment not actually applied or confounded by auto-loaded config (OpenHands injected 48 built-in skills into 155/184 with-skill trajectories [V]; Claude Code auto-loads user/project settings unless isolated). 7-day test: for each config assert via `system/init` and transcript greps that exactly the intended skills/MCP/rules were loaded and used; measure how often a rule or skill is invoked at all (a rule never read can't matter).
6. ToS/auth/rate-limit friction (subscription auth forbidden for third-party products [S]; org rate limits). 7-day test: run 100 parallel runs under one org API key on customer-like tier; log 429s; read the customer's Anthropic/OpenAI terms; confirm Bedrock/Vertex path works for Claude Code. Kill if realistic concurrency <10 on target customers' tiers.
7. Commodity/absorption: Tessl repo evals already do baseline vs with-context on your repo [S]; model/IDE vendors can ship `/doctor`-style advice; ETH-type finding ("context files don't help, cut them") makes the high-value answer one-off (delete the file) rather than recurring. 7-day test: 8 calls to heads of dev productivity: what would they pay for a $1-3k per-run "config audit" and would they re-run monthly; kill if <3 of 8 would pay $5k+/yr.
8. Winner's curse / overfitting in config search at N=30 (half of accepted gains within noise [V]; gates at 40-task batches deleted safeguards [V]). 7-day test: simulate with measured variances: pick best of 8 null configs on 30 tasks, evaluate on 30 held-out; expect ~+10 pts apparent winner gain and 0 held-out; confirm the tool's held-out split and Holm correction suppress false recommendations (false-positive rate <=5%).
9. Config drift / tooling instability (CLI versions change weekly; `--bare` becoming default; models re-priced; tokenizer +30%). 7-day test: re-run the same 10 tasks on two CLI versions a week apart with identical config; measure shift; kill the "continuous re-evaluation" promise if version-to-version shift exceeds the effects being measured.

## Final calls
- FEASIBLE-NARROWED. Buildable in 30 days: mining + validation with customer-supplied environments, leakage-hardened runner for Claude Code and Codex, paired statistics that print MDE and equivalence bounds, one cost-focused report.
- Not rigorous at N=30: any per-rule claim, any ranking of configs whose pass rates differ by <~12-15 points, Shapley attribution, automatic search. Not feasible in 30 days: general auto env building; MCP ablation without a time-travel/egress design; continuous re-evaluation that survives CLI/model drift.
- Cheap? Per full ablation $0.4-3k API (Sonnet-class mid $0.85k, Opus-class $1.7k) + <$150 sandbox; the expensive part is valid tasks (yield 3.5-6.5% of PRs), not tokens.
- Tag note: all numbers in Section 4 are [U-calc] from stated assumptions (tau^2, v, d, token profile); replace with measured values from kill-risk 1.
