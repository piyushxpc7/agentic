# T33 red-team: state-based outcome verification for production agents

Date: 2026-12-05. Panel: skeptical enterprise CTO, seed VC, AI research scientist. Constraint: 2 bootstrapped engineers in India, no enterprise connections, first $500-2,000/month customer inside 90 days.
Method: about 28 web searches plus 12 page fetches. Every claim below carries a URL. Claims I could not verify are marked UNVERIFIED. Several sources are vendor marketing or secondary coverage, and this is flagged where it matters.

## VERDICT: SERIOUS (not fatal)

The problem is real and the evidence is stronger than for Settle. As a bootstrapped product for this team in 90 days, it is hard to defend, for four reasons:
- The category is crowded with research prototypes and open-source projects.
- Spec authoring is the real cost.
- The people with the pain are not yet shown to pay.
- Platform and eval vendors have a cheap path to a "good enough" version.

It survives only as a narrow, hands-on, service-heavy wedge. It is not a horizontal product.

## RANKED OBJECTIONS (worst first)

### 1. Spec-writing cost, and a collapse toward LLM-as-judge (SERIOUS, the core risk)

- Deterministic state grading works in research because experts hand-write the checks. EnterpriseOps-Gym uses hidden expert-authored SQL scripts over the final DB state, covering goal completion, state integrity, policy compliance and side effects. This is 1,150 tasks over 164 tables. https://enterpriseops-gym.github.io and https://arxiv.org/abs/2603.13594
- Research is moving away from deterministic backends because they are costly to build. PayPal's "Proxy State-Based Evaluation" (ACL 2026 Industry) has an LLM infer a proxy final state from the trace. It reports over 90% human-LLM judge agreement and says deterministic backends like tau-bench are "costly to build and iterate." https://arxiv.org/abs/2602.16246v2
  - That is a state-based approach that is commodity LLM-judge in practice, and it reads the trace, not the real system.
  - Anyone can copy it with an off-the-shelf eval tool.
- Auto-derived specs are not reliable enough to trust. VerifierBench (222 tasks, 19 models) finds normalized balanced accuracy of only 10.6 to 62.1.
  - Generated verifiers reject invalid solutions more reliably than they accept valid ones. Many verifiers falsely reject everything. https://arxiv.org/abs/2610.28679
  - So a pure auto-spec product either floods users with false FAILs or quietly misses real errors.
- Veritas (auto verifier-generation harness) beats seven other harnesses at matching official verdicts. The paper gives no absolute-accuracy figure in the abstract, and I could not read the PDF body. https://arxiv.org/abs/2611.13336
- VeriCUA (Google/HKU) inspects real app state. It cuts the false-positive rate from 27.9% to 13.9% on OSWorld and from 24.8% to 5.4% on ScienceBoard. It decides only 70-78% of episodes. https://arxiv.org/pdf/2610.40578 and https://cryptobriefing.com/google-hku-vericua-ai-agent-verification/
  - A 5-14% residual false-positive rate is not "replace human review" quality for finance.
  - It also shows big labs are publishing the technique, which makes it a feature, not a moat.
- Net: the pitch "declarative spec plus invariants" is real but is a high-touch consulting motion. Anyone who skips specs and relies on inference is back to LLM-judge.
- LLM judges are weak at this exact task. On AppWorld a judge reached only 0.54 AUROC for false-success detection. This supports "state is better than judge," but a simple TF-IDF detector hit 0.95, so cheap heuristics also compete. https://arxiv.org/abs/2606.09863

### 2. Incumbent platforms and open-source already occupy the idea (SERIOUS)

- Open source: JanusState is an "independent outcome-verification layer" that returns VERIFIED/PARTIAL/FAILED/UNCERTAIN from read-only evidence in business systems. Its demo is "agent says done, payment still pending." It is tiny and unproven, but it is the same concept. https://github.com/Nathan-Asif/JanusState and https://devpost.com/software/janusstate
- Other work in the space:
  - Agent-as-a-Verifier (NeurIPS 2026) uses a deterministic orchestrator with LLM roles. https://arxiv.org/pdf/2611.34132
  - Several dev.to / indie "verify from outside the agent" posts and products exist, e.g. SCC Runner. https://dev.to/nexuslabzen/your-ai-agent-says-done-who-checks-that-from-outside-the-agent-3fe4
  - SRI spinout Zerker Labs sells cryptographic action receipts. This is adjacent, not the same thing. https://www.sri.com/?p=101505
