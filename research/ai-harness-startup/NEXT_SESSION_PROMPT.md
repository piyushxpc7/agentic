> UPDATE: latest decision is research/ai-harness-startup/14_final_startup_choice.md (Offpeak). Read it first; it supersedes the Triage CI pick.

# Prompt for next session (paste as the first message)

You are continuing a research mission. Repo: piyushxpc7/agentic, branch claude/harness-research-1, directory research/ai-harness-startup/. Read 00_research_ledger.md (full history, decisions D1-D9), 13_final_decision.md and 07_rejected_theses.md first. Do NOT restart and do NOT revisit Countersign (user-rejected; Pruvz occupies it).

Goal (from the user): identify ONE concrete, differentiated, VC-fundable startup two India-based bootstrapped engineers can build: functional MVP in 30 days, first $500-2,000/month customer by remote outreach, no model training, genuine engineering moat, more valuable as agents get smarter. Act as technical cofounder who decides. Verified facts vs assumptions must stay separate; never fabricate.

State: after ~100 hypotheses, every red-teamed candidate scored <50 (Portal-Link 46, bill audit 47, undo layer 45, mixed-fleet 45, continuity 27, Settle 43.5). The only un-attacked candidate >60 is CI/test selection for agent-PR floods (62).

Tasks, in order:
1. Spawn Sonnet subagents to red-team "CI/test selection for agent-PR floods" hard: competitors (Launchable, Blacksmith, Depot, Namespace, Buildkite, Nx, Bazel, Gradle Develocity, Datadog CI, GitHub), lab absorption, price evidence, whether flaky-test/selection ML is a real moat, what a 2-person 30-day MVP is, first-customer path, $100M path. Score on the weights in raw/score.py.
2. If it scores >=55, commit to it and write the full single-startup deliverable (name + pitch, customer scenario, problem/why now, who pays, research-backed innovation, differentiation, architecture, 30-day MVP, first-customer plan, defensibility, $100M path, failure reasons, evidence vs alternatives) as 08_winning_startup_thesis_v2.md, 09_architecture_v2.md, 10_30_day_plan.md, 12_final_investment_memo_v2.md (keep old files).
3. If it scores <55, run ONE more discovery round on new angles (not eval/replay/verification/auth/undo/billing/fleet-coordination/session-continuity, which are occupied), then decide anyway; pick the highest scorer and attach a 2-week paid-demand test with a kill gate.
4. Update ledger, add rejected items to 07_rejected_theses.md, commit with trailers, push to claude/harness-research-1.
Tool notes: no rsync (use cp -r); SendMessage resumes subagents; verify arXiv IDs via the arXiv API; GitHub API reads via gh may be blocked.
