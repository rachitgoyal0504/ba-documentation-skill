# Health insurance discovery guide

Purpose: support elicitation and review in this domain. Everything listed is a candidate unless confirmed by source material; do not add it to scope automatically.

## Terminology and roles
Common vocabulary: quote, premium, member, policy, endorsement, claim, broker. Confirm client-specific definitions.
Candidate actors: Applicant/policyholder, dependent, broker, sales, underwriting, policy service, claims, finance. Confirm permission, responsibility and data access for each.

## Process and modules
Candidate lifecycle: Lead/eligibility → quote → underwriting if applicable → payment → issue → service/endorse → claim/renew. Confirm actual states, triggers, handoffs and exceptions.
Possible functional areas: Plan eligibility and comparison; quote versions; members and dependents; payment/status; documents; policy servicing; broker visibility; claims intake and renewal are candidates.

## Discovery questions
Who can quote for whom? What is eligibility and underwriting referral logic? What makes a quote valid, and what happens on premium change? When does coverage start? Who can amend a policy?

## Rule and control discovery
Coverage dates, quote validity, duplicate members, referral vs automatic decision, permissible amendments, premium rounding and refunds; verify exact rules. Record condition, action, exception, owner, evidence, and acceptance test. Regulatory, security and privacy controls require confirmed jurisdiction and applicable policy; do not invent thresholds.

## Integration and data
Potential systems: Pricing, member eligibility, policy admin, payment gateway, document service, CRM, claims systems. For each confirmed interface identify event, owner, direction, fields, contract, failures and reconciliation. Confirm source of truth and sensitive data handling.

## Exception scenarios to investigate
Missing identity, quote expiration, underwriting referral, payment success but no issuance, duplicate callback, endorsement after renewal. Validate handling, retries, recovery responsibility and user messages before specifying.

## Useful deliverables
Policy lifecycle state matrix; member field mapping; quote/issue reconciliation; applicable local privacy/insurance obligations require validated sources. Keep assumptions, open decisions and confirmed requirements separate. Never copy actual client examples into public outputs.