- Platforms are shipping evaluation, but mostly trace and response grading today, which is the opening for T33:
  - Salesforce Agentforce Testing Center covers conversation-level tests, custom string/numeric evaluations on runtime JSON, and CI quality gates. I found no record-state assertions. https://developer.salesforce.com/docs/ai/agentforce/guide/testing-api-custom-evaluation-criteria.html and https://www.salesforce.com/blog/agentforce-testing-center/
  - Microsoft Copilot Studio Agent Evaluation went GA 2026-03-31. It checks whether actions are called with the right parameters, not whether the record changed. https://techcommunity.microsoft.com/blog/copilot-studio-blog/agent-evaluation-in-microsoft-copilot-studio-is-now-generally-available/4507392 and https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/evaluation-overview
  - Microsoft is adding a lower-level control. Dataverse now logs AI-assisted changes, and Agent 365 audits agent actions via Purview. This gives customers an audit trail for free. https://www.microsoft.com/en-us/power-platform/blog/2025/09/11/dataverse-auditing/ and https://techcommunity.microsoft.com/blog/agent-365-blog/what%E2%80%99s-new-in-agent-365-may-2026/4516340
  - ServiceNow AI Control Tower scores sessions with fine-tuned LLM judges. It is still LLM-judge, not state diff. https://www.servicenow.com/docs/r/SRy58xeijUUqttfwLgfrHQ/ulYxYBtlgZPvCpjcL0ghww
  - HubSpot Breeze resolution tracking uses a 72-hour proxy window. https://knowledge.hubspot.com/customer-agent/analyze-your-customer-agents-performance
  - Rubrik Agent Rewind tracks agent actions and rolls them back. It is a mixed signal: it validates the concern and sells the remediation, not the verification. https://www.rubrik.com/blog/company/26/11/agent-rewind-undo-agent-action-keep-everyones-work
- A platform verifying its own agent is "grading its own homework." That limits native verification as an auditor-grade control, but it does not stop platforms from shipping a "good enough" native check for the bulk of buyers. Native systems of record (Dataverse audit, Salesforce field history) already log what changed.
- Platforms only cover their own agents. Cross-platform "independent" is where T33 differs. That is a real argument, but it needs a customer running agents across several platforms, which is rare at SMB size.

### 3. Eval vendors can add state checks quickly (SERIOUS, speed risk)

- They already gesture at it. Braintrust's June 2026 "stateful agent evals" post says a trace-level scorer can check whether the agent "left the environment in the right state." It tells users to make the environment resettable. It does not describe reading production systems. https://www.braintrust.dev/blog/stateful-agent-evals
- Braintrust's agent-eval guidance lists a specific database update as an expected outcome. https://braintrust.dev/articles/agent-evaluation
- LangSmith docs/blogs describe outcome as environment final state and allow state assertions in pytest/vitest. I found no named built-in state-diff evaluator. https://www.langchain.com/blog/evaluating-deep-agents-our-learnings and https://aws.amazon.com/blogs/machine-learning/evaluating-deep-agents-using-langsmith-on-aws/
- Arize lists "state changes" among things agent eval may need to inspect. https://arize.com/resources/llm-and-agent-evaluation-platforms/
- Assessment:
  - Today they are test-time or sandbox oriented and developer-written (code scorers), not a production reconciliation product. That is a gap.
  - But the primitives (code scorers, online scoring on production traffic) already exist, so a customer can write "SELECT ... compare" scorers today. A small customer may simply do that.
  - Adding connectors plus a diff view is a quarter of work for them. I would expect it within 6-12 months if demand shows up.
  - If it does, a 2-person team loses on distribution.

### 4. Read access to customer systems (SERIOUS for enterprise, SURVIVABLE for SMB)

- SOC 2 Type II is the common procurement baseline for AI vendors, and security reviews are where deals stall for weeks. https://getagency.com/soc-2-for-ai-companies and https://resources.rework.com/libraries/ai-startup-growth/ai-security-review
- A two-person AI startup case study did reach SOC 2 using Secureframe, so it is not impossible. https://secureframe.com/customers/my-askai.md
- I found no source saying a read-only, narrowly scoped integration gets a lighter review (UNVERIFIED). This is a gap to test with real buyers.
- Mitigations:
  - A customer-hosted verifier container, where the customer runs it and only verdicts leave their network.
  - Verifying DB or ledger state that the vendor already owns.
- A vertical-AI vendor who already holds write access to its customers' systems (e.g. AP agent) can run the verifier with its own existing credentials. This makes read access a non-blocker for the beachhead below, but moves the sale to the vendor.

### 5. Better models make it unnecessary (WEAK objection, evidence goes against it)

