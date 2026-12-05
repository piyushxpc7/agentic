# R5 D3 - Structural Neutrality Scout (as of 2026-12-05)

Tags: [V] = I opened the primary page/abstract this session. [S] = seen only in a search-result summary or secondary source. [U] = unverified or my inference.
About 80 searches/fetches run. Limits: GitHub API was blocked, so no star counts for Ruler/rulesync. No price list was found for any endpoint-audit product. Treat every vendor-reported number as marketing.

## 0. Bottom line (honest)
Structural neutrality is real: nobody can audit their own bill, model identity or safety. But the paying buyer is thin almost everywhere.
- The only clean price/contract evidence found: AI bill audit (contingency model, Vaudit claims 3-7% of spend recoverable [V]), benchmarks (Artificial Analysis Pro $417/seat/mo [V]; Arena $100M run-rate [V]), and assurance (AIUC-1 buyers are real, price unpublished [V]).
- Endpoint/model-substitution auditing has the best research tailwind (about 15 papers in 2026) but the weakest WTP. Free tools already exist, the main victims are gray-market relay users, and an audit costs about $0.67 to run [V], so there is little to charge for.
- Best wedge for two bootstrapped engineers: #1, a customer-side AI bill audit and dispute-evidence product. It is crowded, but the economics fit the $500-2k/mo first customer. Its neutrality (recount tokens, catch billed-model mismatches) is a genuine moat only if the product keeps an independent ledger.

## 1. Evidence base for (a): endpoint auditing (arXiv IDs checked)
- 2504.04715 Cai et al. (Berkeley), "Are You Getting What You Pay For?" [S]. 2025 paper, not 26xx. Concludes software signals are ambiguous and points to TEEs.
- 2505.13778 CoIn; 2505.18471 "Invisible Tokens, Visible Bills" (hidden reasoning tokens can exceed answer tokens by over 10x); 2508.00912 PALACE [S].
- 2506.06975 rank-based uniformity test [S].
- 2511.20621 DiFR/Token-DiFR: detects 4-bit quantization AUC>0.999 in 300 tokens at temp 0, no provider cooperation [S].
- 2602.22700 IMMACULATE (about 1% overhead; needs provider cooperation) [S].
- 2603.01919 "Real Money, Fake Models" (CISPA, ACM CCS 2026) [V]. 17 shadow APIs used in 187 papers; 45.83% fail fingerprint; up to 47.21% performance divergence.
- 2604.18179 committed SAE traces [S]. 2604.21083 GateScope, 10 gateways [S]. The arXiv HTML says "1010" but the abstract says 10, so it is probably a typo. Billing deviation up to +62.8% [S].
- 2605.29524 KBF [V]. 7 of 28 endpoints across 6 platforms inconsistent; online audit about $0.67 per model.
- 2605.30040 "Token Inflation" [V]. Provider-supplied audit evidence can be gamed: 1,469% hidden-token inflation undetected; 50.85% over-reporting hidden in tokenization ambiguity. Concludes audits need evidence the provider does not control (TEE or third-party re-execution). This supports a neutral third party.
- 2606.16100 GhostPrint [V]. Fingerprint spoofing attack: weak models fine-tuned to pass fingerprint checks. Black-box audits are an arms race.
- 2607.20860 IRIS [V]. Gateway substitution and dilution; 14 of 15 same-model provider pairs flagged live (quantization and kernel deviations).
- 2607.15899 ContinuityBench [V] (see (c)). 2610.25982 SUMMARK, accepted NIPS 2026 [V]. 2610.36801 API-TAIL (Oct 2026) [V].
- 2611.07650 "What the Middleman Delivers" (Nov 2026) [V]. 20 relays; 7 of 10 low-price relays flagged; 5 relays billed 4,200-60,000 extra input tokens, and charges followed the inflated count at one service.
- Anthropic FlashProve, Nov 2, 2026 [V via eWeek]. Open-source research prototype for proving which model answered; the repo is called an "unmaintained research artifact". Proof generation costs 70-95x GPU time. No product integration announced.

