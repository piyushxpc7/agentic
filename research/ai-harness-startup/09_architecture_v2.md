# Triage CI architecture

[U] Run a pinned pytest plugin and GitHub Action on customer runners. An initial full run records test node IDs, coverage contexts, durations, changed-file hashes, merge base and environment fingerprint. Persist a compact, versioned index in the customer's CI storage. Send only opt-in aggregate minutes, costs and outcomes to a reporting service. A pilot can deliver the report locally with no external service.

[U] On each PR, map changed lines/files to historical test dependencies, include changed tests and prior failures, then pack selected tests across the configured shards by estimated duration. Run the full suite for missing indexes, new or untracked inputs, fixture/config/lockfile changes, schema changes or incompatible environments. Scope caches by trusted base commit and environment. Permit only trusted base runs to publish the index used for subsequent PRs.

[U] Phase one records the proposed selection before full-suite results arrive. Compare identical commits against path filtering, pytest-testmon and the existing workflow. Reconstruct actual job-level billing, instrumentation, retries, full merge runs and idle shards. Report cash savings separately from time to first actionable failure. Under a fixed contract, report cash savings only when the customer can shed paid capacity.

[U] Phase two enables opt-in selected PR feedback with the full suite still required at merge. Sample full runs on PR heads after rollout to capture skipped-test outcomes; a merge run can contain several PRs. On a missed confirmed regression, revert that repository to full PR runs pending diagnosis. Flakiness labels prompt investigation and never independently suppress tests. No model training or purchased datasets.

[U] A small control cohort cannot establish high recall. Zero missed regressions among 30 independent genuinely failing changes still permits a roughly 9.5% one-sided 95% upper bound. Track failing changes as the denominator and publish uncertainty. [Engineering review](raw/r8_ci_engineering.md)