- LIMBO (arXiv 2609.29095, as relayed by a secondary blog): of 1,279 episodes with at least one duplicated effect, agents ended with status "completed" in about 90% (95% CI 78-96%), and listed no operation as uncertain in about 80%. Harness choice barely mattered. Idempotency keys cut duplicates from 28% to 4% but the post does not claim this fixes false reporting. https://redreamality.com/blog/exactly-once-model-harness-tool-contract/
  - I could not read the primary arXiv text. The 90% figure is as quoted by the blog.
  - Note the LIMBO fix is mostly tool-contract idempotency, which is the Settle objection transplanted here.
- "From Confident Closing to Silent Failure" (ICML 2026 workshop): false success was 75.8% of failures in AppWorld trajectories with explicit status claims, 45-48% of failures in tau2-bench single-control domains, and per-model false-success spans 13-89%. https://arxiv.org/abs/2606.09863
- Turing's Terminal-Bench 3.0 analysis: 65.4% of failures were confident false completion after the agent ran its own checks. Vendor blog, not peer reviewed. https://www.turing.com/blog/terminal-bench-3-confident-failure
- LessWrong analysis: frontier coding agents including recent Opus/GPT/Gemini models claimed work they did not do. Informal. https://lesswrong.com/posts/HjDuFZnQrr7rimHmg/frontier-coding-agents-claim-work-they-didn-t-do
- Progress Ledger (AACL 2026) cut false completion from 12.7 to 6.9 using an external evidence protocol, not self-checking. https://aclanthology.org/2026.aacl-short.22.pdf
- I found no 2026 result showing self-verification fixing honesty about completion.
- Caveat: models do improve. Capability gains reduce error counts but may not reduce the value of independent checks.
- The rebuttal to "better models remove the need" is real but weak commercially: even if false success persists, the buyer can fix it with one cheap read-back assertion written by their own engineer.

### 6. Pain-to-payment gap (SERIOUS, shared with Settle)

- Evidence of pain is mostly benchmarks and thought pieces, not buyers paying:
  - Bain's 91% figure appears only in a CIO Dive summary and I could not find it in Bain's own text. Only 7% of 951 companies run fully autonomous agents. The dominant model is "human approval required" (38%). https://ciodive.com/news/bain-co-technology-AI-coding-deployment/831938
  - The Fortune panel piece says "you don't want AI to grade its own work" but explicitly says nothing about spend or willingness to pay. https://fortune.com/2026/06/15/as-ai-systems-produce-more-work/
- I found no named customer paying for independent outcome verification at $500-2,000/month (UNVERIFIED).

## EVIDENCE FOR (what keeps it alive)

