# 12 — Final Investment Memo: AI Harness Engineering Startup Search

Date: 2026-12-05.
Orchestration and judgment by Opus; collection and red-team by Sonnet subagents.
Workspace: `/home/user/harness-research/` (ledger: `00_research_ledger.md`).

---

## 1. Executive verdict

**No opportunity met the BUILD standard.** The best-looking thesis on paper was "Settle", an exactly-once settlement layer for finance agents, scored 68/100. It did not survive red-teaming.
- 7 of 7 independent reviewers rated it SERIOUS.
- A verified 2026 paper (LIMBO, arXiv 2609.29095) shows exactly-once is decided by the tool contract (idempotency keys), not the harness.
- QuickBooks, Xero, Stripe, Rutter, Codat and Merge already expose those keys.
- Its rescored total is 43.5.

**The strongest surviving opportunity is "Countersign"**, scored 56.5 and rated **VALIDATE FIRST**.
- It independently verifies what an AI agent actually changed in a system of record (starting with AP bills in QuickBooks/Xero). Only mismatches go to humans.
- It rests on converging evidence that agents' self-reports diverge from reality:
  - LIMBO: 90% false "success" on duplicated effects;
  - ERPBench: 85% of records saved, but the correct value in as few as 3%;
  - EnterpriseOps-Gym: best model 37.4%.
- The cost lands on human review (Bain: review time +~91%, secondhand) and on an unclosed controls gap (BCG: 42% expect autonomy, 5% have controls).
- **The decisive unknown is willingness to pay.** No buyer paying for independent agent-outcome verification was found.

The recommendation: a 90-day validation plan with hard kill criteria (doc 10). It costs the founders little and is designed to produce the first $500–2,000/month customer or a clean "stop".

## 2. Research coverage and methodology

**Papers:**
- 124+ arXiv API queries across 4 domain clusters, plus round-2 targeted checks.
- About 4,100 unique candidates with 26xx IDs were surfaced (A 971, B 614, C 620, D 1,897, overlapping).
- About 1,400 were title- or keyword-screened.
- **244 included** in `01_research_papers.csv`, deduplicated with 0 date violations.
- **17 read in full text** (`raw/deep_read_effects.md`).
- About 25 abstracts read and ID-verified directly by the orchestrator.

The rule throughout: an arXiv ID prefix of 26 is required, so papers first released in 2025 and revised in 2026 were excluded.

**Coverage limits (disclosed):**
- Collection relied mainly on the arXiv API.
- Google Scholar, ACM, IEEE and Semantic Scholar were not systematically searched.
- OpenReview and lab blogs were only lightly covered.
- Institutions and licences are missing for most rows. Licences were checked for the 17 deep-read papers.
- All 244 papers are preprints. No venue acceptance was verified.
- Most cells are abstract-derived.

**Consulting:**
- 58 sources from 2026 (`02_consulting_reports.csv`): Bain 18, BCG 12, McKinsey 9, Gartner 5, and others.
- McKinsey, BCG and Gartner pages blocked fetches, so those rows partly rest on search snippets and are flagged.

**Competitors:** 87 entries (`05_competitor_database.csv`).

**Red-team:**
- Round 1: 7 role agents plus 1 challenger check.
- Round 2: 2 agents.
- Independence is real for evidence gathering (separate searches), but all agents shared the same input files. No agreement was simulated.

## 3. Most important 2026 research breakthroughs (verified)

| Paper | Why it matters |
|---|---|
| LIMBO, "Where Does Exactly-Once Live?" 2609.29095 | Locates exactly-once in tool contracts. Proves verification alone is insufficient under late commits. Agents falsely claim success in 90% of duplicated episodes. This paper killed Settle and motivated Countersign. |
| Resume Means Resume 2608.03836 | TLA+-checked resume contract. Measured LangGraph 1.2.9, CrewAI 1.15.2 and pydantic-graph violating their own semantics. |
| Atomix 2602.14849 (Apache-2.0) | Progress-aware transactions for tool effects: bufferable / reversible / irreversible-gated. 0/500 irreversible leaks vs 400/500 for Saga. |
| Idempotency Is Not Recovery 2611.23353 | Ledger plus reconciliation: 0/200 vs 117/200 duplicate effects. Distinguishes dedup from recovery. |
| Caper 2610.40753 (Apache-2.0) | Approval on *observed* effects in a snapshot: 6.7% harmful vs ≥14.8%. |
| Aegis OS 2611.08516 (Apache-2.0) | Measured approval prompts on 45–57% of tool calls. A transactional workspace cuts prompts 90.7–97.9%. |
| AgentCap 2611.00729 / ChainCaps 2605.26542 (MIT) / EBDP 2612.00103 | Capability-based runtime authorization at the tool boundary. Large attack-success reductions on AgentDojo. |
| ERPBench 2609.17885 | State-grounded ERP evaluation: "saved" ≠ "correct" (85% vs as few as 3%). |
| EnterpriseOps-Gym 2603.13594 | Best model 37.4% on stateful enterprise tasks, graded by SQL state checks. |
| VerifierBench 2610.28679 | Automatic verifier generation is weak (10.6–62.1 normalized balanced accuracy). Templates must be engineered, not generated. |
| Maat 2609.34017 | Negative lesson: v1 governance gains were retracted in v2, and 37% of governed halts were false alarms. Governance claims need independent oracles. |

