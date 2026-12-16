# Functional modeling

## Actors and permissions
Use Actor | Responsibility | Allowed actions | Restricted actions | Source/status. Do not infer admin access, maker-checker or approval hierarchy. Explicitly identify system actors and external parties when evidenced.

## Feature specification
Use ID, module, feature name, actor, business intent, preconditions, normal flow, alternative flows, exception handling, data/validation, business rules, outputs, dependency, acceptance criteria and source/status as applicable. Keep one behavior per requirement. Avoid vague terms like fast, seamless or user-friendly without measurable criteria.

## Process mapping
Separate AS-IS from TO-BE. Identify start/end, actor lanes, handoffs, decisions, rejection/rework, external systems and failure paths. Label proposed flows. Mermaid example (synthetic):

```mermaid
flowchart TD
 A[Submit request] --> B{Required data present?}
 B -->|No| C[Request correction]
 C --> A
 B -->|Yes| D[Record request]
 D --> E[End]
```

If swimlanes are required use subgraphs per actor or a lane table; do not call a generic flowchart BPMN-compliant. Use BPMN notation only when supported and validated.

## NFR discovery
Consider performance, availability, security, privacy, accessibility, audit, retention, localization, scalability, recovery and support. Include only applicable confirmed targets; ask for missing measurable thresholds. Do not infer legal compliance from domain alone.
## Modeling output contracts
AS-IS: evidence-backed actor, system, step, data, handoff, bottleneck and decision. TO-BE: same structure plus changed capability and expected outcome. Use distinct diagrams; validate all branches terminate or loop intentionally.
Swimlane: one lane per actual actor; handoffs explicit; keep system responsibility separate. For BPMN requested without validated BPMN tooling label Mermaid as conceptual, not compliant BPMN.
DFD: context diagram (external actors, system boundary, named input/output flows); level 1 processes, stores and data flows. Balance external flows and avoid inventing stores; no control flow labels in data-flow diagram.
User journey: persona, stage, goal, touchpoint, evidenced pain, opportunity (proposed).
