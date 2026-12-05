# T33 brief: state-based outcome verification for production agents (iteration 2 candidate)

**Problem (evidence):**
- Agents' claims of success diverge from what actually changed in the system of record.
  - LIMBO (arXiv 2609.29095): agents reported success in 90% of the episodes in which they had duplicated an effect.
  - ERPBench (arXiv 2609.17885): agents saved an ERP form in up to 85% of runs but wrote the correct value in as few as 3%.
  - EnterpriseOps-Gym (arXiv 2603.13594): the best model reached 37.4%.
- Companies compensate with human review:
  - Bain: review time up about 91% while tasks completed rose 21%.
  - Aegis OS (arXiv 2611.08516): approval prompts on 45–57% of tool calls.
  - BCG: 42% expect agents to act without human approval by 2030, but 5% have the controls.

**Product idea:** an independent verifier that, after each agent task, reads the *actual* before/after state of the target systems (CRM, ERP, ticketing, billing, Git, DB). It does not rely on the agent's transcript or tool-call trace. It compares the observed diff against a declarative expected-outcome spec, written by hand or derived from the task, plus invariants such as "no other records changed", "amount matches source document" and "exactly one record created".

It outputs PASS / FAIL / NEEDS-REVIEW with evidence. Its purpose is to let teams replace blanket human review with exception-only review.

**How it differs from existing tools:**
- Observability and evals (LangSmith, Braintrust, Arize) grade traces and model outputs, often with an LLM judge.
- This grades the *world state*, deterministically where possible.
- Analogy: a reconciliation engine and assertion layer for agent work, the way accounting reconciles the ledger against the bank statement.

**Beachhead hypotheses (to test):**
- (a) Vertical-AI companies that must prove accuracy to their customers: AP, bookkeeping, RevOps, support-ops agents.
- (b) Internal ops teams running agents on Salesforce, HubSpot or Zendesk.
- (c) Agent-builder platforms wanting a "verified completion" badge.

**Why it might get MORE valuable as models improve:** more autonomy brings more volume and less human review, so independent verification becomes the control that auditors, customers and insurers rely on. Model self-verification is not independent.

**Known risks:**
- Writing specs is costly.
- Read access to customer systems is needed.
- Eval vendors could add "state checks".
- Platforms (Salesforce Agentforce testing, ServiceNow) may verify natively inside their own systems.
- Needs per-system connectors.
