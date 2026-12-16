# Quality gates
Before returning a deliverable check:
- Evidence: all confirmed requirements have a real source; unsupported content is labeled; contradictions and unreadable inputs disclosed.
- Scope: actors, features, exclusions and dependencies align across sections; no unrequested scope introduced.
- Requirements: unique IDs, atomic statements, clear actors and outcomes, feasible acceptance criteria; terminology consistent.
- Workflow: relevant alternate and failure paths, role boundaries, handoffs and data states covered or explicitly unresolved.
- Traceability: linked IDs exist; duplicate IDs removed; missing mappings flagged. Coverage ratio uses unique confirmed in-scope requirements with mapped tests divided by total confirmed in-scope requirements; report N/A when denominator is zero. Mapping does not imply execution or passage.
- Delivery: no invented estimates, legal claims, approval statuses, actual test results or dates.
- Presentation: requested template and level of detail followed; tables readable; placeholders intentional; no confidential data in public examples.

For document review, return Issue ID | Severity | Exact section/module | Finding | Evidence | Suggested correction | Impact. Severity: Critical (blocks safe delivery/sign-off), High (material scope or behavior ambiguity), Medium (quality/coverage gap), Low (editorial). Treat severity as assessment, not client approval.
## Additional gates
Verify approved vs sourced statuses, provenance and version lineage, data minimization, domain guidance marked as discovery, solution-neutral wording, impact of edits on dependent IDs and documented test coverage gaps. For deliberate exclusions no coverage penalty. For a targeted document review identify exact section/module, evidence and proposed replacement; if no section locator is available say so. Use the [review rubric](review.md) only when scoring is requested.