**Cross-cutting caveat:** most of these are single-team preprints with same-team oracles. None tests real SaaS providers.

## 4. Most important enterprise problems (McKinsey, BCG, Bain; full list in 03)
1. **ROI gap.**
   - McKinsey State of AI 2026 (n=1,719): ~37% report any EBIT impact.
   - Bain: 38% value-realization rate vs 52% for traditional automation.
   - PwC (n=4,454 CEOs): 56% saw no benefit.
2. **Controls lag autonomy.** BCG (n=1,330): 42% expect agents acting without approval by 2030, while 5% have the controls [snippet-sourced].
3. **Unbudgeted agent cost.** Bain CFO survey (n=150): 77% hit unexpected costs; 16% can forecast within 10%.
4. **Pilot purgatory.** Deloitte: 25% moved ≥40% of pilots to production. Bain: 7% run fully autonomous agents.
5. **Review bottleneck.** Bain: tasks +21%, review time +~91% (coding; secondhand).
6. **Data and integration.** Bain: 41% name it the top barrier.

Separation of evidence types: everything above is survey evidence. Trillion-dollar infrastructure figures (Bain $6T/yr by 2031; BCG $2.6T/yr) are requirement estimates and are irrelevant to startup TAM.

## 5. Research-to-market intersections
See `04_research_market_matrix.md`. The strongest intersection found was:

*Agents now write to systems of record* + *five 2026 groups converging on effect settlement* + *a controls gap*.

Red-teaming showed the settlement half is owned by provider contracts. The remaining, unowned half is **independent verification of outcomes against real state**. The research says this is needed (LIMBO, ERPBench) and hard to automate (VerifierBench). No production product was found doing it.

## 6. Top five opportunities (final ranking after red-team)

| Rank | Thesis | Final score | Status |
|---|---|---|---|
| 1 | T34 Countersign: templated, state-based outcome verification, one vertical workflow | 56.5 | VALIDATE FIRST |
| 2 | T33 Horizontal state-based outcome verification | 57 (independent agent) | Too broad: specs cost too much horizontally. Reach it only via T34. |
| 3 | T32 Blast-radius control for coding agents on cloud/DB | 58.5 (pre-red-team) | Lies inside coding-agent vendors' and cloud IAM's product surface. Not red-teamed in depth. |
| 4 | T26 Risk-scored human review triage | 56.5 (pre-red-team) | Vague budget owner; eval vendors adjacent. |
| 5 | T02 Settle | 43.5 (post-red-team) | DO NOT BUILD as a company. OSS or feature at best. |

T20 (RL environments) was scored 43 by an independent agent and rejected. 32 theses in total are in docs 06 and 07.

**Ranking caveat:** T32 and T26 were scored before any red-team and were not red-teamed in depth. Their totals are therefore not directly comparable with T34's post-red-team 56.5. T34 is ranked first because it is the only option whose objections were investigated and found not fatal.

## 7. The single strongest opportunity
**Countersign.** It independently checks what an agent actually changed in your system of record, and lets humans review only the exceptions. Full thesis in `08_winning_startup_thesis.md`.

## 8. Product demonstration
1. An AP agent processes invoice `inv-8812` ($14,200, vendor Acme, net-30) and reports "Bill created."
2. Countersign's read-only worker pulls the QuickBooks changes in that task's time window and finds two Bills tagged `inv-8812`.
   - One has the correct amount.
   - The other was created on a retry after a timeout, with GL account 6100 instead of 5000.
3. Rules applied:
   - exactly-one: FAIL;
   - field-equality (GL): FAIL;
   - claim-consistency: the agent said 1 bill, there are 2: FAIL.
4. It posts an evidence diff to the vendor's Slack exception queue. A human deletes the duplicate in 2 minutes, before payment runs.
5. On the other 940 tasks that week, all checks passed and nobody reviewed them.
6. The weekly report shows "97.8% verified-correct; 21 exceptions; 0 escaped." The vendor puts that report in its sales deck.

The figures in this example are illustrative, not measured.

