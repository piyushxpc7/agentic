# 07 — Rejected Theses (with reasons)

Scores are from `06_startup_opportunity_scoring.md`. Rejection is for missing defensible differentiation or missing evidence of payment, not merely because competitors exist.

| Thesis | Score | Rejection reason (evidence) |
|---|---|---|
| T03 Horizontal undo for agents | 47.5 | Undo is impossible for the effects that matter most (sent email, executed payment). Existing undo projects have ~0 traction (Revoco 1 star, Revert Labs 0). No buyer found. The useful part, reversibility classification, is absorbed into T02. |
| T10 MCP security gateway | 48.0 | Most crowded category: Runlayer ~$41M, Obot $35M, Arcade $72M. Cloudflare GA Sep 2026. Kong, Apigee, AgentCore, Docker and Agent 365 all ship MCP governance. |
| T11 Agent FinOps | 48.5 | Pain is real (Bain CFO 77%), but limits are bundled by the model providers and LiteLLM. Vendors are consolidating (Portkey bought by Palo Alto Networks, Helicone by Mintlify). Low moat. |
| T17 Agent memory | 45.5 | Google Memory Bank GA. Mem0, Zep and Letta are funded. Model context growth erodes it. Becomes less important as models improve, which fails the core criterion. |
| T18 Context compaction service | 41.0 | A model and harness feature (the labs ship compaction natively). Obsolescence risk. |
| T30 Durable execution for agents | 47.5 | Temporal ($12.55B valuation) has a GA OpenAI Agents SDK integration. Restate, Inngest and DBOS are funded. Rejected as a standalone; T02 sits *above* durable execution and is complementary to it. |
| T06 Capability-token runtime authorization | 54.0 | Strong research (AgentCap, ChainCaps), but buyers are CISOs served by Zenity, Noma, Agent 365 and AgentCore Policy. ChainCaps shows effectiveness depends on manifest quality (27.3% blocked with naive manifests), so services-heavy. Lightweight permits are folded into T02. |
| T07 Agent identity/delegation protocol | 51.5 | A standards game dominated by Microsoft Entra Agent ID, Okta and Google. Two founders cannot win a protocol war. |
| T08 Signed mandates for agent payments | 47.0 | Agentic commerce is 0.4% of e-commerce (Bain). Protocols are controlled by Stripe, Google, Visa and Mastercard. Too early and too incumbent-led. |
| T04 Consequence-aware approver for coding agents | 53.5 | Caper is excellent research, but the coding-agent vendors own the approval UX and ship classifiers. High subsumption risk. |
| T05 Sandbox checkpoint/restore | 49.0 | Sandboxes are crowded (E2B, Daytona, Modal ~$300M run-rate company-reported, Cloudflare, Vercel). C/R is a feature for them. |
| T22 Transactional agent OS (Aegis-style) | 50.0 | Same as T04/T05: it lives inside the coding-agent / sandbox surface. |
| T21 Multi-agent concurrency control | 47.0 | Interesting (TomasuLLM) but niche today. A feature of orchestrators. |
| T09 Jepsen-for-agents | 56.0 | No evidence anyone pays for certification. Retained as T02's open-source distribution wedge, not a company. |
| T13 Formal runtime monitors | 49.0 | Maat v2 retracted its v1 headline gains. 37% of governed halts were false alarms. Too immature for production buyers. |
| T14 TDAD agent CI | 48.5 | Eval/CI vendors crowded and consolidating (Arize→Dynatrace, Galileo→Cisco, Traceloop→ServiceNow). |
| T15 Benchmark integrity auditing | 45.0 | Tiny market (labs and benchmark authors). |
| T16 Static verification of agent graphs | 44.0 | Few buyers. Agents are increasingly unstructured loops, not static graphs. |
| T19 Skill mining from traces | 52.5 | Plausible, but the labs and observability vendors hold the traces. Data access is hard for outsiders. |
| T23 Tamper-evident receipts (standalone) | 50.0 | The compliance pull is deferred (EU AI Act high-risk obligations moved to Dec 2027 / Aug 2028). Folded into T02 as a feature. |
| T24 Agent-error insurance data | 48.0 | AIUC ($40M) is the incumbent. Needs insurer relationships the founders lack. |
| T25 Agent inventory/sprawl | 48.0 | Agent 365, Entra and Zenity cover it. CISO sales. |
| T27 Browser-agent reliability infra | 48.5 | Browserbase and Browser Use are established. Computer-use reliability improves with models. |
| T28 ERP context layer | 52.5 | Plausible, but needs ERP partner access. Overlaps with ERP vendors' own MCP servers. |
| T29 A2A commerce escrow | 42.0 | No market yet. Speculative customer behaviour. |
| T12 Standalone finance pre-post verifier | 54.0 | Merged into T02. Alone it is a feature that funded finance-agent companies (Basis, Rillet, Ramp) build in-house. |
| T01 Horizontal effect ledger | 59.0 | Not rejected technically. Rejected as a go-to-market (no defined buyer). It is T02's expansion path. |
| T26 Risk-scored review triage | 56.5 | Shortlisted, then lost the adversarial pass (vague budget owner; eval vendors adjacent). |
| T32 Blast-radius for coding agents on infra | 58.5 | Shortlisted, then lost (inside the coding-agent vendors' and cloud IAM's product surface). |
| T20 RL environments from SaaS simulations | 60.5 | Shortlisted. Under red-team review; see 11. |

## Later adversarial decisions

[S] Scores and findings below reproduce the branch handoff in [13_final_decision.md](13_final_decision.md). They refer to the specific proposals evaluated.

| Proposal | Score | Deciding objection |
|---|---:|---|
| Portal-Link | 46 | [S] Hosted login and session reuse overlap Kernel and Browserbase. [Review](raw/r6_portal_link_redteam.md) |
| AI bill audit | 47 | [S] Vaudit sells reconciliation. Recovery revenue depends on unusually large eligible spend. [Review](raw/r7_ai_bill_audit.md) |
| Undo layer | 45 | [S] Sending and settling introduce irreversible effects outside the adapter. [Review](raw/r7_reversible_write.md) |
| Mixed-fleet coordination | 45 | [S] Free coordination tools and native planning weaken pricing power. [Review](raw/r5_d1_mixed_fleet.md) |
| Session continuity | 27 | [S] Free converters and native import compete for the same workflow. [Handoff](13_final_decision.md) |
| Settle | 43.5 | [S] Ambiguous outcomes depend on each provider's recovery contract. [Handoff](13_final_decision.md) |
