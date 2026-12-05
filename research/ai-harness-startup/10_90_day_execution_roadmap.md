# 10 — 90-Day Execution Roadmap (validation-gated)

**Rule:** do not build the platform until the gates pass. Each phase ends with a go/kill decision. The kill criteria come from the independent red-team (`raw/t33_redteam.md`).

**Smallest product someone might pay for:** a customer-hosted worker that verifies ONE workflow ("AP bill posted to QuickBooks Online") and produces exception alerts plus a weekly accuracy report.

## Days 1–7: Customer discovery and technical feasibility

**Deliverables:**
1. A list of 60+ target vendors, built from the YC directory (finance and accounting, all 124), Product Hunt, LinkedIn and "AI bookkeeping/AP agent" searches. Record each one's system of record (QBO / Xero / NetSuite / Zoho / Tally).
2. 25 outreach messages per day. Lead with a free "agent accuracy audit": we run read-only checks on your sandbox or historical postings and send you the report.
3. A technical spike against QBO and Xero sandboxes:
   - confirm the change-capture APIs (QBO ChangeDataCapture, Xero If-Modified-Since);
   - measure read-after-write lag across 500 writes;
   - confirm the memo/private-note fields can carry an intent id.

**Acceptance criteria:**
- At least 10 discovery calls booked.
- Lag measured with a p99 figure.
- CDC returns the Bill, Line and Vendor objects needed.

**Commercial validation questions:**
- How do you check agent accuracy today?
- How many people-hours a week does that take?
- Has an error escaped to a client?
- Would a third-party accuracy report help you sell?

**Kill / pivot:**
- Fewer than 4 of 10 calls describe recurring manual review costing over 10 hours a week, or
- most say "we already do this with a SQL scorer and it's fine".

If either holds, stop T34 and reassess. Fallback options: become an OSS project, or switch the beachhead to accounting firms.

## Days 8–30: Core MVP

**Deliverables:**
- Worker (Docker) with the QBO connector.
- Template DSL with 5 invariants: exactly-one, field-equality, collateral-change, claim-consistency, in-flight window.
- AP-bill template.
- CLI report.
- Minimal cloud exception UI.
- Python SDK.
- Golden fixture suite of 50 good and 50 bad cases.
- LIMBO-style fault-injection runs on the QBO sandbox.

**Acceptance criteria:**
- 100% detection on the bad fixtures.
- Under 5% false alarms on the good fixtures.
- In-flight cases produce NEEDS-REVIEW, never PASS.
- Install takes under 1 hour.

**Dependencies:** Intuit developer account (sandbox is free; production keys need Intuit's app assessment, which takes time); Xero developer account.

**Commercial:** 3 design partners signed (free in exchange for data and feedback, with a written commitment to convert to paid at day 60 if the metrics are met).

## Days 31–60: Design partners and real-world testing

**Deliverables:**
- Running on 3 partners' real (or sandbox-mirrored) workflows.
- Xero connector.
- Weekly accuracy report.
- Measurements of reviewer-hours before and after, and of escaped errors.

**Acceptance criteria:**
- At least 2 partners auto-pass 60% or more of tasks.
- Spec false alarms under 10%.
- Spec authoring takes under 4 hours per workflow.

**Kill:**
- Over 30% of FAILs are spec errors, or
- partners refuse even read-only, customer-hosted access.

**Commercial:** a pricing conversation with each partner, plus 10 more discovery calls.

## Days 61–90: Paid pilots, ROI and refinement

**Deliverables:**
- Paid conversions at $500–2,000/month.
- ROI one-pagers per partner: hours saved × loaded cost, and errors caught.
- Shareable client-facing accuracy report.
- OSS release of the engine (open-core).
- Start of SOC 2 readiness.

**Acceptance criteria (GO for a seed narrative):**
- At least 1 signed paid customer, which is the stated milestone.
- At least 3 of 25 serious prospects willing to pay $500 or more per month.
- 1 measured review-hours reduction of at least 50%.

**Kill (red-team criteria):** fewer than 3 of 25 prospects will pay $500 or more, or no signed paid pilot by day 90. Then stop. Release the engine as OSS and reassess, with the research ledger kept for the next thesis.

## Two-person split
- **Engineer A:** connectors, change capture and the fault-injection harness.
- **Engineer B:** template engine, cloud UI and the customer-discovery lead.
- Both: at least 5 customer calls a week for all 90 days.
