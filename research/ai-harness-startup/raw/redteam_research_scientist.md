# Red-team: AI Research Scientist (frontier lab) perspective
Date: 2026-12-05. Thesis: /home/user/harness-research/08_winning_startup_thesis.md (Settle). 12 web searches + 6 page fetches. "UNVERIFIED" marks what I could not confirm.

## 1) Verdict: SERIOUS (not FATAL)
The core claim "agent runtimes give at-least-once, not exactly-once" survives. Lab and vendor docs I found do not promise exactly-once, and the papers show frameworks fail at it. But the thesis leans on the five papers more than they can bear. All are single-host, synthetic-target studies with same-team oracles. Two of the five have a single author. None touches a real SaaS API, and several authors say so in their own limits sections. Evidence for "labs will bundle this" is weak today, but the bundling threat is real in a narrower form. The most likely bundler is the gateway or runtime layer (DigitalOcean Action Gateway, Temporal, Stripe, Intuit), not the model. The larger risk is that provider-side idempotency keys already cover the main targets (QBO, Xero, Stripe, NetSuite async), which shrinks the residual problem to Bill.com-type APIs and the unknown-outcome tail. Free OSS libraries (Sakrit, OnceOnly, Mycelium) already occupy the exact positioning. Survivable only if the value is narrowed to per-connector effect contracts plus reconciliation, with measured incident frequency.

## 2) Top objections, ranked

**O1. The papers do not generalize to real SaaS, and the thesis's "validated" labels overstate this. (SERIOUS)**
- 2611.23353 (Song Xu): single author on v1/v2. Target and oracle are the author's own SQLite store. 96 captured model responses are replayed, not live. The study explicitly says it is "not a production email, financial... service". Throughput is about 1/7 of fail-open, and 75/100 trials were left unresolved under an evidence-write fault. https://arxiv.org/abs/2611.23353
- 2608.03836 (Sajjad Khan): single author. The harness is LLM-free. It measures frameworks, not SaaS. Its replication is same-team on two hosts. The harness is not released, so nobody can independently replicate it. https://arxiv.org/abs/2608.03836
- 2610.31916 (Marla and Bhatnagar): 336 synthetic histories of one fake refund action. Policies, provider and checker were all authored by the same project. The authors state the results "do not establish SaaS readiness" (raw/deep_read_effects.md line 198). It also includes a 16-case component study of Arya.ai's proprietary InfinityOS, which is a commercial affiliation. https://arxiv.org/abs/2610.31916
- 2612.00103 (EBDP): a conference paper at ICISC. Its attack suite is self-written, and it has one model, one run and an oracle confirmer. It is an authorization paper, not a settlement paper. The thesis's use of it for "settlement" is a stretch. https://arxiv.org/abs/2612.00103
- Atomix 2602.14849: the strongest of the five. It has multiple authors (Bindschaedler group, MPI-SWS), an ICLR 2026 workshop listing, and Apache-2.0 code. But the prototype is a roughly 2k-line single-process one, crash-safe dedup is only unit-tested, and the authors disclaim distributed and crash-safe exactly-once. A secondary summary says the headline is "37-57% task success vs 0-7%" under 30% injected faults on tau-bench-style tasks. That is injected-fault success, not duplicate-payment rates. https://arxiv.org/html/2602.14849v2
- A sixth paper I found, 2608.02645 (Mansoor, Phadke, Rana; "Verified Tool Calls"), reaches the same verify-before-retry conclusion. It uses a simulator, two workflows and hand-written verifiers, with Gemini Flash-Lite as the agent. The authors say results "may not generalize to production APIs". https://huggingface.co/papers/2608.02645.md
- Convergence of independent authors on one design is evidence the idea is right. It is not evidence the design works on QuickBooks. The thesis's own line "none of the 17 deep-read papers tests a real SaaS provider" is correct, and it applies to the thesis's own foundation.
- What real APIs add that the papers do not model: eventual consistency in read-back, idempotency-key TTLs (Stripe 24h is UNVERIFIED against official docs), rate limits, partial writes, webhook races, and sandbox/prod divergence.

