# Deliverable templates
Use applicable sections only; do not pad documents or assume every section is in scope.

## Understanding Document (UD)
Document control; executive summary; background/objective; proposed solution; scope and exclusions; user entity table (actor, purpose, access); module-wise scope grouped by user; integrations; assumptions; dependencies; open questions. For each feature state actor, capability, business outcome and confirmed boundaries. Keep high-level UDs concise.

## BRD
Document control; business context; objectives and success measures; stakeholder roles; current-state problems; target-state capabilities; scope/exclusions; business requirements (ID, statement, rationale, priority, source, status, owner); business rules; constraints; dependencies; risks; approval placeholders. Success measures are TBD when not supplied.

## FRD / SRS
Purpose; scope; system context; actors and permissions; functional requirements by module (ID, actor, trigger, preconditions, main flow, alternate/exception flow, validation, postconditions, source, status); interfaces; data requirements; NFRs; dependencies; acceptance criteria; traceability. SRS additionally describes confirmed system constraints and interface contracts. Distinguish requirements from architecture proposals.

## RFP analysis and queries
Matrix: Source | clause | requirement | actor/module | mandatory/optional/TBD | gap/conflict | impact | clarification. Prioritize scope, estimation and integration blockers. Ask one decision per question, avoid questions already answered, and group only if requested. Do not treat missing detail as exclusion.

## MOM
Meeting details; objective; attendees (only known); discussion summary; decisions (owner/status); action log (ID, action, owner, due date, status); open issues; next steps. Never invent attendees, deadlines or approvals.

## Executive summary
Business problem; objectives; proposed capabilities; expected business value (not invented metrics); boundaries; major dependencies; decisions required. Use concise stakeholder language.

## Gap analysis
ID | AS-IS evidence | TO-BE evidence | gap | business impact | proposed action | priority | owner/status. Unknown current state is a discovery gap, not a confirmed deficiency.

## Change request
CR ID | baseline requirement/version | proposed change | rationale | impacted modules/data/interfaces/tests | scope/schedule/cost impact (TBD if unestimated) | dependencies/risks | approval status. Do not overwrite baseline until authorized.

## Integration requirements
Interface ID | source/target | purpose | trigger/frequency | direction | data mapping | authentication/authorization | validation/errors/retries | reconciliation | ownership | source/status. Mark endpoint, protocol, SLA and field constraints TBD unless confirmed. Never include credentials.
