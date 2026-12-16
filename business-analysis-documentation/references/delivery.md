# Delivery artifacts

## WBS and ballpark
Default columns: WBS ID | User/Actor | Module | Feature | High-level scope | Dependency/assumption | Source requirement IDs | Estimate (blank). Respect supplied estimation panel format. Break into estimable capabilities without adding unconfirmed work; flag shared or cross-cutting work and avoid duplicate counting. Separate optional scope. Include technical workstreams only if requested or confirmed; label suggestions. Never assign effort or cost without explicit estimation request and basis. Leave cells blank for estimator input when asked.

## User stories
Epic | Story ID | Requirement IDs | As a [actor], I want [capability], so that [value] | Priority | Acceptance criteria | Dependencies | Status. Use Given/When/Then for observable behavior. Include relevant positive, negative and boundary cases; do not invent validation rules. Split large stories by meaningful user outcome.

## RTM
Requirement ID | Source | Requirement | Status | Story/design reference | Test ID | Coverage status | Gap. Preserve stable IDs across versions; mark missing downstream links Not mapped, never fabricate coverage. Verify all confirmed in-scope requirements have a test or explicit gap. Exclusions stay visible but outside coverage denominator.

## UAT
Test ID | Requirement IDs | Module | Scenario | Priority | Preconditions | Test data | Steps | Expected result | Actual result | Status | Defect ID | Notes. Use synthetic or masked data. Include role permissions, failure, boundary and integration cases when supported by requirements. Do not mark tests passed or fill actual results before execution. Respect provided template and dropdown preferences. Define entry/exit criteria only as confirmed or proposed.

## Prioritization
Use existing priority definitions; otherwise propose Must/Should/Could/Won't and keep inferred ratings marked proposed. Never silently convert recommendations into signed-off scope.
## Agile delivery and validation
- INVEST: independent enough to plan, negotiable, valuable, estimable by team, appropriately small, testable. Identify which criterion fails; split by user outcome, not arbitrary technical layers.
- Epic -> feature -> story -> acceptance criterion. Backlog rows include ID, parent, actor, source, outcome, priority/status, dependency and estimate blank. Use the supplied Jira/Azure DevOps fields; CSV is import-ready only after mapping target project fields and escaping delimiters/formula-like inputs. Never write to an external backlog without permission.
- Definition of Ready: goal, source, constraints, criteria and unresolved blockers known. Definition of Done: team-agreed criteria, test, review and documentation; do not mark complete without evidence.
- Release plan: phases, objectives, feature IDs, dependencies, release criteria, unresolved decisions; dates and capacity TBD. MVP is a proposed smallest coherent journey, not agreed scope; compare exclusions. MoSCoW if requested; WSJF needs approved relative cost-of-delay components and job size, otherwise leave blank.
- Test scenarios describe intent and requirement IDs; cases include distinct test data, preconditions, steps, observable expected outcomes. Test boundaries and exceptions only for backed rules. Trace test execution separately from coverage.