**O2. Provider-side idempotency already covers the beachhead connectors. (SERIOUS)**
- QuickBooks Online: a `requestid` parameter makes a repeated create return the original response. Without it a retry creates a duplicate. 50-char limit; error 600 on reuse. https://blogs.a.intuit.com/2015/04/06/15346/ , https://developers.apideck.com/apis/accounting/quickbooks/gotchas
- Xero: an optional `Idempotency-Key` header was added to PUT/POST/PATCH in the SDKs (128-char max). Details beyond SDK notes UNVERIFIED. https://github.com/XeroAPI/xero-python/pull/124
- NetSuite: `X-NetSuite-Idempotency-Key` on REST, reportedly async requests only. Third-party sources say this; confirm in Oracle docs. https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/subsect_164494900632.html ; https://versich.com/blog/netsuite-idempotency-keys-for-ai-drafted-sales-orders/
- Stripe: native idempotency keys. https://docs.stripe.com/api/idempotent_requests
- Bill.com: I found no evidence of general idempotency support (only webhook endpoints). UNVERIFIED either way. https://developer.bill.com/docs/bill-webhook-api-general-rules
- Implication: for the named connectors, "derive a stable key and pass it through" is a few lines of code, and the thesis's own "counterpoint" (a competent team hand-rolls three connectors in a week) is likely true. The residual product is reconciliation of unknown outcomes, key-TTL expiry, and non-idempotent endpoints. That is real but smaller than the pitch. The thesis's claim 3 under "why the problem exists" ("many accounting APIs do not") is contradicted for its own list of targets, apart from Bill.com.

**O3. Bundling: labs probably will not, runtimes and gateways might. (SURVIVABLE to SERIOUS)**
- Claude Managed Agents: docs describe custom tool calls as an event handshake (`agent.custom_tool_use` -> client runs tool -> `user.custom_tool_result`). I found no documented idempotency or exactly-once guarantee. Whether a duplicate `user.custom_tool_result` is safe is undocumented. Side effects execute in the customer's code, so the lab does not own the effect and cannot guarantee it. https://platform.claude.com/docs/en/managed-agents/events-and-streaming
- OpenAI Agents SDK (April 2026 sandbox/harness update): sandboxes isolate model-generated code, with credentials kept outside. `needs_approval` gives interrupt/resume. No idempotency or exactly-once material found. https://openai.com/index/the-next-evolution-of-the-agents-sdk/ , https://techcrunch.com/2026/04/15/openai-updates-its-agents-sdk-to-help-enterprises-build-safer-more-capable-agents/
- Gemini agent platform: not searched in depth. UNVERIFIED.
- Temporal: GA OpenAI Agents SDK integration (Mar 2026). Its own docs say durability does not extend to MCP servers, and activities must be idempotent. At-least-once by default; at-most-once is available via maxAttempts=1. https://docs.temporal.io/develop/python/integrations/openai-agents-sdk , https://temporal.io/blog/idempotency-and-durable-execution.md . Temporal has a clear path to ship a "settled activity" primitive, which is the "feature of Temporal" rejection the thesis already predicts.
- The closest bundled competitor I found is DigitalOcean Managed Agents "Action Gateway". It retries only when the tool config sets a safety contract and reuses one provider idempotency key across retries. It states it does not give exactly-once, tells users not to treat a timeout as failure, and leaves reconciliation to the user. This is essentially a P1/P2/P3-style contract, productized by an infrastructure vendor, without reconciliation. https://docs.digitalocean.com/products/managed-agents/action-gateway/concepts/reliable-execution/index.html.md . If that vendor or a hyperscaler adds read-back reconciliation, the gap closes. Lab-level incentive is also weak: exactly-once for NetSuite JEs is a long tail of connectors, which supports the thesis's neutrality argument.
- Stripe Sessions 2026 (288 launches): agent wallets, one-time cards per task, Agentic Commerce Suite. Nothing on write-retry semantics found. Stripe is solving authorization and payment-method exposure, not cross-system exactly-once. https://stripe.com/gb/newsroom/news/sessions-2026
- Intuit: no QBO agent/MCP exactly-once effort found. Not proof of absence.

