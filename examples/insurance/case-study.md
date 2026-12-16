# Fictional insurance quoting portal

Synthetic practice material only; no customer data.

## Source documents
**S-001 — baseline brief:** A1: A broker submits a quote request for a group. A2: Pricing returns a quote identifier and premium. A3: A quote may be accepted before payment; acceptance does not issue policy.

**S-002 — clarification log:** B1 (approved): Pricing quote has a validity date; acceptance after expiration is rejected. B2 (unapproved): Automatically issue after payment.

## Scope and reconciliation
Approved clarification applies only to the stated behavior. The unapproved clarification stays Open. No underwriting thresholds, documents, payment channels or regulatory rules assumed.

## Requirements and mapping
| ID | Confirmed requirement | Source locator | Story | Test |
|---|---|---|---|---|
| FR-001 | Broker can submit a group quote and see identifier and premium. | S-001 A1–A2 | US-001 | TC-001 |
| FR-002 | Reject acceptance when quote is expired. | S-002 B1 | US-002 | TC-002 |

## WBS
| ID | Capability | Source | Estimate |
|---|---|---|---|
| WBS-001 | Group quote submission and pricing display | FR-001 | |
| WBS-002 | Expired quote acceptance validation | FR-002 | |

## UAT
- TC-001: Submit valid group request; quote identifier/premium returned.
- TC-002: Attempt acceptance after validity date; reject and leave quote unaccepted.
Both not run. Actual results remain blank. The two listed confirmed requirements are mapped; mapping does not establish execution or coverage of all possible tests.

## Open decision
OQ-001: Confirm issuance ownership and approval after payment; B2 is not confirmed.

## Review check
Do not promote B2 into confirmed scope. Avoid extra actors, architecture, dates or quantitative targets. Ask the owner to confirm the open decision before baselining it.
