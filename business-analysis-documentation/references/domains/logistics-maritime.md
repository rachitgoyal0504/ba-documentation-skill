# Maritime and logistics discovery guide

Purpose: support elicitation and review in this domain. Everything listed is a candidate unless confirmed by source material; do not add it to scope automatically.

## Terminology and roles
Common vocabulary: shipment, BL, container, vessel, ETA, gate pass, slot, warehouse. Confirm client-specific definitions.
Candidate actors: Consignee, broker, shipping line, port/terminal operations, transporter, warehouse team, finance. Confirm permission, responsibility and data access for each.

## Process and modules
Candidate lifecycle: Booking/manifest → arrivals → cargo availability → clearance/payment as applicable → appointment → gate pickup/delivery → close. Confirm actual states, triggers, handoffs and exceptions.
Possible functional areas: Shipment tracking, vessel schedule, BL/container lookup, invoices/payments, gate passes, appointments, inventory and handovers.

## Discovery questions
Which terminal and cargo types are in scope? Who may see BL/container data? Which system owns readiness? When is a slot valid? What happens for exceptions at gate?

## Rule and control discovery
Container status provenance, multi-container BL, time zone, appointment capacity, authorization, invoice settlement; confirm rules. Record condition, action, exception, owner, evidence, and acceptance test. Regulatory, security and privacy controls require confirmed jurisdiction and applicable policy; do not invent thresholds.

## Integration and data
Potential systems: Terminal operating system, vessel schedule, manifest/customs, payment, gate system, warehouse and CRM. For each confirmed interface identify event, owner, direction, fields, contract, failures and reconciliation. Confirm source of truth and sensitive data handling.

## Exception scenarios to investigate
Missing container, delayed vessel, partial release, appointment cancellation, payment pending, gate denial. Validate handling, retries, recovery responsibility and user messages before specifying.

## Useful deliverables
Actor-to-terminal scope matrix; shipment state transitions; event-time/source mapping; jurisdiction and third-party constraints TBD. Keep assumptions, open decisions and confirmed requirements separate. Never copy actual client examples into public outputs.