**O4. Better models make this unnecessary? Mostly NO, partially yes. (SURVIVABLE)**
- The failure is crash/timeout/replay at the infrastructure layer, not model error. A smarter model cannot know whether a timed-out HTTP POST committed. Model improvements do not change that, and the DigitalOcean doc and Temporal docs say the same.
- Model gains do reduce one adjacent cause: agent-initiated duplicate calls and loops (the model re-issuing a call). That portion of duplicate effects shrinks with better models and native tool-calling. I have no measured split between infra-caused and model-caused duplicates. That split is the key unknown and the thesis does not measure it. UNVERIFIED.
- Frontier-lab native tool-calling semantics (tool_use ids) give per-call identity. This helps derive stable keys, which makes the thesis's key derivation easier and also easier to build in-house.

**O5. Existing OSS and startups already occupy the position. (SERIOUS)**
- Sakrit (PyPI, Apache-2.0, v0.0.1): framework-agnostic layer, write-ahead SQLite ledger, "L0-L3" guarantee ladder, "effectively-exactly-once" with provider keys plus reconciliation, surfaces ambiguity for a human. This is the thesis's design in miniature. No GitHub repo found; adoption unknown. https://pypi.org/project/sakrit/
- OnceOnly SDK (hosted idempotency API, exactly-once plus budget caps), Mycelium runtime (tool classification, leases, ledger, blocks ambiguous mutating calls, LangGraph integration), SafeAgent exec guard, agentraas, once-kernel. https://pypi.org/project/onceonly-sdk , https://pypi.org/project/mycelium-runtime/1.20.3/ , https://github.com/azender1/SafeAgent
- Many DEV/Inngest/Nango/tianpan posts teach the pattern (https://www.inngest.com/blog/your-agent-just-learned-to-spend-money , https://nango.dev/blog/how-to-make-agent-tool-calls-safe-to-retry , https://tianpan.co/blog/2026-07-05-the-idempotency-key-your-agent-forgot-to-send). The pattern is becoming common knowledge, which cuts both ways: validates pain, erodes willingness to pay.
- Inngest, Trigger.dev, Restate and DBOS can each add "agent step settlement" as a feature.

**O6. Pain evidence is anecdotal; no quantified incident cost. (SERIOUS)**
- I found no public report of an AP-agent startup double-paying due to retry. Base-rate data point: duplicate payments run 0.1-0.5% of outgoing payments across human-run AP (Ramp citing Celonis). That is a human-process base rate, not an agent rate, but it shows AP buyers already have duplicate-detection tooling (Corpay, Routable, Tipalti). https://ramp.com/blog/accounts-payable/duplicate-invoices , https://www.corpay.com/en-NZ/resources/blog/duplicate-payment-detection
- Duplicate-invoice-number checks (QBO and most ERPs warn on duplicate DocNumber per vendor) catch the headline "$14,200 bill posted twice" scenario downstream. The thesis's flagship scenario is partly covered by existing controls.

**O7. Robustness of reported numbers.**
- "117/200 vs 0/200" compares full config against self-implemented simpler baselines on constructed cases. It measures that the mechanism works as designed, not field frequency.
- "400/500 Saga leaks vs 0/500" (Atomix) is a mechanism-matched baseline on injected faults. Atomix itself shows wrong effect-class labeling leaks 17/200 and too-narrow scope 66/200 violations (deep_read_effects.md line 263). Per-connector classification correctness, which is the product's core burden, is the weakest link in the research.
- Maat's v1->v2 retraction (same-team scorer defect inflating results) shows the risk is not hypothetical in this literature (deep_read_effects.md line 180).
- No independent replication of any of the five exists in the materials I saw. I found none online either (UNVERIFIED: my searches are shallow).

## 3) New evidence
For the thesis:
- Frameworks and runtimes publicly disclaim exactly-once (DigitalOcean doc, Temporal docs, Claude Managed Agents docs silent). The gap is acknowledged.
- A sixth independent group (2608.02645) and multiple practitioner posts converge on verify-before-retry, so the design is not idiosyncratic.
- Bill.com v3 apparently lacks general idempotency (UNVERIFIED), and NetSuite idempotency is async-only (third-party, UNVERIFIED), so reconciliation has real residual work there.
- Key TTL and cross-vendor inconsistency (Stripe 24h, QBO requestid, Xero header, NetSuite async) is exactly the per-connector contract burden the thesis claims as a corpus moat.
Against the thesis:
- O2 (provider idempotency exists for QBO/Xero/Stripe), O3 (DigitalOcean Action Gateway ships a productized retry contract), O5 (Sakrit, OnceOnly, Mycelium), O6 (no quantified incident cost).
- Temporal GA integration with OpenAI Agents SDK gives incumbent distribution.

## 4) What would change my mind (validation tests)
1. Real-API test, 2 weeks: run 1,000 write actions each against QBO sandbox, Xero demo company, Stripe test mode and a Bill.com sandbox with injected timeouts after server-side commit. Measure duplicate rate with and without a plain stable `requestid`/key. If native keys give about 0 duplicates, the product is the reconciliation tail only. If duplicates remain (TTL, partial commit, lag), thesis strengthens. Publish it; this is also the missing evidence in the literature.
2. Measure read-back lag distribution per provider (time until a created bill is visible in a query). If absence cannot be certified within a bounded window, P2 reconciliation degrades to "unknown" and human paging.
3. Incident frequency from 15 customer interviews: number of duplicate/orphaned writes per 10k actions in production agents, split by cause (infra crash/timeout vs model re-issue vs human error). Kill if under 0.01% or if most are model-caused.
4. Ask 10 AP-agent CTOs: "how did you fix this?" If more than half say "requestid plus a DB table, done in a day", the buy-vs-build counterpoint is decided against.
5. Check Sakrit/OnceOnly/Mycelium downloads, stars and customer references. If any has real traction, differentiation must be the connector corpus.
6. Ask Temporal/Inngest/DigitalOcean DevRel (or read roadmaps) whether read-back reconciliation is planned.
7. Have an independent party (not the thesis author) replicate Atomix or 2611.23353 against a real API.

## 5) Recommended modifications
- Reframe from "exactly-once settlement" to "unknown-outcome resolution and effect contracts". Lead with the residual problem native keys do not solve (timeouts after commit, TTL expiry, non-idempotent endpoints, multi-step sequences).
- Downgrade "Validated" labels in section C to "validated in synthetic/same-team settings; 0 of 5 on real SaaS", and mark 2612.00103 as authorization-adjacent, not settlement evidence.
- Make the real-API benchmark (test 1) the first deliverable, and use it as the distribution wedge (credible, independent-looking, fills the gap all papers admit).
- Narrow the beachhead to connectors where native idempotency is missing or weak (Bill.com, NetSuite sync, banking and payroll endpoints) rather than QBO/Stripe, where native keys exist.
- Build as a Temporal/Inngest/LangGraph/Claude Managed Agents adapter, not a competitor to them; plan for being acquired rather than displaced.
- Do not assume a model-lab bundle is the threat. Track DigitalOcean-style gateways and Temporal instead.
- Do not cite the 5 papers' headline numbers (0/200, 0/500) in pitch material without the same-team and synthetic-target caveats.
- Treat the effect-contract corpus moat as unproven until at least 10 connectors show drift data.
