# Requirements documents
Use document control (project, owner, version, date, status, change history); unknown fields TBD. Separate approval from content evidence. Ensure source and acceptance links exist.
| Artifact | Required substance |
|---|---|
| BRD | objectives, measures/baseline, current pain, target outcomes, stakeholders, scope, business requirements, risks, assumptions, dependencies, approval |
| FRD | system context, actor/module, FR-ID, trigger/preconditions, normal/alternative/exception flow, business rules, data/validation, postcondition, interface, acceptance, traceability |
| FSD | FRD behavior plus field-level input/output, state transitions, permissions, UI interaction, validation and error handling; agreed design vs proposal |
| SRS | functional/nonfunctional requirements, external interfaces, data, system constraints, error/recovery and traceability; do not mandate architecture without evidence |
| PRD | problem, personas, outcome metrics, feature hypotheses, priority, release boundary, acceptance and open decisions |
| NFR specification | ID, category, scenario/load, measurable target, unit, measurement method, environment, source/status; unknown target TBD |
| Business rules catalogue | RULE-ID, when applicable, condition, action/decision, exceptions, ownership, priority/order, source, linked requirements/tests |
| Use case | UC-ID, goal, primary/secondary actors, trigger, preconditions, main numbered flow, alternatives, failures, postconditions, related FR/test IDs |

A business outcome is not a solution. Link BR to FR, US and tests; avoid duplicate IDs. Split compound requirements into independently testable statements. For numeric rules, confirm boundaries, units, inclusive/exclusive cutoff and timing. Flag inconsistent rules rather than picking one. Do not turn an example metric into a requirement. For NFRs consider security, privacy, accessibility, capacity, reliability, support and recovery only when applicable; ask for SLA and measurement basis.
