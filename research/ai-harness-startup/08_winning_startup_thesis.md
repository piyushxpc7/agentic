# 08 — Strongest Surviving Thesis: "Countersign" (VALIDATE FIRST)

The v1 thesis "Settle" was rejected by red-team round 1. It is archived at `raw/08_v1_settle_REJECTED.md`.

This is the merged thesis T34 that survived round 2 as SERIOUS-but-not-fatal. It scores 56.5/100, which is **below the BUILD bar**. Read it as a structured hypothesis to validate, not a recommendation to build.

Labels: **[V]** verified source; **[A]** assumption; **[S]** scenario.

## A. Fundamentals

**Name:** Countersign (placeholder; trademark not checked).

**One-sentence pitch:** Countersign independently checks what an AI agent *actually changed* in the system of record, then passes, fails or flags each task with evidence. Finance-agent vendors can prove their accuracy, and their customers can stop re-reviewing every entry.

**In plain language:**
- When an AI bookkeeper says "I posted the invoice," today someone has to open QuickBooks and check.
- Countersign does that check automatically and the same way every time. It reads the accounting system before and after the agent works and confirms four things:
  - exactly one bill was created for the invoice;
  - the amount, vendor, date, tax and account match the source document;
  - nothing else changed;
  - the agent's own "done" report matches reality.
- Only mismatches go to a human.

**The problem:**
- Agents report success when the world disagrees.
  - LIMBO: agents reported success in 90% of the episodes in which they had duplicated an effect. [V: arXiv 2609.29095]
  - ERPBench: agents saved ERP records in up to 85% of runs but wrote the correct value in as few as 3%. [V: arXiv 2609.17885]
  - EnterpriseOps-Gym: the best model reached 37.4% on stateful enterprise tasks. [V: arXiv 2603.13594]
- The cost lands on human reviewers.
  - Bain: review time up about 91% while tasks completed rose 21%. That figure is for coding and is secondhand via CIO Dive. [V-secondary]
  - BCG: 42% expect agents to act without human approval by 2030, but 5% have the controls. [V-snippet]

**Why existing approaches fail:**
- Eval and observability vendors grade *traces* and model outputs, often with LLM judges.
- Platform tools also grade traces, parameters or LLM-judge scores: Agentforce Testing Center, Copilot Studio, AgentCore Evaluations, ServiceNow AI Control Tower. [V: raw/t33_market.md, raw/t33_redteam.md]
- None reads the target system's real state in production and checks it against a deterministic spec.
- Provider idempotency keys prevent some duplicates. They do nothing about wrong values or false "done" reports. [V: LIMBO]

**Why 2026:**
- Agents moved from drafting to posting.
- State-grounded evaluation became a research paradigm this year: ERPBench, EnterpriseOps-Gym, proxy-state evaluation 2602.16246.
- The same research shows *automatic* verifier generation is still weak (VerifierBench 2610.28679: 10.6–62.1 normalized balanced accuracy). So hand-engineered, templated verification for high-value workflows is the practical product today.

**Why an independent company:** independence *is* the product. A vendor grading its own agent, or a platform grading its own agent, is not an independent check. This is the same reason auditors exist.

**Why it should get MORE valuable as models improve:**
- More autonomy means more volume and less human review, so the independent check carries more weight.
- This is an argument, not evidence. Counter-risk: if agents become reliably accurate, buyers may stop paying for checks. Auditing persists in finance regardless of how good accountants are, which supports the argument.

## B. Concrete customer scenario

**Who [A]:** a 10–50 person vertical-AI vendor selling an AP or bookkeeping agent that posts to QuickBooks Online or Xero for SMB clients, or an accounting firm running such agents. Their customer's controller spot-checks entries, and accuracy is the vendor's main sales claim.

**Before [A, to verify in interviews]:**
- The vendor's ops staff or the client's bookkeeper re-checks a sample, or all, of the agent's postings.
- Errors surface at month-end close: a wrong GL code, a duplicate bill, a tax mismatch.
- The vendor cannot show a credible accuracy number to prospects. It is "trust us" plus anecdotes.

**After:**
1. The agent finishes task `inv-8812`.
2. Countersign's customer-hosted worker pulls the QBO change set for that time window. QBO ChangeDataCapture endpoint [A: confirm in week 1].
3. It applies the "AP bill posting" template:
   - exactly one new Bill references source doc `inv-8812`;
   - its fields equal the values extracted from the PDF by a deterministic parser or the vendor's extraction, within tolerances;
   - there are no other mutated objects;
   - the payment schedule matches terms.
