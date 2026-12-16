# Fictional wallet transfer

Synthetic practice material only; no customer data.

## Source documents
**S-001 — baseline brief:** A1: An authenticated user initiates transfer with amount and recipient. A2: A successful transfer returns transaction ID. A3: Balance is reduced only once.

**S-002 — clarification log:** B1 (approved): Duplicate transaction identifier must not debit twice. B2 (unapproved): Allow international transfers.

## Scope and reconciliation
Approved clarification applies only to the stated behavior. The unapproved clarification stays Open. No KYC threshold, fees, ledger architecture or bank integration assumed.

## Requirements and mapping
| ID | Confirmed requirement | Source locator | Story | Test |
|---|---|---|---|---|
| FR-001 | Authenticated user submits amount and recipient and receives transaction ID on success. | S-001 A1–A2 | US-001 | TC-001 |
| FR-002 | Duplicate transaction identifier must not create a second debit. | S-001 A3; S-002 B1 | US-002 | TC-002 |

## WBS
| ID | Capability | Source | Estimate |
|---|---|---|---|
| WBS-001 | Transfer initiation and transaction reference | FR-001 | |
| WBS-002 | Duplicate transaction debit prevention | FR-002 | |

## UAT
- TC-001: Submit valid transfer; success has ID.
- TC-002: Replay same transaction ID; ledger shows at most one debit.
Both not run. Actual results remain blank. The two listed confirmed requirements are mapped; mapping does not establish execution or coverage of all possible tests.

## Open decision
OQ-001: Confirm allowed currencies, destination and limits before adding cross-border flows.

## Review check
Do not promote B2 into confirmed scope. Avoid extra actors, architecture, dates or quantitative targets. Ask the owner to confirm the open decision before baselining it.
