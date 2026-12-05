# Investment decision · December 5, 2026

**[U] Pick Triage CI for a two-week paid pilot. Pass on seed investment today.** Allocate two founders for 14 days with a $750 first-month offer. Commit the rest of the 30-day build only upon the [paid-demand gate](10_30_day_plan.md). The provisional 62 falls to 51.5; independent market, engineering and buyer reviews score it 47.5, 48 and 48.5. The cofounder score is a separate underwriting judgment, not an average. [Score breakdown](raw/r8_ci_decision.md)

[V] PostHog published its CI volume and its own effort to build selection. Anthropic's three-week example was a redesign of an existing selector. Free pytest dependency tracking and commercial predictive selection both predate this proposal. Agent adoption can increase the frequency of a costly job without changing the algorithm required to select its tests. [PostHog](https://posthog.com/blog/10k-prs-a-month) · [Anthropic](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic) · [testmon](https://www.testmon.org/) · [Launchable](https://help.launchableinc.com/features/predictive-test-selection/)

[U] The commercial wedge is to find avoidable dollars *after* applying the best available cheaper runner, native filters and dependency tracker. The buyer can evaluate a local pilot on a recent invoice. That gives the founders an inexpensive way to be wrong. [Ten-competitor comparison](raw/r8_ci_market.md) · [Buyer underwriting](raw/r8_ci_buyer.md)

## Why this candidate survives the final comparison

| Candidate | Decision score | Deciding evidence |
|---|---:|---|
| Triage CI | [U] 51.5 | [U] Operating accounts document spend drivers, adjacent pricing is public, and an invoice can falsify the sale within two weeks. |
| Tenant-sized PostgreSQL data for agent worktrees | [U] 43 | [V] Baseshift markets subset selection, masking and clones; Tonic already sells structured test data. [Baseshift](https://www.baseshift.com/postgres) · [Tonic](https://www.tonic.ai/pricing) |
| Tenant-aware third-party API job scheduling | [U] 43.5 | [V] Users specifically request throttling from their job platform; Inngest documents tenant-aware flow control. [Requests](https://feedback.trigger.dev/p/rate-limiting-on-v3) · [Inngest](https://www.inngest.com/docs/durable-execution/flow-control/multi-tenancy) |
| Previous red-teamed proposals | [S] 27–47 | [S] Portal-Link 46, bill audit 47, undo 45, mixed-fleet 45, continuity 27, Settle 43.5. Harness Ablation Lab closed without an investable score. [Prior decision](13_final_decision.md) |

[U] The two round-nine scores adopt the respective engineering and buyer reviews. A second reviewer scored the database proposal 41.5. Earlier unchallenged screening scores do not supersede later adversarial decisions. [Data market](raw/r9_data.md) · [Data engineering](raw/r9_data_engineering.md) · [Quota](raw/r9_quota.md)

## Scale and failure conditions

[U] Start at $9,000 annualized per suite-owning team. At that price $100M ARR takes 11,112 accounts. A possible expansion sells organization-wide scheduling across languages, merge queues and runner pools. An illustrative mix of 2,000 organizations at $20,000/year and 600 at $100,000/year totals $100M. At a threefold buyer return the larger contract requires $300,000 in annual net avoidable spend before our fee. At 24% savings the buyer needs $1.25M of eligible annual spend. The count of reachable buyers at these spend levels and the conversion to organization-wide contracts remain unverified. This is the principal reason to pass on financing.

[U] The other failure modes are loss of trust after a skipped regression, savings consumed by control runs, cheap runners compressing margins, local histories providing little cross-tenant advantage, and engineering teams implementing the free baseline themselves. Record costs and missed failures at the change level. Two paid pilots would justify the MVP; retention after invoice reconciliation and repeated wins against bundled alternatives would be needed to revisit defensibility.
