# Collection log, set C (run 2026-12-05)

Method: arXiv API (export.arxiv.org, sortBy=submittedDate, max 100/query, all: AND-terms). Abstracts read from API results. WebSearch/Semantic Scholar not used (arXiv API sufficed). Only IDs starting with 26 kept.

## Queries (28), results returned / with 26xx ID
1 MCP server security 100/96; 2 Model Context Protocol tool poisoning 36/23; 3 prompt injection defense tool-using agents information flow control 8/7; 4 CaMeL capabilities LLM agents prompt injection 7/5; 5 least privilege LLM agents permissions 7/7; 6 agent identity authorization OAuth delegated 8/6; 7 agent-to-agent protocol A2A 100/78; 8 agent interoperability protocol 100/75; 9 agent payments protocol commerce 16/16; 10 data exfiltration LLM agent 78/55; 11 policy enforcement guardrails agent actions runtime 5/4; 12 human-in-the-loop approval agent actions 24/22; 13 audit accountability autonomous agent actions 22/16; 14 capability tokens delegation AI agents 13/12; 15 dual LLM prompt injection isolation 11/8; 16 agent communication protocol security 100/78; 17 Model Context Protocol infrastructure 100/86; 18 indirect prompt injection agents benchmark 100/89; 19 agent sandbox permission system coding agent 11/10; 20 verifiable credentials AI agent identity 28/20; 21 OAuth 2.0 AI agents authorization 7/4; 22 information flow control LLM agent taint tracking 4/4; 23 agent audit log tamper-evident accountability 7/7; 24 A2A protocol agent card security 8/5; 25 agentic commerce protocol AP2 x402 4/4; 26 tool poisoning attack LLM agent 80/61; 27 human oversight agent approval fatigue 2/2; 28 policy as code LLM agent guardrails enforcement 0/0.

## Counts
- Discovered (unique 26xx IDs): 620
- Screened (title keyword filter, 363 titles reviewed manually, plus 43 new from round 2): ~400
- Excluded: ~335 (off-topic e.g. IoT/RAN/medical/generic benchmarks, surveys of general agent topics, pure attack/benchmark papers with weak tie to listed topics, duplicates of themes already covered; no 25xx IDs were kept)
- Included: 65 (all arXiv preprints; venue status unknown beyond preprint)

Caveats: arXiv API gives no institutions (marked unknown). Result figures only from abstract text I saw (many abstracts were truncated at ~900 chars in my view; "unknown" used then). code_license not checked. Commercialization/product cells are my assessments, not paper claims. Some arXiv IDs seen (e.g. 2608-2612) exist in the API as returned; I did not independently cross-verify beyond the API record.

## 8 most commercially important
1. AIP (2603.24775): Invocation-Bound Capability Tokens give verifiable, attenuable delegation across MCP and A2A, filling the identity gap (all ~2,000 scanned MCP servers lacked auth). That maps directly onto an agent IAM product. Reference implementations exist, easing adoption.
2. AGENTCAP (2611.00729): Wraps MCP with short-lived, budget-bounded capability tokens, separating action choice from authority. That is a sellable gateway/runtime broker. It addresses the dominant enterprise concern, injection leading to unauthorized effects.
3. Execution-Bound Authorization (2612.00103): Single-use per-call permits plus signed receipts close the authorization-execution substitution gap. Delivers both enforcement and audit evidence. Fits regulated-industry buyers.
4. ChainCaps (2605.26542): Drop-in MCP proxy stops permission laundering across tool chains without changing agents or servers. Low integration friction. Directly competes in the agent-gateway market.
5. Mandato (2608.14074): Governance proxy enforcing signed mandates on MCP calls with evidentiary logs. Combines policy, authorization and audit. Strong compliance angle.
6. Caper (2610.40753): Consequence-aware approval via snapshot sandbox cuts harmful outcomes to 6.7% vs >=14.8%. Improves coding-agent permission UX and safety. Productizable in IDE/CLI agents.
7. AARM (2602.09433): Open spec for runtime action interception, policy evaluation and tamper-evident receipts. Defines a category (action firewall) vendors can implement. Standards-friendly.
8. Beyond the Mandate / AP2 analysis (2608.23858) and related payment work (A402 2603.01179, 2609.00060): Agent payments are an emerging revenue market and security gaps in AP2/x402 create demand for verification middleware. Formal and runtime analyses de-risk launches. Related items give wallet-side checkers and atomic settlement.
