# HRMS and payroll discovery guide

Purpose: support elicitation and review in this domain. Everything listed is a candidate unless confirmed by source material; do not add it to scope automatically.

## Terminology and roles
Common vocabulary: requisition, candidate, employee, attendance, pay element, payroll run, separation. Confirm client-specific definitions.
Candidate actors: Candidate, recruiter, hiring manager, employee, HR, payroll, finance, administrator. Confirm permission, responsibility and data access for each.

## Process and modules
Candidate lifecycle: Requisition → selection → onboarding → employee/attendance lifecycle → payroll validation → payout → separation. Confirm actual states, triggers, handoffs and exceptions.
Possible functional areas: Recruitment, interview stages, onboarding checklist, employee portal, attendance, pay components, payslips, approvals and exit.

## Discovery questions
Which employment types and locations? Who approves each step? What are pay periods and cutoff rules? Which exceptions are manual?

## Rule and control discovery
Effective dates, attendance corrections, duplicate employee, approval hierarchy, salary components, deductions/rounding; do not infer tax rules. Record condition, action, exception, owner, evidence, and acceptance test. Regulatory, security and privacy controls require confirmed jurisdiction and applicable policy; do not invent thresholds.

## Integration and data
Potential systems: Recruitment/ATS, identity, attendance, HR core, payroll, banking and finance. For each confirmed interface identify event, owner, direction, fields, contract, failures and reconciliation. Confirm source of truth and sensitive data handling.

## Exception scenarios to investigate
Declined offer, onboarding incomplete, retro change, failed payout, employee separation before cutoff. Validate handling, retries, recovery responsibility and user messages before specifying.

## Useful deliverables
Lifecycle state/permission matrix; payroll component and cutoff decision register; protect HR and salary data. Keep assumptions, open decisions and confirmed requirements separate. Never copy actual client examples into public outputs.
