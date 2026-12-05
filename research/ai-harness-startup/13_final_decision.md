# 13 - Final decision (iteration 3, session 1): honest state

## What the user asked
ONE startup two India-based engineers can build. Countersign is excluded.

## What the evidence says
Seven rounds, ~100 hypotheses/ideas, red-teamed with independent subagents. Final scores (weighted rubric, 0-100):

| Candidate | Pre-red-team | After red-team | Why it fell |
|---|---|---|---|
| Countersign / state verification (T34) | 56.5 | user-rejected | Pruvz occupies; excluded |
| Settle (exactly-once) | 68 | 43.5 | Exactly-once is a provider-contract matter (LIMBO) |
| Harness Ablation Lab (H1) | - | closed | Oracle real, but task scarcity, low power, leakage, Faros/RELAI/Tessl/GitHub |
| Mixed-fleet coordination (D1) | 63 | 45 | Vendors plan own agents; OSS fills neutral niche; footprint prediction unproven; weekend build |
| Cross-vendor session continuity | 61 | 27 | OSS converters, Codex importer, no WTP |
| Portal-Link (logged-in web) | 65 | 46 | Kernel/Browserbase ship consent link + re-auth + TOTP at $0 per connection; Keet (YC) |
| AI bill audit | 57 | 47 | Vaudit TokenAudit ($7.3M seed) sells it; error claim disputed; $500/mo needs ~$57K/mo spend; reasoning tokens unverifiable |
| Undo layer for agent writes | 60 | 45 | Harmful writes not invertible; approvals native; free OSS |
| **CI / test selection for agent-PR floods** | **62** | **NOT YET RED-TEAMED** | see below |

## The decision (provisional)
Build next: **CI and test-selection for agent-generated PR floods** (working name: "Triage CI"). It is the only candidate above 60 that has not been attacked, it has a free deterministic oracle (the repo's own tests), and its value scales with agent volume (Anthropic reports CI job volume up 25x in 6 months and a test-impact service hitting lag pages at 50,000 jobs [S, via D2]).

Known weaknesses already visible (not yet tested): Anthropic rebuilt its selector in-house in 3 weeks (labs build this themselves); Blacksmith, Depot, Namespace and Launchable are funded and established; it overlaps the excluded verification layer; no price evidence yet. Treat as a HYPOTHESIS, not a conclusion.

## Honest bottom line
No candidate has cleared red-team above 50. The absence of a clear winner is itself a finding: eval, replay, verification, auth, undo, billing and fleet-coordination layers are all occupied by funded or free competitors. The next session must red-team "Triage CI" with the same rigour; if it falls below 50, the right move is a time-boxed (2-week) demand test of the best remaining wedge instead of more discovery.
