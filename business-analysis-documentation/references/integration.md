# Integration and data specifications
Create records only for confirmed interfaces; use proposed candidates separately. Build:
- Interface inventory: INT-ID, source, target, owner, business event, direction, sync/async, frequency, contract version, status and source.
- API functional specification: purpose, trigger, actor/authorization, path/method/protocol (TBD if unavailable), preconditions, request/response mapping, business validations, status/error behaviors, timeout/retry/idempotency decisions, audit and reconciliation. No credentials or live tokens.
- Field mapping: MAP-ID, source system/entity/field, target system/entity/field, datatype, cardinality, mandatory condition, transformation, default/null behavior, lookup, validation, example (synthetic), source/status. Never silently infer precision or default.
- Data dictionary: entity/field, definition, type/length, permissible values, owner, classification, sensitivity, lifecycle, rule ID and source. Data retention/access requirements must be confirmed.
- Failure matrix: INT-ID, trigger/error, detected by, impact, business response, retry eligibility, alert/recovery owner, reconciliation, expected outcome.
- Migration comparison: legacy vs target contract, added/removed/renamed fields, behavior differences, affected consumers, compatibility, version cutover, validation and rollback decision. Do not assume parity from equal names.
For payments and other transactional integrations, ask about duplicate events, late callbacks, reversals, partial failure, transactional ownership, ledger/reconciliation and manual recovery; do not invent processing rules.
