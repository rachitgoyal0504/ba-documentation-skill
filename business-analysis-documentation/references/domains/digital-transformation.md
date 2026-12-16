# Digital transformation discovery guide

Purpose: support elicitation and review in this domain. Everything listed is a candidate unless confirmed by source material; do not add it to scope automatically.

## Terminology and roles
Common vocabulary: legacy, target state, migration, channel, adoption, cutover, parity. Confirm client-specific definitions.
Candidate actors: Sponsor, product owner, business SMEs, service team, IT architecture, data owners, vendor, support. Confirm permission, responsibility and data access for each.

## Process and modules
Candidate lifecycle: Assess current journey → map capability gaps → define target journey → migrate/integrate → validate → cutover → adoption review. Confirm actual states, triggers, handoffs and exceptions.
Possible functional areas: Customer journeys, platform replacement, feature parity, data migration, omnichannel case processes, operational change.

## Discovery questions
What business outcome and baseline drive migration? What is mandatory parity vs redesign? Which legacy integrations remain? What data needs migration, reconciliation and rollback?

## Rule and control discovery
Version lineage, shared record ownership, data freeze, dual run, cutover acceptance, access transition; decide explicitly. Record condition, action, exception, owner, evidence, and acceptance test. Regulatory, security and privacy controls require confirmed jurisdiction and applicable policy; do not invent thresholds.

## Integration and data
Potential systems: Legacy and target systems, API gateway, CRM, channel apps, data pipelines, monitoring/identity. For each confirmed interface identify event, owner, direction, fields, contract, failures and reconciliation. Confirm source of truth and sensitive data handling.

## Exception scenarios to investigate
Partial migration, missing legacy capability, duplicate channel cases, failed cutover, reconciliation gaps. Validate handling, retries, recovery responsibility and user messages before specifying.

## Useful deliverables
Capability parity matrix; legacy-target interface diff; migration wave and business acceptance; adoption metrics only when provided. Keep assumptions, open decisions and confirmed requirements separate. Never copy actual client examples into public outputs.