Market facts
- CSA note 2026-07-29 [V]: relay market built on one-api/new-api; discounts up to 97.8%; top-10 relays 3.6M monthly visits. Buyers are mostly in China and often use stolen credentials. Enterprise "assurance" is the stated gap, but there is no demand metric.
- APIMaster free tester [V]: 1,963 checks, 398 endpoints, 43.8% flagged. Self-selected sample, vendor-authored, free.
- OpenRouter (Oct 2025 Exacto, Auto Exacto 2026) says provider variance has narrowed and quantization labels are self-reported [S]. It built its own response in-house.
- Moonshot's Kimi Vendor Verifier is open source and polices third-party hosts of its own model [S]. Vercel AI Gateway "Audited ZDR" (Nov 23, 2026) [V]: gateway admits providers only after an independent security firm audits them; launch partners Baseten, Modal, Wafer; auditor unnamed, price not stated.
- Marginlab [V]: free daily degradation trackers for Claude Code/Codex/Antigravity, email alerts, no pricing; LiveNerf [S] also free. Anthropic's Sept 2025 postmortem confirms real silent degradation (about 30% of Claude Code users hit a misrouted request) [S].
- Contracts [S]: default terms usually allow silent model substitution; pinning is available at enterprise tier on request.
- SLA [S]: OpenAI Scale Tier has uptime/latency SLA credits; no standard Anthropic base-terms SLA found; status pages report aggregates only.

## 2. Candidates

### #1 AI bill audit + dispute evidence pack (b, with a-lite) - Score 57
- Evidence of need
  - Vaudit TokenAudit (launched about Jun 25-30, 2026) says it found $1.7M errors on $34M of spend across 60 companies (about 5%), and about 80% was credited back [S via TechStartups/BusinessToday; Vaudit post V]. The vendor is the source and the providers deny it.
  - Vaudit's categories: retry storms, billed model differs from answering model (about 1/4-1/3 of April flags), truncated responses billed, cached tokens billed as new, rate mismatches [V].
  - Vaudit's page claims "3-7% of AI spend may be recoverable". Its audit totals are internally inconsistent ($1B+ vs $5B+) and no fee model is published [V].
  - Forum threads on cache read/write double-billing, and token-count mismatches (the 2611.07650 relay billing inflation) [S].
- Who pays and price evidence
  - Contingency analogue in cloud audit is 20-25% of savings [S], or flat $1,500 single-cloud audits [S].
  - Ramp: AI Token Spend Management free to start, "annual fee based on AI spend" for the paid tier, invoice reconciliation "coming soon" [S, conflicting]. Brex and dash.fi (PDF audit report for finance) also compete [V/S].
  - Vendr: Anthropic median buyer pays $91,200/yr (n=53) [S]. A 5% recovery at $20k/mo spend is about $1k/mo, which fits the target ticket. WTP above that is [U].
- Competitors: Vaudit (enterprise, Panasonic/HP/Honda claimed [S]), Ramp, Brex, dash.fi, Vantage/CloudZero-class FinOps (rejected category).
- Absorption risk: high. Ramp gives it away; providers could improve usage exports. Neutrality moat: providers will not publish audit-grade, recount-able logs for their own invoices.
- 30-day MVP: read-only importer for OpenAI/Anthropic/Bedrock cost+usage admin APIs and a log/proxy wrapper; recount tokens with vendor tokenizers; flag billed-model/finish-reason/cache anomalies; output dispute-ready evidence PDF; pricing = 10-20% of recovered credits with a $500/mo floor. Outreach to teams spending $20k+/mo.
- Grows as models improve: yes. Spend, hidden reasoning tokens, caching/batch tiers and router layers increase billing surface. Token Inflation paper argues provider-supplied evidence is unreliable [V].
- Weak spots: the contingency base is unproven; credit refunds are goodwill, not obligation; the 5% number is the vendor's own claim.
- Verdict: pursue as wedge, but do not pitch as "dashboard". Scores: Pain 9/15, WTP 8/15, Tech 8, Market 6, Whitespace 3, Timing 7, Feasibility 8, Moat 3, CAC 3/5, VC 2/5 = 57.

