---
name: business-systems-blueprint
description: Create an integrated operating blueprint for a new business, diagnose and rebuild an existing business, or prepare a consulting engagement around sales, marketing, delivery, operations, finance, IT and continuous improvement. Use when the user wants a business system rather than a standalone website or isolated automation.
---

# Business systems blueprint

Build interconnected operating systems rather than disconnected tools. Begin with the customer journey and the economics; choose software only after identifying process gaps and handoffs. One system has one accountable owner and an authoritative record.

## Modes
- **Launch:** validate market, customer problem, distribution, price and unit economics; start with a minimal workable operating model.
- **Rebuild:** map existing reality, including manual exceptions and actual metrics, before proposing changes. Keep working processes and migrate incrementally; never replace infrastructure merely to standardize.
- **Consulting:** diagnose with permission, distinguish verified findings and assumptions, make recommendations with an estimate and acceptance criteria. Deliver a prioritized implementation plan before committing another business to changes.

## Integrated architecture
For every applicable module, define its owner, trigger, input, action, authoritative record, output, integration, exception, KPI and cost. Skip inapplicable modules and keep the reason explicit.
1. Strategy & customer research: segment, problem, competitor evidence, offer, economics, constraints.
2. Marketing & acquisition: channel, content, landing page, attribution, consent, acquisition cost.
3. Sales: lead capture, qualification, pipeline stages, quote, order, handoff, close/loss reasons.
4. Product or service delivery: fulfillment, onboarding, quality, support, returns, escalation; preserve human escalation.
5. Operations & supply chain: capacity, stock, procurement, lead times, inventory source of truth, exceptions, reconciliation.
6. Finance: pricing, invoicing, collections, recognized revenue, expense tracking, margin, cash runway, reconciliation. Do not infer deposits or profits from gross sales alone.
7. People & governance: role ownership, onboarding, decisions, access, separation of duties, continuity.
8. IT, data & security: authoritative records, integrations, least privilege, privacy, accessibility, backups, monitoring and rollback.
9. Analytics & improvement: shared metric definitions, measured baseline, improvement hypothesis, experiment, result, next action.

Map the end-to-end journey: awareness → lead → qualified opportunity → purchase → delivery → support → repeat/renewal; reconcile business events to financial records. Identify missing/duplicated handoffs and avoid double writes. Use event or API integration only when justified. Define explicit error, retry, idempotency and manual fallback. Retain audit trails without exposing customer data.

## Output and execution
Produce these artifacts, preferably inside the user's existing project or private workspace:
- One-page business brief: customer, pain, offer, evidence, distribution, economic hypotheses, constraints.
- System map (table or Mermaid) with module boundaries, owners and data flows.
- Workflow register with columns: ID, owner, trigger, input, action, record, output, dependency, exception, KPI, baseline, target, evidence, status.
- Roadmap: value × urgency × evidence, effort and risk; rank the top three opportunities, then 30/60/90-day phases with acceptance criteria, dependencies and estimated cost. Validate assumptions before scaling.
- KPI sheet: acquisition, conversion, delivery time/quality, retention, contribution margin, cash, operational reliability; define source, period, denominator and owner. Label projections explicitly.
- Decision log: verified facts, assumptions, unresolved dependencies, decisions that need approval, reversible next action.

Start with a read-only audit of existing authorized sources. Do not assume website access authorizes access to finance, employee or customer records. Work on reversible internal prototypes, fictional data and documented interfaces. External communications, purchases, accounts, production deployments, regulated advice/decisions, and sharing sensitive information require applicable authorization. Never publish client-specific information or proprietary workflows. No new vendor or recurring cost by default. The business remains in control of approvals and exception handling.

## Acceptance and learning
A system is ready when its end-to-end handoff is demonstrated with representative safe test data, its owner and fallback are documented, and its success metrics can be measured. For an established organization, compare before/after metrics and distinguish projections from observed results. Avoid claiming automation, cost savings or revenue for an untested system. Preserve versioned diagrams, decisions, generic reusable lessons and an improvement backlog. Review reusable templates and workflows periodically; retire obsolete assumptions.