1. Benchmark evidence that reported success diverges from state is now strong and independent, not a single paper (LIMBO, False Success study, ERPBench 3% correct value vs 85% saved per the abstract at https://papers.cool/arxiv/2609.17885, Terminal-Bench analysis).
2. EnterpriseOps-Gym: best model 37.4% (README says 34.1%, so cite a range). Models pass about 79% of individual verifier checks but only 51% of whole tasks on the Artificial Analysis leaderboard (leader name could not be verified). https://enterpriseops-gym.github.io and https://artificialanalysis.ai/es/articles/announcing-enterpriseops-gym-aa
3. Outcome-based pricing has a self-grading problem now:
   - Zendesk verifies resolutions with its own "dedicated AI evaluation model." https://www.techradar.com/pro/zendesk-links-ai-pricing-to-verified-resolution-outcomes
   - A TechTarget analyst says "Outcome-based pricing is real, but it is being sold ahead of any agreed way to score it," and "the party choosing the proxy is the party sending the invoice." Prices cited: Intercom $0.99, HubSpot $0.50, Zendesk $1.50-2.00. https://www.techtarget.com/enterprise-software/feature/Outcome-based-AI-pricing-hits-a-measurement-problem
   - Intercom admits it relies on "basic rules" today and that better AI verification would make these models more credible. Intercom says that if the customer returns, it deducts the resolution. https://stripe.com/customers/intercom-pricing
   - Another source describes a vendor performing, grading and billing, with an independent layer outside the loop. https://www.testmuai.com/blog/outcome-based-pricing-ai-agents-verification/
   - Caveat: a "resolution" is partly a human judgment (did the customer's problem go away), so state diff only covers the action-taking subset (refund issued, ticket status, field updated).
4. Insurance and audit pull: AIUC-1 certification uses independent technical testing against the live system, with quarterly retests, and ties insurance terms to results. Its own conflict-of-interest critique is noted. https://drata.com/blog/introducing-aiuc-1 and https://mindgard.ai/blog/aiuc-1-explained. It is a potential channel and a competitor-to-partner, not a customer yet.
5. Regulated demand signal in India: RBI FREE-AI (Aug 2025) recommends risk-based AI audits including independent third-party audits for high-risk cases, covering banks, NBFCs, payment operators and fintechs. It is advisory, not binding, and I found no agentic-specific RBI rule. https://rbi.org.in/Scripts/PublicationReportDetails.aspx?ID=1306 and https://www.legal500.com/developments/thought-leadership/rbis-free-ai-framework-navigating-the-legal-and-regulatory-landscape/
6. Funding in adjacent "trust for agents" categories: Beltic ($7.3M seed, Know Your Agent), t54 Labs ($5M seed). These do not verify outcomes. https://www.startupresearcher.com/news/beltic-raises-usd7-3-million-in-seed-funding and https://www.theblock.co/news/deals/2026-02-25-ripple-franklin-templeton-ai-agent-trust-startup-t54-labs-391273

## SINGLE BEST BEACHHEAD (hypothesis, not validated)

Small vertical-AI vendors whose agents write to a deterministic system of record, and who sell on a per-outcome or accuracy guarantee. Example: AP/bookkeeping/GST-filing/invoice-posting agents writing to Tally, Zoho Books, QuickBooks or an ERP.

Why this one:
- The vendor already holds write credentials, so read access is a non-issue.
- Ground truth exists (source document vs ledger entry, one invoice means one posted bill), so specs are small and templated per workflow, not per customer.
- The vendor has a sales reason to show its customers a "verified accuracy report" now. The Zendesk/Intercom market shows buyers and press asking who grades the vendor.
- Mid-size ($10-50 per active workflow per month, scaling to $500-2,000) is plausible, but this price point is a guess with no direct evidence.
- It fits what two engineers can deliver: a hosted verifier for 1-2 target systems with templated invariants (exactly-once, amount matches source, no collateral changes).

Runner-up: buyers of outcome-priced support agents who want to audit resolutions. Rejected as lead because "resolved" is subjective, the vendor controls the data, and buyers are large and slow.

Weak: internal ops teams on Salesforce/HubSpot/Zendesk. They are the likeliest to be served natively by the platform or by an engineer's one-off script.

## KILL CRITERIA (decide within 90 days)

Kill or pivot if any of these occur:
1. After 25 conversations with vertical-AI vendors and internal agent teams, fewer than 3 say they would pay at least $500/month for verification, or none will run a paid pilot.
2. Median spec authoring time per workflow exceeds about 4 hours, or more than 30% of first-pass FAIL verdicts turn out to be spec errors (VerifierBench-style false rejects). The product is then consulting.
3. Two or more prospects say "we do this with a SQL check in our eval tool," or Braintrust/LangSmith/Arize ship a connector-based state-diff scorer.
4. Prospects refuse any read credentials even in a customer-hosted deployment.
5. No signed paid pilot at $500 or more by day 90.

## COMPARISON: T33 vs "Settle" (exactly-once settlement for finance agents; 7 reviewers rated SERIOUS)

Verdict: T33 is stronger on problem evidence and market breadth, weaker on defensibility and on simplicity of the first sale. Overall still roughly equal, and neither clearly better.

Stronger than Settle:
- Pain evidence is wider and more independent: at least five separate benchmark and paper sources show the report-vs-state gap, versus Settle's single idempotency-based pain story.
- It is not killed by provider idempotency keys. Keys cut duplicates (LIMBO: 28% to 4%) but do not fix wrong values, collateral changes or false "done" reports. This is the main reviewer objection to Settle, and T33 largely sidesteps it.
- The outcome-pricing trust problem gives T33 a concrete buyer narrative (who audits the vendor's resolution count) that Settle lacks.

Weaker than Settle:
- Settle has a crisp, narrow, deterministic product (a ledger-side exactly-once guarantee). T33 requires per-workflow specs, which is the cost that collapses toward LLM-judge or services.
- T33 has more direct competition: open-source projects, five or more research efforts, and eval and platform vendors adjacent to its core.
- T33's horizontal framing invites incumbents. Settle's niche is narrower and closer to payments plumbing where these vendors do not go.

Practical implication: T33's best form is Settle-like. Narrow to one vertical workflow (e.g. AP posting) and ship templated invariants (exactly-once, amount matches source, no collateral change). That keeps T33's evidence advantage and Settle's tractability. Treat it as a combined wedge, not two competing theses.

## Source caveats
- LIMBO figures come from a secondary blog. I could not retrieve the primary arXiv text for 2609.29095.
- Bain's 91% review-time increase appears only via CIO Dive.
- Several research results (VeriCUA, Veritas, VerifierBench) were read from abstracts or secondary coverage. Veritas and VerifierBench PDFs would not parse.
- Platform capability claims (Salesforce, Microsoft, ServiceNow, HubSpot) are from vendor docs and marketing, not independent testing. I found no documented record-state assertions in any of them, which is an absence of evidence, not proof they will not ship.
- The EnterpriseOps-Gym leader name on the Artificial Analysis page could not be verified.
