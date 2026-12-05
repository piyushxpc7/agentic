# 03 — Enterprise Problem Database (2026)

Source rows: 02_consulting_reports.csv (58 rows: McKinsey 9, BCG 12, Bain 18, supplementary 19). McKinsey/BCG/Gartner rows rest partly on search snippets because their sites blocked fetches (403/503); marked in methodology column. Bain, Deloitte, KPMG, EY, Accenture and LangChain were opened directly.

Evidence classes: SURVEY = measured self-report with stated n; PREDICTION = analyst forecast; MODELLED = illustrative calculation.

## Top 12 enterprise problems with agents, ranked by strength of evidence
(Strength = primary survey with stated n / multiple independent sources; predictions flagged.)

1. Value/ROI not materialising despite deployment (strongest, many independent surveys). MCK01: ~37% report any EBIT impact, ~6% high performers, 40% of >$1B firms scaling agents (n=1,719). BAIN03: nearly 40% of measurers saved <10% (n=951). BAIN04: 38% realization rate vs 52% for traditional automation. SUP03: 13% of CIOs report significant value. SUP07: 56% of 4,454 CEOs got neither revenue nor cost benefit. SUP11: 23% widespread value, down from 32%. BCG06: 60% not capturing material value at scale.
2. Governance and controls lag autonomy. BCG03: 42% expect agents to act without human approval by 2030, 5% have controls (n=1,330). SUP06: 21% mature agent governance. SUP02: 71% expect agentic deployment in 12 months, 21% have governance. SUP09: 49% of agentic users have not updated governance, 26% cannot detect unauthorized agents (n=202, MoE +/-7). MCK02: ~1/3 at level 3+ (snippet).
3. Unbudgeted/unobservable cost (tokens, agent spend). BAIN05: 77% unexpected costs; 16% can forecast next-quarter cost within 10%; 13% have real-time cost tracking (n=150 CFOs). SUP08: 26% real-time cost visibility (n=204). SUP10: 82% concerned about token costs, 98% of users reconsidered approach (n=534). MCK01: ~1 in 5 say AI operating costs constrain use. SUP05 (prediction): 60% of Global 500 to embed AI FinOps by 2028.
4. Pilots fail to reach production / pilot purgatory. SUP06: only 25% moved >=40% of pilots to production. BCG05: 42% of CMOs at risk of piloting without scaling; 32% deploy across meaningful workflows. BAIN01 (2025 wave cited): ~1/3 of unsatisfied say worked at pilot but did not scale. BAIN03/04: only 7% run fully autonomous agents in production.
5. Data access and integration complexity. BAIN03: 41% name data access/integration top barrier. KPMG banking (SUP08): data readiness 63%, agentic complexity 49%. MCK03: one-quarter lack data foundations (base ambiguous). BAIN11: data infrastructure 32%, control plane 16% as enablers. BCG06: tech/data foundation common blocker.
6. Reliability/accuracy and security as adoption brakes. BAIN10: data security 40%, accuracy/hallucination 36% reasons slowing adoption; 97%-accurate model gives 36% success over 34 steps (modelled, not measured). SUP12: quality top barrier (~32%, n=1,340). MCK02: ~2/3 name security/risk. SUP13: only ~7% trust AI for important decisions (n=30,903). BCG01 (via WEF): 60% of CEOs slowed implementation over errors.
7. Workflow not redesigned (bolt-on). BAIN01: 8% only added tools, 25% rebuilt workflows; redesigners 48% exceed goals vs ~23%. MCK09 (secondary). BCG11.
8. Human review/verification bottleneck. BAIN11: tasks +21% but review time +~91% (n=293). BCG02 (secondary): 47% spend more time directing/reviewing AI than doing the work. SUP13.
9. Agent sprawl, identity and ownership gaps. BAIN05: 16% have comprehensive agent inventory; 23% assign business+budget owner. SUP04 (prediction): >150,000 agents per Fortune 500 firm by 2028. BAIN16/BAIN18. SUP16: 50M agents in Agent 365.
10. Dependence on vendor engineers / skills gap. BAIN04: >$9B committed by four vendors to embed engineers. SUP01 (prediction): ~70% abandon FDE-built agentic AI by 2028. SUP15: deployment support doubled adoption speed. BAIN10: 33% lack in-house expertise; SUP11: 36% skills gap.
11. Consumer trust limits agentic commerce. BAIN14: 20-25% trust AI to complete purchase vs 50-55% for research; agents 0.4% of e-commerce transactions. MCK06/MCK07: 7-18% of US AI users have completed a purchase with AI. MCK05: 63% use AI to compare, cautious on execution. BCG12 (spoken transcript): 42% would let agent act in at least one category.
12. Labour-substitution benefits unproven at enterprise level / organisational and talent effects. BAIN01 expected headcount: customer service -19%, HR -10%. MGI Europe (MCK04): 58% hours technically automatable (potential, not realised). BAIN12: junior share <1/5 of teams. BCG02: 30% say agents integrated in workflows. BCG05: talent hardest constraint.

