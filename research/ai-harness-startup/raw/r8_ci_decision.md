# Investment committee score for Triage CI

[U] 51.5/100, below the 55-point commitment threshold. Use the fallback rule and compare one final discovery round against this score. Ratings are cofounder judgments on a 0–10 scale. Weights follow [score.py](score.py).

| Dimension | Weight | Rating | Basis |
|---|---:|---:|---|
| Pain | 15 | 7 | [V] Anthropic describes 25× CI job growth. [Engineering account](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic) |
| WTP | 15 | 4 | [V] Datadog publishes a committer-based price for a broader bundle. [Pricing](https://www.datadoghq.com/pricing/) |
| Technical differentiation | 10 | 4 | [U] Compare actual invoice savings against the best free baseline for each repo. A customer can reproduce this analysis. |
| Market | 10 | 6 | [U] All expensive test suites are prospects in principle. The number of qualified pytest accounts is unknown. |
| Whitespace | 10 | 2 | [V] Commercial selection already includes simulation and historical data. [Develocity](https://docs.develocity.ai/2026.3/guides/predictive-test-selection/) |
| Timing | 10 | 8 | [U] Autonomous changes can raise CI frequency even as runner prices fall. |
| Feasibility | 10 | 8 | [U] A local plugin and advisory GitHub Action fit two engineers in one month. |
| Moat | 10 | 3 | [U] Test lineage and shard-aware scheduling can retain customers, but incumbents own equivalent telemetry. |
| CAC | 5 | 4 | [U] Public workflows reveal fit. Private invoices and installation require buyer cooperation. |
| VC | 5 | 4 | [U] Material expansion beyond pytest and small plans is required; a platform outcome is speculative. |

[U] The higher feasibility and technical scores relative to the independent reviews credit a local-only prototype and the ability to account for shard costs. The paid test must beat existing alternatives including pytest-testmon. A tie on net savings favors the incumbent.
