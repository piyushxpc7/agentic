# CI selection under agent PR load, buyer red team

[U] Decision: 48.5/100. Pain is visible and sometimes severe. The addressable budget belongs to teams that already buy runners or employ engineers who can implement selection. The open commercial question is how often a reachable buyer finds a second vendor preferable.

## What buyers actually did

- [V] PostHog reported 1,441 PRs in January and 4,725 in June 2026, 21,643,653 June CI minutes on Depot, and an increase from around 20% to 70% of monorepo PRs opened by agents in four months. It described building AST-based selection internally. Its headline 10,000 PRs was a goal. This is one operator’s account, with no disclosed standalone selector contract. [PostHog](https://posthog.com/blog/10k-prs-a-month)
- [V] XFA describes a small Lambda/S3/Athena service linking changed files to failed tests and publishing results back from CI. It runs a subset on PRs and the complete suite in the merge queue. Its workflow excerpt shows what another buyer could copy. Internal absorption extends beyond labs. [XFA](https://xfa.tech/blog/how-we-cut-our-ci-time-without-testing-less)
- [V] Datadog lists Test Optimization at $20/$24/$29 per active committer per month across its pricing columns. The product includes impact analysis. At the lowest list rate 25 committers correspond to $500/month, 100 to $2,000/month. These are list-price equivalents for a broader bundle. [Rate card](https://www.datadoghq.com/pricing/list/) · [Scope](https://docs.datadoghq.com/cicd/features/test_impact_analysis/)
- [S] Launchable names Manba as a user motivated by faster releases. The vendor gives no contract amount on this page. [Vendor FAQ](https://help.launchableinc.com/features/predictive-test-selection/faq/)
- [U] The evidence above supplies neither first-party willingness to pay an unknown two-founder team nor a verified number of buyers with both enough addressable spend and a desire to outsource.

## Economics and first customer

[U] Target a head of platform at a developer-tools SaaS company that pays for private GitHub Actions workloads, has one expensive pytest suite, and owns the runner invoice. Start with public engineering posts about CI queues and hiring posts for developer productivity engineers. Public repository timing can identify patterns, but seek an opt-in invoice export to qualify billable private work.

[U] Example underwriting assumption: $10,000/month in variable runner charges × 60% selectable tests × 40% measured reduction after full merge runs = $2,400/month gross avoided. A $750/month subscription leaves $1,650 before customer overhead. At $2,000/month total spend the same savings are only $480. At fixed reserved capacity the immediate cash saving may be zero. Measure billed runner-minutes and end-to-end PR time separately; avoid adding shadow-run cost savings before enforcement.

[U] Two-week commercial test: founders manually qualify 40 distinct firms, reach a named owner remotely with a repo-specific observation, seek 8 budget conversations, 3 permissioned redacted CI exports and 2 independent prepaid first months at $750 each. Share an invoice-backed projection against cheaper runners, native path filters and merge-only full runs. Teams can run the parser locally. No promises of savings or omission of required merge checks. Kill on day 14 if fewer than two invoices are paid, regardless of meetings or verbal enthusiasm. No outreach or payments occurred in this review.

[U] At $750/month, $100M ARR requires 11,112 paying accounts. At $100,000/year it takes 1,000; preserving a buyer's 3× gross savings hurdle requires at least $300,000/year of avoidable variable spend per enterprise. At the 24% saving assumed above that means $1.25M of annual runner spend per customer. No sourced count of eligible accounts or demonstrated enterprise expansion rate supports either path. Enterprise migration, procurement and incident accountability would differ materially from the proposed first sale.

## Independent underwriting

[U] Scores are judgments on the repository's 0–10 scale. Pain 8 (operator examples); WTP 4 (budget adjacent and bundle rate verified, standalone new-vendor payment unknown); TechDiff 3 (XFA implementation visible); Market 5 (broad CI adoption, eligible segment unmeasured); Whitespace 2 (direct vendors); Timing 8 (observed PR growth); Feasibility 7 (one suite in shadow with complete merge gate); Moat 2 (repository-specific data and replicable fallback); CAC 4 (identifiable owners, bill inaccessible before contact); VC 3 (account math without a proven expansion channel). Weighted total 48.5. An inference reversal would require multiple qualifying prepaid buyers plus measured savings after baselines and full-suite safeguards.
