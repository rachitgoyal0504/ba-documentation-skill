# ERP and CRM discovery guide

Purpose: support elicitation and review in this domain. Everything listed is a candidate unless confirmed by source material; do not add it to scope automatically.

## Terminology and roles
Common vocabulary: lead, opportunity, master data, purchase order, goods receipt, inventory, invoice, case. Confirm client-specific definitions.
Candidate actors: Sales, customer service, procurement, warehouse, operations, accounting, admin. Confirm permission, responsibility and data access for each.

## Process and modules
Candidate lifecycle: Lead → opportunity → order → fulfilment → invoice → service; procurement request → PO → receipt → invoice if in scope. Confirm actual states, triggers, handoffs and exceptions.
Possible functional areas: Lead/opportunity and CRM cases; master data; approval flow; purchasing; inventory; order management; reporting.

## Discovery questions
Which standard functionality is confirmed? Which process needs configuration or customization? Who owns master data? Which approval thresholds and roles apply?

## Rule and control discovery
Duplicate masters, role segregation, stock reservation, units of measure, matching tolerances, order cancellation; verify. Record condition, action, exception, owner, evidence, and acceptance test. Regulatory, security and privacy controls require confirmed jurisdiction and applicable policy; do not invent thresholds.

## Integration and data
Potential systems: ERP/CRM platform, identity, inventory, finance, vendor/customer portals, BI. For each confirmed interface identify event, owner, direction, fields, contract, failures and reconciliation. Confirm source of truth and sensitive data handling.

## Exception scenarios to investigate
Partial receipts, duplicate customer, approval rejection, order change after posting, system sync failure. Validate handling, retries, recovery responsibility and user messages before specifying.

## Useful deliverables
Fit-gap matrix with standard capability source; ownership and migration mapping; never claim vendor features without confirming version. Keep assumptions, open decisions and confirmed requirements separate. Never copy actual client examples into public outputs.