### #2 AIUC-1 / agent-assurance readiness testing (e) - Score 50
- Facts
  - AIUC raised a $15M seed (Jul 2025) and a $40M Series A (Sep 15, 2026, Ribbit; total $55M) [V/S]. It is expanding to frontier model audits [V].
  - AIUC itself runs about 5,000 adversarial scenarios and retests quarterly; the certificate lasts 12 months [V].
  - Accredited auditors per ComplyJet (Nov 2, 2026): Schellman and Mastermind full; Coalfire, BDO, Grant Thornton, Sensiba, A-LIGN provisional [V].
  - Certified: Cursor, ElevenLabs, Fin, Harvey, KPMG, Lovable, UiPath, Sierra [V/S]. Insurance link: ElevenLabs reportedly used its certificate for coverage [V].
- Technical-testing gap: AIUC does its own testing, so the gap is not in the final test. It is in pre-certification readiness and continuous evidence. Mindgard and A-LIGN/Elevate already sell readiness [S].
- Who pays: agent vendors selling to enterprises, as with SOC 2.
- WTP: AIUC-1 price is unpublished [V]. The nearest proxy is ISO 42001 audits at $20-40k at Schellman and $5-25k elsewhere [S, conflicting]. Gallagher Re said AI evals "were not designed for underwriting" [S]. That points at a real insurer-grade evidence gap, but no one is paying for it yet.
- Competitors: AIUC (platform risk), Mindgard, Gray Swan (frontier lab red-teaming), Vanta/Drata-class compliance tools when they add AIUC-1 [U].
- 30-day MVP: pre-cert harness that runs OWASP-LLM/AIUC-1-style scenarios against a customer agent endpoint and produces a gap report mapped to controls. Hard to credibly match "5,000 scenarios" in 30 days.
- Grows with models: yes (more agents, more insurers). Risk is that the standard owner is also the tester.
- Scores: Pain 8, WTP 7, Tech 6, Market 6, Whitespace 4, Timing 8, Feasibility 5, Moat 3, CAC 3, VC 3 = 53; I discount 3 for platform dependency = 50.

### #3 Provider-qualification canaries sold to gateways/marketplaces (a) - Score 45
- Idea: sell continuous independent identity, quantization, tool-call and billing canaries to the middlemen (gateways, marketplaces, enterprise LiteLLM-style deployments), mirroring Vercel's pay-an-independent-auditor pattern for ZDR [V].
- WTP: no price evidence. OpenRouter built Exacto in-house; Moonshot open-sourced KVV; KBF-style audits cost under $1; research code is free. Anthropic FlashProve is an absorption signal but is currently unmaintained [V].
- Moat: a longitudinal per-provider dataset, and attacker/defender fingerprint research (GhostPrint shows fingerprints can be spoofed).
- 30-day MVP: cron canaries across OpenRouter-style providers (pinned) with DiFR-style temp-0 comparison for open weights, plus weekly report.
- Scores: Pain 6, WTP 3, Tech 7, Market 3, Whitespace 4, Timing 7, Feasibility 7, Moat 4, CAC 2, VC 2 = 45.

### #4 Neutral benchmarks/leaderboards for agent tasks (d) - Score 44
- Price evidence: Artificial Analysis Pro $417/seat/month single seat, Enterprise custom (150+ employees), private benchmarking for labs [V]. Arena reached a $100M annualized run rate on Jun 29, 2026 (product launched about 8 months earlier), $1.7B valuation Jan 2026 [V]. Series B and $3.1B figures conflict [S]. Vals: $40M Series A (a16z) at reported $400M valuation; revenue "8x" 2025; Dealroom estimates $1.3M annual revenue (Aug 2026) [S].
- Who pays: model companies pay Vals/Arena to be tested ("SAT" analogy) [V], which weakens neutrality; buyer subscriptions exist but are small. Leaderboard Illusion paper critiques gaming [S].
- The brief lists eval products as occupied. Whitespace is thin and a bootstrapped team lacks credibility; compute costs are real.
- Scores: Pain 5, WTP 5, Tech 6, Market 8, Whitespace 2, Timing 5, Feasibility 3, Moat 5, CAC 1, VC 4 = 44.

### #5 Relay/reseller verification (a, gray market) - Score 41
- Pain is high [V] but the buyers are mostly individuals and academics using shadow APIs; 4 of 17 audited services had already shut down [V]. Free tools: APIMaster tester, llm-verify (Rust), Verify LLM API [S/V].
- Enterprise angle: CSA advises procurement to flag unusually deep discounts and ask which upstream account is billed [V]. One commenter would only trust a local runner [S], so a hosted product is awkward.
- Scores: Pain 6, WTP 2, Tech 8, Market 3, Whitespace 2, Timing 7, Feasibility 8, Moat 2, CAC 2, VC 1 = 41.

