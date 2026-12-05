# Triage CI

[U] Give platform teams running pytest on GitHub Actions a fast first result on every pull request, and show what they would actually save by running fewer tests before merge.

[U] The buyer is a head of platform with a private, metered test workload. As an illustrative case, a SaaS team pays $10,000/month in variable runner charges, 60% of which funds selectable tests. A 40% net reduction in that portion yields $2,400/month. At $750/month the buyer keeps $1,650 before its own labor. Reserved capacity, faster runners, or a comprehensive merge gate can erase the gain.

[V] PostHog reports 21.64 million CI minutes in June and rising agent participation in its monorepo. It describes building selection internally. That validates load and illustrates the risk of targeting the largest buyers. [Operator account](https://posthog.com/blog/10k-prs-a-month)

[V] Meta published predictive test selection results in 2018. Datadog sells a test optimization bundle from $20 per committer per month on annual terms, and pytest-testmon already tracks executed dependencies. [Meta](https://engineering.fb.com/2018/11/21/developer-tools/predictive-test-selection/) · [Datadog](https://www.datadoghq.com/pricing/) · [testmon](https://www.testmon.org/)

[U] The proposed differentiation is a locally run comparison of selection policies under the buyer's actual shard layout, runner contract and merge policy. Choose which jobs to dispatch from the expected marginal savings, including cancellation and reruns. Start with all PRs in the eligible suite. Agent-origin labels help find high-volume prospects but convey little information about test dependencies.

[U] Defensibility would require sustained, measurable gains from per-suite dependency history, shard scheduling and integration into required workflows. Local execution limits cross-customer learning. If an existing plugin plus runner tuning delivers the same return, the wedge fails. The underwriting case and alternatives are in [the memo](12_final_investment_memo_v2.md).
