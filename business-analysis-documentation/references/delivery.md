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