### #6 Customer-side SLA/regression evidence (a/h) - Score 36
- Free competitors: Marginlab, LiveNerf, ailatency [V/S]. SLA credit disputes are plausible (OpenAI Scale Tier credits, aggregate status pages) but no WTP data. Anthropic's base terms lack a standard SLA [S].
- Scores: Pain 5, WTP 2, Tech 7, Market 2, Whitespace 2, Timing 6, Feasibility 8, Moat 2, CAC 1, VC 1 = 36.

### #7 Portable agent definitions (g) - Score 31
- Standards are absorbing it: AAIF (Dec 2025; MCP, goose, AGENTS.md; 305 members by Oct 22, 2026 per LF [S]); Agent Skills donated to AAIF, 70+ platforms per Anthropic [S]; Agent Plugins 1.0 (Aug 2026; OpenAI, Amazon, Microsoft, Cursor, Vercel; hooks not mentioned; Anthropic not mentioned) [V].
- OSS: Ruler, rulesync, Plugin Crosswalk, openmarketplace (drops hooks with diagnostics) [S]. No paid layer found. Governance registries come from JFrog, Google Skill Registry, AWS Agent Registry [S]. Snyk: 36.82% of 3,984 skills had an issue [S].
- Scores: Pain 4, WTP 1, Tech 8, Market 3, Whitespace 1, Timing 3, Feasibility 9, Moat 0, CAC 2, VC 0 = 31. Good for distribution (free tool), not a company.

### #8 Cross-vendor session continuity (c) - Score 27
- Converters exist: txcript, agent-session-bridge, transession, zen [S]; Codex ships a Claude Code importer [S]. Formats are undocumented and break on updates. Benchmark: ContinuityBench proxy 99.2% CPR vs about 0% stateless [V].
- ToS: Anthropic banned subscription OAuth in third-party tools (docs Feb 19, enforcement from Jan 9, OpenClaw cutoff Apr 4, 2026) [S], so routing subscriptions across vendors is off the table; API-key routing only. 70% of devs use 2-4 tools [S, Pragmatic Engineer], but no WTP evidence.
- Scores: Pain 4, WTP 1, Tech 5, Market 3, Whitespace 1, Timing 4, Feasibility 5, Moat 1, CAC 2, VC 1 = 27.

### #9 Escrow/arbitration for agent disputes (f) - Score 18
- Only IETF drafts (ADRP by SwarmSync.AI author; ADP Oct 2025), ERC-8183/8004 drafts, and commentary [S]. AP2 mandates are evidence but resolution is out of scope (AAIF blog) [S]. Chargeback liability "still being written" (Worldpay) [S]. UK Treasury consultation closed Oct 6, 2026 [S]. No adoption, no volume, no price.
- Scores: Pain 2, WTP 0, Tech 3, Market 2, Whitespace 4, Timing 3, Feasibility 3, Moat 1, CAC 1, VC 1 = 20 (reported 18 after rounding down for legal/jurisdiction exposure).

## 3. Other findings in this vein (h)
- Audited-claims-as-product: Vercel Audited ZDR [V] shows middlemen paying independent auditors; the same pattern could apply to tool-call accuracy and identity claims.
- Model-deprecation feeds are free (Model Graveyard, LiteLLM alerts, llm-model-deprecation) [S]; no neutral behavior-change feed exists [S].
- Procurement benchmarking (Vendr, Redress, Vera AI) already sells AI contract discounts of 10-38% (vendor claims) [S].
- Hidden-state tampering: papers argue only TEEs or third-party re-execution close the gap; providers adopting TEEs would reduce the need for black-box audits (absorption risk for #3, #5).

## 4. Overall recommendation
1. Start with #1. Add billed-model and token-recount checks, so it doubles as lightweight endpoint truth.
2. Keep #3 as the data asset behind #1 (canaries feed the dispute packs).
3. Treat #2 as a second product only if a design partner with an upcoming AIUC-1 cert will pay.
4. Do not build #7, #8 or #9 as companies.