4. Verdict: PASS (silent), FAIL (evidence diff to the vendor's queue), or NEEDS-REVIEW (ambiguous, for example a still-in-flight write).
5. A weekly "verified accuracy" report goes to the vendor, which can share it with its clients.

**Metrics:**
- Share of tasks auto-passed.
- Human review hours per 1,000 tasks, before vs after.
- Escaped errors found at close.
- Spec false-alarm rate. Kill threshold: over 30% of FAILs being spec errors.

**Who pays [A]:** the vendor's CEO or CTO, from the ops/QA budget (human reviewers) or as a sales asset (accuracy proof).

**Buy vs build:**
- A vendor can write SQL-style checks for its own workflow. Red-team expects some to answer "we do this with a SQL scorer".
- The pitch is: maintained templates across QBO, Xero and later Zoho, NetSuite and Tally; independence; and shareable evidence.
- **Whether that beats DIY is the core unknown.**

## C. Research foundation (honest mapping)

| Paper (verified 2026) | What it gives Countersign | Status |
|---|---|---|
| ERPBench 2609.17885 | State-grounded grading paradigm for ERP. Evidence that "saved" ≠ "correct". | Benchmark-validated, not production |
| EnterpriseOps-Gym 2603.13594 | Hand-written SQL state checks over 164 tables as the grading model | Benchmark |
| LIMBO 2609.29095 | Agents' self-reports are unreliable (90%). Duplicates from in-flight writes need a NEEDS-REVIEW state, because they are provably undecidable without bounds. | Sandbox, 25,930 episodes |
| VerifierBench 2610.28679 | Do NOT auto-generate verifiers. Use templates plus human-authored invariants. | Benchmark (negative result, informative) |
| Proxy-state evaluation 2602.16246 (PayPal) | Fallback when real state is unavailable. Flags LLM-judge drift risk. | Validated in their setting |
| Atomix 2602.14849 / Idempotency Is Not Recovery 2611.23353 / Permission to Retry 2610.31916 | Effect taxonomy (P1/P2/P3) and three-valued reconciliation (effect / non-effect / unknown), reused for the duplicate and in-flight checks | Synthetic targets only |

**Reusable OSS:** Atomix (Apache-2.0); remit-contract (MIT). JanusState and endstate exist as references, licences unverified.

**Built internally:** connectors (read-only change capture), the template DSL and evaluator, the source-document field extractor or integration with the vendor's own, and the evidence report.

## E. Market and business model (assumptions flagged)

- **Beachhead:** vertical-AI finance-agent vendors.
  - YC finance and accounting directory: 124 companies; about 21 of the first 50 loaded are finance-ops agents. [V-partial]
  - Estimated 50–150 software buyers. [A]
  - Secondary: accounting and bookkeeping firms running agents. Count unknown. [A]
- **Pricing [A]:**
  - Free OSS engine.
  - $500/month: 1 workflow template, 5k verified tasks.
  - $1,500–2,000/month: multiple templates, client-shareable reports.
  - Per-verified-task overage.
- **SOM [S]:** 30–60 vendors × $12–24k ≈ $0.4–1.4M ARR. **This is NOT venture-scale by itself.**
- **Venture path [S, speculative]:**
  - Templates for every high-value agent workflow (AR, payroll, CRM updates, ticket resolution).
  - Then the neutral verification record that outcome-based billing, auditors and AI insurers (AIUC-1-style) rely on.
  - Outcome pricing is only about 10% of AI meters today (Bain Aug 2026) [V]. That wedge is future, not present.
- **Gross margin:** read-only checks are cheap compute, so 80%+ is plausible. [A]
- **Sales cycle:** 2–6 weeks for startup vendors [A]. Mid-market and enterprise is gated by SOC 2 Type II, 6–15 months [V-vendor blogs].

## F. Defensibility (realistic)
- **Year 1: weak.** OSS clones are easy, and eval vendors have the primitives (Braintrust stateful evals, LangSmith state assertions).
- **Possible compounding:**
  - a library of maintained workflow templates with measured false-alarm rates;
  - a cross-vendor verified-accuracy dataset (benchmarks per workflow);
  - becoming the "countersignature" that a vendor's customers ask for, a trust-brand network effect like SOC 2 badges.
- None of this is proven.

## G. VC view
- **Fundable signals:** state-aware testing raised money in 2026 (Arga $10M seed, Veris $8.5M). Evals consolidated at high prices (Arize→Dynatrace $915M). Tuck-in exits are common.
- **Likely rejection:** "feature of Braintrust/LangSmith"; "small beachhead"; "no proof of payment".
- **Needed before raising:**
  - at least 5 paying vendors;
  - a measured review-hours reduction of at least 50% at 2 or more of them;
  - one vendor using the report in its own sales;
  - spec false alarms under 10%.
