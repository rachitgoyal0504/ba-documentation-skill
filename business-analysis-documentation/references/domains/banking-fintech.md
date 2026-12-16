# Banking and fintech discovery guide

Purpose: support elicitation and review in this domain. Everything listed is a candidate unless confirmed by source material; do not add it to scope automatically.

## Terminology and roles
Common vocabulary: origination, KYC, loan, wallet, ledger, settlement, reconciliation. Confirm client-specific definitions.
Candidate actors: Customer, onboarding agent, credit/risk, operations, payment network, finance, compliance. Confirm permission, responsibility and data access for each.

## Process and modules
Candidate lifecycle: Onboard → eligibility/review → authorize account or product → transact/disburse → post/settle → reconcile → service. Confirm actual states, triggers, handoffs and exceptions.
Possible functional areas: Origination, scoring, underwriting, disbursement, repayment, collections, wallet funding/transfer/withdrawal, statements.

## Discovery questions
What is account eligibility and review ownership? Which limits, currency and fees apply? When is a transaction final? Who owns ledger entries and exceptions?

## Rule and control discovery
Balance vs available balance, duplicate requests, rounding, hold/release, repayment allocation, settlement suspense; verify rules. Record condition, action, exception, owner, evidence, and acceptance test. Regulatory, security and privacy controls require confirmed jurisdiction and applicable policy; do not invent thresholds.

## Integration and data
Potential systems: Identity verification, credit bureau, core banking, payment gateway/switch, ledger, notifications, reconciliation. For each confirmed interface identify event, owner, direction, fields, contract, failures and reconciliation. Confirm source of truth and sensitive data handling.

## Exception scenarios to investigate
Pending settlement, duplicate callbacks, reversal after posting, insufficient available funds, failed disbursement, manual exception. Validate handling, retries, recovery responsibility and user messages before specifying.

## Useful deliverables
Transaction state and ledger event matrix; confirmed jurisdiction/control mapping; never assume specific KYC, AML or retention obligations. Keep assumptions, open decisions and confirmed requirements separate. Never copy actual client examples into public outputs.
