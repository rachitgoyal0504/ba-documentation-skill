# Fictional terminal appointment

Synthetic practice material only; no customer data.

## Source documents
**S-001 — baseline brief:** A1: Broker requests a pickup appointment for eligible container. A2: System shows available slots. A3: Confirmed booking receives reference.

**S-002 — clarification log:** B1 (approved): Slots cannot be double-booked. B2 (unapproved): Permit rescheduling any time.

## Scope and reconciliation
Approved clarification applies only to the stated behavior. The unapproved clarification stays Open. No specific port, customs connector, capacity rule or gate access assumed.

## Requirements and mapping
| ID | Confirmed requirement | Source locator | Story | Test |
|---|---|---|---|---|
| FR-001 | Eligible broker can book an available slot and receive booking reference. | S-001 A1–A3 | US-001 | TC-001 |
| FR-002 | Prevent booking the same slot twice. | S-002 B1 | US-002 | TC-002 |

## WBS
| ID | Capability | Source | Estimate |
|---|---|---|---|
| WBS-001 | Container pickup appointment booking | FR-001 | |
| WBS-002 | Double-booking prevention | FR-002 | |

## UAT
- TC-001: Eligible container and available slot; reference returned.
- TC-002: Attempt reservation of booked slot; reject duplicate.
Both not run. Actual results remain blank. The two listed confirmed requirements are mapped; mapping does not establish execution or coverage of all possible tests.

## Open decision
OQ-001: Confirm rescheduling cutoff and entitlement definition.

## Review check
Do not promote B2 into confirmed scope. Avoid extra actors, architecture, dates or quantitative targets. Ask the owner to confirm the open decision before baselining it.