## 9. Technical architecture
See `09_technical_architecture.md`.
- Customer-hosted, read-only worker; change capture; template DSL with deterministic invariants; three-valued verdicts (PASS / FAIL / NEEDS-REVIEW) for in-flight undecidability; signed evidence.
- The cloud holds no credentials.
- Out of the agent's request path, so no new point of failure.
- No model in the critical path, so it is independent of model providers.

## 10. Competitive landscape
- **Direct production competitors:** none found shipping. JanusState is a 0-star prototype; endstate is a PyPI package.
- **Adjacent and pre-production:**
  - state-aware test sandboxes: Arga ($10M seed), Veris ($8.5M), Archal (YC S26), Patronus ($50M);
  - eval vendors with state-check primitives: Braintrust stateful evals, LangSmith; Arize (acquired by Dynatrace for $915M), Galileo (acquired by Cisco).
- **Platforms:** Salesforce Testing Center, Copilot Studio, AgentCore Evaluations and ServiceNow AI Control Tower grade traces or LLM-judge outputs, not record state (absence of evidence; they could ship it).
- **Substitutes:**
  - the vendor's own SQL scorers;
  - human QA, including BPO (TaskUs AI Services grew 36% in Q1 2026).
- **Expected fast follower:** an eval vendor adding production state connectors within 6–12 months if demand appears.

## 11. Business model and distribution
- **Beachhead:** finance-agent vendors (estimated 50–150 software buyers [A]). Secondary: accounting firms running agents.
- **Pricing [A]:** OSS engine; $500/month for one template; $1.5–2k/month for multi-template plus shareable reports.
- **SOM [S]:** $0.4–1.4M ARR. **Not venture-scale alone.**
- **Expansion [S]:** more workflow templates → more systems of record → the neutral verification record behind outcome-based billing, audits and AI insurance. Speculative.
- **Distribution:**
  - founder-led outreach plus a free "agent accuracy audit";
  - an OSS engine;
  - published benchmark reports on agent accuracy across providers.

## 12. Venture capital thesis
- **For:**
  - state-grounded verification is a 2026 research front;
  - state-aware testing raised seed rounds (Arga, Veris);
  - evals consolidated at high prices, which signals strategic exits;
  - independence is a structural reason the product isn't built by the agent vendor or the model lab.
- **Against:**
  - "feature of Braintrust/LangSmith";
  - small beachhead;
  - no payment evidence;
  - weak moat in year 1.
- **Realistic outcome distribution:** most likely an OSS project or a small business. A tuck-in acquisition ($10–100M scale) is plausible. A billion-dollar independent company requires the speculative "verification record" expansion to happen.
- **Traction needed before a seed round:**
  - at least 5 paying customers;
  - a measured review-hours reduction of at least 50% at 2 or more of them;
  - false alarms under 10%;
  - one customer using the reports in its own sales.

## 13. 90-day roadmap
See `10_90_day_execution_roadmap.md`. Discovery and sandbox feasibility come first (days 1–7, with a kill gate), then the MVP for one workflow (days 8–30), 3 design partners (days 31–60), and paid pilots (days 61–90).

**Hard kill rule:** fewer than 3 of 25 serious prospects willing to pay $500 or more per month, or no signed paid pilot, by day 90.

## 14. Red-team findings
See `11_red_team_analysis.md`.
- **Round 1:** all 7 roles rated Settle SERIOUS, the CTO leaning FATAL. Key evidence: provider and unified-API idempotency keys; LIMBO; no incidents found; credential custody; small beachhead; cost of pain below the price.
- **Round 2:** Countersign is SERIOUS, not fatal. Key risks:
  - spec cost (VerifierBench);
  - eval-vendor fast follow;
  - read access;
  - no proof of willingness to pay.

## 15. Remaining uncertainties
1. Willingness to pay for independent verification. Zero direct evidence.
2. Real error and review rates in production finance agents. Only benchmark evidence exists.
3. The QBO/Xero change-capture APIs and read-after-write lag. Not yet tested here [A].
4. Spec authoring cost per workflow.
5. The beachhead count. Only 50 of 124 YC finance companies were enumerated.
6. Several consultancy statistics were snippet-sourced: BCG 42%/5% and Bain +91% via CIO Dive.
7. Whether founders in India gain an edge on Zoho/Tally/GST workflows. Not researched; possible secondary market with lower willingness to pay.
8. The adjacent T32 and T26 were not red-teamed in depth.

## 16. Final verdict
**VALIDATE FIRST: Countersign.**
- **DO NOT BUILD:** Settle (exactly-once settlement), RL environments, MCP gateways, agent memory, agent FinOps, horizontal undo.
- **No opportunity met the BUILD bar.** That is the honest result of the evidence, not a failure of the search.
- The validation plan is cheap: about 2–3 weeks to the first kill gate.
- **Fallback:** if Countersign fails its day-7 or day-60 gates, the most defensible use of the work is to publish the open conformance and verification suite as OSS and run a new search.

