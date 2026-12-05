# CI selection engineering challenge

[V] Anthropic reports 25× CI job volume in six months. A single engineer spent three weeks redesigning an existing deterministic service's result-processing architecture. That duration covers the redesign only. Anthropic already had package relevance, historical outcomes and an internal deployment. [Anthropic engineering](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic)

[V] Meta reported in 2018 that it caught regressions on over 99.9% of faulty changes while running roughly a third of transitively dependent tests in its environment. It trained on its own history. Meta also published a flakiness estimator and explains why failures following an environmental change can be deterministic. [Selection](https://engineering.fb.com/2018/11/21/developer-tools/predictive-test-selection/) · [Flakiness](https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/)

[V] The pytest-testmon plugin already records executed-code dependencies with Coverage.py, detects content changes and reruns previously failing tests. Its documentation describes carrying its data between CI jobs or using testmon.net. [testmon](https://www.testmon.org/)

[U] Agent authorship can identify prospects, but the observed diff, dependency graph and execution environment determine which tests a change can break. Restricting the product to agent PRs loses potential savings on human work. More autonomous agents can increase PR volume while simultaneously making internal selector maintenance cheaper. The lab case establishes both mechanisms.

[U] Per-repository labels accumulate slowly on rare failures and stop arriving for skipped tests. Contributors can rename tests and imports, generate code or introduce previously unseen dependencies. Keep a full-suite control sample, explicitly rerun environment/configuration changes, and treat missing or stale coverage as a full-suite decision. Sorting likely failures earlier has lower deployment risk than skipping tests and usually saves cash only when jobs are actually cancelled.

## 30-day feasibility

[U] One engineer can instrument pytest on a customer's own GitHub Actions runner. A second can implement a read-only report and a comparison against the customer's current path filters and testmon. Week 1 records snapshots, test IDs, coverage contexts and wall-clock timings. Week 2 produces a deterministic selection and full-suite fallback. Week 3 shadows live PRs, partitions results by time and compares policies on the same commits. Week 4 tests renames, dependency/configuration changes and missing data, then enables opt-in fast feedback with a full suite at merge. This yields a working single-stack product without training, plus an explicit cost for the merge gate.

[U] Track net billable runner minutes after instrumentation, control runs and retries, alongside median/p95 critical-path feedback and change-level confirmed regression misses. Simulate the real shard layout since dropping tests on an idle shard may save no wall time. Historic JUnit alone does not recover per-test coverage at the earlier commit. Keep the selected set fixed before observing each full-run outcome. Keep repeatable failures distinct from flaky or ambiguous outcomes. With zero misses in 30 independent genuinely failing changes, the one-sided 95% upper bound on miss probability is about 9.5% (1 − 0.05^(1/30)). A fortnight with few failing PRs cannot validate a high-recall safety claim.

[U] Hard engineering resides in reliable collection, fallback, and measuring counterfactual savings. An incumbent with test telemetry and a CI installation can copy this wedge. Customer-specific histories may aid retention, yet their value across tenants is unproven. A prediction model or flake score alone earns little moat credit.

## Independent underwriting

[U] Pain 7, WTP 4, TechDiff 3, Market 6, Whitespace 2, Timing 8, Feasibility 7, Moat 2, CAC 4, VC 3. Weighted total 48.0/100. The MVP scores for deployability. WTP and CAC reflect access to paid infrastructure and buyer trust; technical feasibility earns neither automatically. At $1,000 per month, $100M ARR needs 8,334 paying organizations; a larger ACV requires new product value and upmarket distribution. No independent evidence of that conversion is present in this review.