## Contradictory evidence
- Positive ROI claims: EY wave 5 (SUP10) 98% report positive ROI; Bain05 61% say returns met/exceeded (23% fell short); Salesforce survey (SUP19, vendor) ROI in ~8 months; McKinsey banking exhibit ~2.9x 3-yr ROI (MCK08, unverified). Versus PwC 56% neither benefit, MCK01 37% EBIT, Bain03 <10% savings. Differences: self-reported "returns" vs measured P&L; unit-economics measurers do better (BAIN05: 75% vs 45%).
- Production adoption: KPMG 53% deploy agents (Q2) and EY 91% use agentic AI (pilot or deployed) vs Deloitte 23% moderate use, Bain 7% fully autonomous in production, Gartner (Aug 2026 guide, snippet) ~10% in production, LangChain 57% in production (builder-skewed sample). Definitions and respondent frames differ widely.
- Cost: LangChain says cost concern fell; EY/KPMG/Bain CFO surveys show token cost rising as a concern. McKinsey: about 1 in 5 cite operating cost constraint.
- Agentic commerce: BCG (spoken) strong growth projections vs Bain 0.4% share and falling trust.
- Workforce: BCG02 89% expect AI to create new work vs Bain01 expected headcount cuts in service/HR/finance.
- Infra funding: Bain $6T/yr by 2031 vs BCG $2.6T/yr by 2030 (different method; both requirement estimates, not spend forecasts).
- Internal inconsistencies: BAIN01 text vs Figure 4; MCK02 scale; BCG03 3x vs 3.6x.

## Signals of explicit budgets / willingness to pay
- BCG01: AI spend roughly doubling to ~1.7% of revenue in 2026; >30% of AI budget to agents for CEOs; BCG03: 3.3% of revenue by Sep 2026, >80% outside IT budgets. BCG08: 66% raising AI/ML spend (n=423).
- BAIN05: 97% of 150 CFOs expect agentic spend to rise, 66% by >=25%; 55% fund centrally via IT/innovation; 77% hit unbudgeted costs (explicit pain: cost tracking, spend limits, shutoff controls only 13-30% in place).
- BAIN03: 90% of measuring firms raising AI budgets; 44% fund from prior automation savings.
- KPMG Q2 (SUP08): avg planned $202M 12-month AI spend per >$1B firm (n=204).
- EY wave 5 (SUP10): spending below plan (23% >=$10M vs 35% anticipated; 3% vs 18% committing >=50% of budget).
- Bain07: ~$100B US labour-budget opportunity, vendors capture $4-6B; Bain06: pricing shifting, outcome-based only ~10% of AI meters, viable mostly in customer support. EY (SUP10): 82% expect per-seat pricing to matter less.
- Vendor evidence: Salesforce Agentforce ARR >$1.5B (SUP14); ServiceNow AI ACV target >=$1.7B (SUP15); four big AI vendors >$9B on embedded engineers (BAIN04).
- BCG04: one-third of enterprises scaling agentic deployments; two-thirds want providers to build/run; $200B services opportunity (prediction).
- Infra requirement (not spend): Bain $6T/yr by 2031, BCG $2.6T/yr by 2030 with $1.8T from enterprises (BCG07).

## Orchestrator interpretation: what bears on harness-layer infrastructure
- P2 (controls lag autonomy) is the problem that sharpens as agent capability grows: BCG 42% expect no-human-approval actions by 2030 vs 5% with controls. [SURVEY, n=1,330, snippet-sourced → verify]
- P8 (review bottleneck) is the cost of NOT having trustworthy automated controls: humans re-check agent work (Bain: review +91%). Approval fatigue is replicated in research (Aegis OS: prompts on 45–57% of tool calls). A product that cuts review load has an ROI story that answers P1.
- P3 (unbudgeted cost) is real, measurable and urgent, but crowded with LLM-gateway and FinOps vendors (see alt_theses_market.md).
- P6 (reliability) is a compounding-error problem (Bain's 97%^34 illustration is MODELLED). Settlement/recovery infrastructure addresses the failure *consequences*, not model accuracy itself.
- P1 (ROI) is the meta-problem. Infra sold "for safety" must still be framed as ROI: it lets more workflows move from human-approved to autonomous.
- Market-size caution: no consultancy figure is a TAM for a startup. BCG/Bain trillion-dollar infra figures are capex requirements, irrelevant to SAM.