## 17. Verified source bibliography (key sources; full lists in 01, 02, 05)

**Papers.** Every arXiv ID below was verified by the orchestrator against the arXiv API, with title and 2026 first-release date confirmed.
- 2609.29095 Where Does Exactly-Once Live? (LIMBO), J. Li, 2026-09-24. https://arxiv.org/abs/2609.29095
- 2608.03836 Resume Means Resume, S. Khan, 2026-08-04. https://arxiv.org/abs/2608.03836
- 2602.14849 Atomix, Mohammadi, Potamitis, Klein, Arora, 2026-02-16. https://arxiv.org/abs/2602.14849
- 2611.23353 Idempotency Is Not Recovery, S. Xu, 2026-11-17. https://arxiv.org/abs/2611.23353
- 2610.40753 "Shall We Approve?" (Caper), Wu, Chen, Sun, Shi, 2026-10-29. https://arxiv.org/abs/2610.40753
- 2604.28138 Crab, Wu, Chang, Cao, Gao, 2026-04-30. https://arxiv.org/abs/2604.28138
- 2611.08516 Aegis OS, H. Zhao, 2026-10-22. https://arxiv.org/abs/2611.08516
- 2611.00729 AgentCap, Kabbinamakki Suresh, Gao, 2026-10-31. https://arxiv.org/abs/2611.00729
- 2612.00103 Execution-Bound Authorization for Delegated AI Agents, 2026-11-30. https://arxiv.org/abs/2612.00103
- 2602.09433 AARM, H. Errico, 2026-02-10. https://arxiv.org/abs/2602.09433
- 2608.13900 Agentic Transaction, Sun, Wang, Li, 2026-08-14. https://arxiv.org/abs/2608.13900
- 2603.24775 AIP: Agent Identity Protocol, 2026-03-25. https://arxiv.org/abs/2603.24775
- 2602.11136 FormalJudge, 2026-02-11. https://arxiv.org/abs/2602.11136
- 2609.34017 Maat, 2026-09-27. https://arxiv.org/abs/2609.34017
- 2611.23074 Runtime Verification of Multiple NL Criteria, 2026-11-17. https://arxiv.org/abs/2611.23074
- 2609.17885 ERPBench, Bhagtani, Sridhar, Pouyan, 2026-09-15. https://arxiv.org/abs/2609.17885
- 2603.13594 EnterpriseOps-Gym, Malay, Nayak, Nair, 2026-03-13. https://arxiv.org/abs/2603.13594
- 2610.28679 VerifierBench, Yin, Chen, Wang, 2026-10-19. https://arxiv.org/abs/2610.28679
- 2602.16246 Proxy State-Based Evaluation, Chuang, Kulkarni, Chiu, 2026-02-18. https://arxiv.org/abs/2602.16246

**Market.** These URLs were collected by subagents. Bain pages were opened directly; McKinsey, BCG and Gartner are partly snippet-sourced.
- McKinsey State of AI 2026: https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai
- BCG, The formula for agentic AI value (2026): https://www.bcg.com/publications/2026/the-formula-for-agentic-ai-value
- BCG AI Radar 2026: https://www.bcg.com/publications/2026/as-ai-investments-surge-ceos-take-the-lead
- Bain, AI agents are spending, are CFOs in control?: https://www.bain.com/insights/ai-agents-are-spending-are-cfos-in-control/
- Bain, Your AI budget is growing, your returns aren't: https://www.bain.com/insights/your-ai-budget-is-growing-your-returns-arent-heres-why/
- Bain Technology Report 2026, missing architecture for agentic software development: https://www.bain.com/insights/the-missing-architecture-for-agentic-software-development-technology-report-2026/
- Gartner, 13% of CIOs realized significant value (2026-10-19): https://www.gartner.com/en/newsroom/press-releases/2026-10-19-gartner-survey-finds-only-13-percent-of-cios-say-their-enterprise-has-realized-significant-or-transformational-value-from-ai
- EY AI governance gap (2026-09): https://www.ey.com/en_us/newsroom/2026/09/ey-survey-finds-that-autonomous-ai-implementation-outpaces-oversight-yielding-an-ai-governance-gap
- Deloitte State of AI 2026: https://www.deloitte.com/us/en/about/press-room/state-of-ai-report-2026
- PwC CEO Survey 2026: https://www.pwc.com/gx/en/ceo-survey/2026/pwc-ceo-survey-2026.pdf
- LangChain State of Agent Engineering: https://langchain.com/state-of-agent-engineering

Competitor and incident URLs are in `05_competitor_database.csv`, `raw/competitors_log.md`, `raw/h1_market_deepdive.md`, `raw/t33_market.md` and `raw/redteam_*.md`. Those were gathered by subagents and not individually re-verified by the orchestrator except where stated in the ledger.
