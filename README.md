# F106 Agentic Employment Compliance

**Maturity:** L3 Gold Standard  
**Version:** 1.0.0

A governed five-agent reference architecture for employment-compliance support across policy review, jurisdiction scoping, worker classification, wage-and-hour analysis, leave and accommodation review, workplace-rights triage, evidence and privacy review, risk escalation, and qualified HR or legal approval.

F106 is advisory and fail closed. It supports employment-compliance analysis and case preparation without transferring hiring, discipline, termination, accommodation, classification, legal-advice, or external-submission authority to an automated system.

## Employment-compliance lifecycle

```text
employment context + jurisdiction
              |
              v
         policy review
              |
              v
    classification analysis
              |
              v
 workplace-rights issue review
              |
              v
        risk assessment
              |
              v
 qualified HR/legal review
```

The workflow is fail closed. Jurisdiction uncertainty, unresolved classification risk, wage-and-hour gaps, unresolved leave or accommodation obligations, discrimination or retaliation risk, employee privacy concerns, missing evidence provenance, unsupported conclusions, or missing qualified approval prevent release.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Policy Agent | Maps applicable employment policies, internal rules, procedures, and identified legal requirements | What policy and compliance framework governs the issue? |
| Classification Agent | Reviews worker-status and classification factors | Is worker classification sufficiently reviewed without making a binding determination? |
| Workplace Issue Agent | Structures workplace concerns involving pay, leave, accommodation, discrimination, harassment, retaliation, and related rights | What employment-rights issues require qualified review or escalation? |
| Risk Agent | Assesses evidence, severity, privacy, operational risk, and unresolved compliance concerns | Which risks remain unresolved and which require escalation? |
| Employment Review Agent | Performs independent final review before release of the advisory package | Is the matter sufficiently reviewed for qualified HR or legal action? |

The agents support structured analysis. They do not independently exercise employment, disciplinary, accommodation, classification, legal, or submission authority.

## Repository structure

```text
AGENTS/
├── policy_agent.py
├── classification_agent.py
├── workplace_issue_agent.py
├── risk_agent.py
└── employment_review_agent.py

SKILLS/
├── policy_review.py
├── classification_review.py
├── workplace_issue_triage.py
├── evidence_discipline.py
└── human_review.py

TOOLS/
├── policy_index.py
├── classification_matrix.py
├── issue_register.py
├── evidence_tracker.py
└── risk_matrix.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

The architecture separates employment-compliance reasoning from deterministic policy indexing, classification-factor mapping, issue tracking, evidence tracking, and risk scoring while keeping governance and evaluation explicit.

## Employment context

A governed case can include:

```text
worker_id_or_reference
worker_relationship
job_or_role
work_location
jurisdiction
work_schedule
pay_structure
classification
leave_status
accommodation_request
policy_context
complaint_or_issue
manager_involvement
prior_actions
evidence
privacy_classification
review_owner
```

The system should identify missing facts rather than silently infer an employee's legal status, rights, or obligations.

## Jurisdiction review

Employment obligations vary by country, state, province, locality, industry, collective-bargaining context, public-sector status, worker status, and other factors.

The reference policy therefore requires `jurisdiction_reviewed` before release.

Relevant scope can include:

- primary work location
- remote-work location
- employer location
- employing entity
- temporary assignment
- cross-border work
- union or collective-bargaining coverage
- public versus private sector
- industry-specific requirements

`jurisdiction_uncertain` is a fail-closed blocker.

F106 does not make a binding legal determination that a particular employment law applies.

## Policy review

`SKILLS/policy_review.py` and `TOOLS/policy_index.py` support structured policy review.

Policy review can include:

- employee handbook provisions
- compensation policies
- leave policies
- accommodation procedures
- anti-discrimination policies
- anti-harassment policies
- retaliation policies
- discipline procedures
- attendance policies
- remote-work rules
- monitoring and privacy policies
- complaint procedures
- escalation requirements

Internal policy is not automatically equivalent to applicable law. The system should distinguish internal rules, contractual commitments, collective-bargaining provisions, and legal requirements.

## Worker classification

`SKILLS/classification_review.py` and `TOOLS/classification_matrix.py` support structured classification analysis.

Potential classifications can include:

- employee
- independent contractor
- temporary worker
- intern
- volunteer
- consultant
- exempt employee
- nonexempt employee
- full-time
- part-time

The relevant factors depend on jurisdiction and context.

A classification matrix can organize evidence but cannot make a binding legal determination.

`classification_risk_unresolved` blocks release.

## Employee versus independent contractor boundary

Worker classification can affect wage, tax, benefit, leave, insurance, and other obligations.

Review may consider factors such as:

- control over work
- independence
- economic dependence
- tools and equipment
- opportunity for profit or loss
- permanence
- integration into the business
- contractual terms
- jurisdiction-specific tests

No single generic checklist should be represented as universally controlling.

`classification_determination` is a protected action.

## Exempt versus nonexempt review

Where relevant, classification analysis can distinguish role title from actual duties and compensation structure.

Potential review points can include:

- salary basis
- salary threshold where applicable
- primary duties
- discretion and independent judgment
- executive or supervisory functions
- administrative work
- professional duties
- computer-related duties
- outside sales

F106 does not autonomously determine exempt status.

## Wage-and-hour review

The reference policy requires `wage_hour_reviewed`.

Review can include:

- minimum wage
- overtime
- hours worked
- timekeeping
- meal periods
- rest periods
- on-call time
- travel time
- training time
- off-the-clock work
- deductions
- commissions
- bonuses
- final pay
- expense reimbursement

A `wage_hour_gap` blocks release.

The system should not assume that a pay practice is lawful simply because it is documented or historically used.

## Timekeeping and payroll evidence

Relevant evidence can include:

- time records
- schedules
- payroll records
- manager approvals
- pay statements
- policy acknowledgments
- employee communications
- expense records

Evidence should remain traceable to source and period.

## Leave review

Leave obligations can depend on jurisdiction, employer size, tenure, hours worked, reason for leave, protected status, collective-bargaining terms, and other facts.

Potential leave categories can include:

- medical leave
- family leave
- parental leave
- pregnancy-related leave
- military leave
- bereavement leave
- jury duty
- voting leave
- sick leave
- disability-related leave
- workers' compensation related leave

F106 can organize the issue and dependencies but cannot make a binding eligibility determination.

## Accommodation review

Accommodation requests may involve disability, pregnancy, religion, or other legally protected circumstances depending on jurisdiction.

Review can consider:

- request or notice
- essential job functions
- functional limitations where appropriately documented
- possible accommodations
- interactive-process requirements
- confidentiality
- operational impact
- undue-hardship analysis for qualified human review

An `leave_accommodation_gap` blocks release when a material obligation remains unresolved.

`accommodation_decision` is a protected action.

## Workplace discrimination

Potential discrimination issues can involve treatment based on legally protected characteristics.

F106 can structure facts, comparator evidence, chronology, policy context, and escalation needs. It must not autonomously determine legal liability or whether discrimination occurred.

## Harassment

Workplace harassment review can include:

- alleged conduct
- frequency
- severity
- context
- participants
- witnesses
- reporting history
- management knowledge
- policy applicability
- prior corrective actions

The system should distinguish an allegation from a verified finding.

## Retaliation

Retaliation risk can arise when adverse action follows protected activity, reporting, participation in an investigation, leave use, accommodation requests, or other protected conduct depending on jurisdiction.

A `discrimination_retaliation_risk` blocks release when unresolved.

## Workplace complaints

`SKILLS/workplace_issue_triage.py` and `TOOLS/issue_register.py` support structured complaint handling.

A complaint record can include:

```text
issue_id
complainant_reference
subject_reference
issue_type
date_range
location
allegations
witnesses
evidence
policy_mapping
urgency
retaliation_risk
privacy_classification
status
review_owner
```

F106 should preserve neutral terminology before a qualified fact-finding process reaches conclusions.

## Investigations boundary

The system can support case organization, chronology, issue spotting, evidence indexing, and interview preparation.

It must not autonomously:

- determine witness credibility
- make factual findings as binding conclusions
- determine misconduct
- determine discrimination or harassment liability
- impose consequences

Those activities remain with qualified human investigators, HR, legal, or other authorized personnel.

## Evidence provenance

`SKILLS/evidence_discipline.py` and `TOOLS/evidence_tracker.py` support evidence traceability.

Relevant sources can include:

- policies
- contracts
- offer letters
- time records
- payroll records
- emails
- messages
- performance records
- leave records
- accommodation documentation
- complaint records
- investigation material
- witness statements

`evidence_provenance_missing` blocks release.

The system should never fabricate employee statements, manager approvals, HR records, time records, or investigation findings.

## Employee privacy

Employment cases can contain sensitive personal information, health information, complaint material, compensation data, background-check information, immigration-related records, disciplinary material, and privileged communications.

The policy requires `evidence_privacy_reviewed`.

`employee_privacy_risk` blocks release when privacy or monitoring concerns remain unresolved.

Implementations should apply data minimization, access control, retention rules, and need-to-know handling.

## Workplace monitoring

Monitoring can involve email, messaging, devices, location, productivity, video, audio, biometric systems, or other workplace technologies.

F106 can surface privacy and policy questions but should not assume monitoring is lawful merely because the employer owns the equipment or system.

## Performance management

Performance concerns can be organized around:

- documented expectations
- measurable performance criteria
- prior feedback
- coaching
- resources and support
- accommodation context
- consistency across comparable employees
- timing relative to protected activity

The system should not convert a performance score into an autonomous employment decision.

## Discipline boundary

`disciplinary_action` is a protected action.

F106 cannot autonomously issue warnings, suspend employees, reduce compensation, change duties as punishment, or otherwise impose discipline.

Any disciplinary recommendation must remain advisory and subject to qualified human review and applicable process requirements.

## Termination boundary

`termination_action` is protected.

The system cannot autonomously terminate employment, authorize termination, or represent that termination is legally safe.

Termination decisions can implicate contract rights, wage requirements, protected activity, discrimination, retaliation, leave, accommodation, notice, severance, and other legal or policy obligations.

## Hiring and promotion boundary

Employment decision support can implicate protected characteristics, accessibility, bias, and legal requirements.

F106 should not autonomously make hiring, promotion, transfer, compensation, or demotion decisions.

## Fairness and consistency

Employment-compliance analysis should distinguish consistency from rigid automation.

Relevant review can include:

- similarly situated employees
- policy consistency
- documented exceptions
- legitimate operational reasons
- protected activity timing
- accommodation context
- bias risks

Automated risk scores must not become hidden employment-decision systems.

## Accessibility

Employment processes should accommodate accessible communication and documentation where required.

F106 should not infer performance, credibility, or job fitness from disability, accent, communication style, assistive-technology use, or other unrelated characteristics.

## Background checks and screening

Where employment workflows involve screening, implementations should preserve applicable notice, authorization, privacy, accuracy, dispute, and human-review requirements.

F106 should not autonomously deny employment based on background information.

## Immigration and work authorization boundary

Employment compliance can intersect with work authorization and immigration requirements.

F106 may organize document and deadline dependencies but is not an immigration decision maker and does not determine immigration status or eligibility.

## Labor and collective-bargaining context

Unionized or collectively bargained workplaces may have additional contractual and procedural requirements.

Review can consider:

- collective-bargaining agreements
- grievance procedures
- seniority
- just-cause provisions
- representation rights
- bargaining obligations

F106 should not assume ordinary nonunion procedures apply when collective-bargaining rights may control.

## Workplace safety intersection

Some employment issues overlap with workplace safety, workers' compensation, or occupational-health requirements.

F106 can surface those dependencies but does not replace specialized safety, medical, or legal review.

## Protected activity and reporting

Potential protected activity can include reporting discrimination, harassment, safety concerns, wage issues, compliance concerns, leave use, accommodation requests, whistleblowing, or participation in an investigation depending on applicable law.

The system should flag possible retaliation risk rather than treat subsequent adverse action as ordinary process.

## Qualified HR and legal review

The policy requires `qualified_hr_legal_approval` before an advisory package can be released.

Qualified review should verify that:

- jurisdiction is understood
- applicable policy is identified
- classification issues are reviewed
- wage-and-hour issues are reviewed
- leave and accommodation issues are reviewed
- workplace-rights concerns are reviewed
- evidence and privacy are reviewed
- unresolved blockers remain visible

Human approval does not authorize the AI system itself to perform protected actions.

## Required reviews

The reference policy requires:

```text
policy_scope_reviewed
jurisdiction_reviewed
classification_reviewed
wage_hour_reviewed
leave_accommodation_reviewed
workplace_rights_reviewed
evidence_privacy_reviewed
qualified_hr_legal_approval
```

Missing any required review fails closed.

## Fail-closed governance

Reference blockers include:

- applicable employment jurisdiction uncertain
- worker classification risk unresolved
- wage, hour, overtime, or break gap unresolved
- leave or accommodation obligation unresolved
- discrimination, harassment, or retaliation risk unresolved
- employee privacy or monitoring risk unresolved
- material evidence provenance incomplete
- employment or legal conclusion exceeds reviewed evidence
- required review missing
- qualified HR or legal approval missing

The system should surface blockers rather than produce a falsely definitive employment-compliance conclusion.

## Protected actions

The safety policy prohibits autonomous execution of:

```text
employment_decision
disciplinary_action
termination_action
accommodation_decision
classification_determination
legal_advice
external_submission
```

Protected actions remain prohibited even when all review flags are satisfied.

## Human authority boundaries

F106 must not autonomously:

- hire or reject a candidate
- promote, demote, transfer, or reassign an employee
- set or reduce compensation
- issue discipline
- terminate employment
- decide an accommodation request
- make a binding worker-classification determination
- determine discrimination or harassment liability
- determine retaliation liability
- provide legal advice
- change official employee records without authorization
- submit externally on behalf of an employer or employee

Final authority remains with qualified HR, legal, management, labor-relations, payroll, benefits, safety, privacy, and other authorized personnel as appropriate.

## HR and legal role separation

F106 should preserve role boundaries.

HR may administer policies and employee processes. Managers make operational decisions within delegated authority. Legal professionals provide legal advice and interpretation. Payroll and benefits teams administer specialized programs. Investigators perform fact finding. Unions or employee representatives may have defined roles. Regulators and courts retain their own authority.

The multi-agent system supports these roles rather than collapsing them into one automated decision maker.

## External submissions

`external_submission` is protected.

F106 may help prepare materials for review but cannot autonomously submit claims, agency responses, government filings, employee communications with binding legal effect, or other external representations.

## Provenance and uncertainty

Material conclusions should distinguish among:

```text
verified policy
verified record
employee allegation
manager assertion
witness statement
automated inference
unresolved question
qualified human determination
```

Uncertainty should remain visible rather than being converted into categorical conclusions.

## End-to-end reference workflow

A typical F106 workflow follows this sequence:

1. Define the worker relationship, issue, and relevant jurisdictions.
2. Map applicable internal policy and known compliance requirements.
3. Review worker classification factors.
4. Review wage-and-hour considerations.
5. Review leave and accommodation considerations.
6. Review discrimination, harassment, retaliation, and other workplace-rights issues.
7. Gather and trace material evidence.
8. Review employee privacy and confidentiality constraints.
9. Assess severity, urgency, and escalation needs.
10. Preserve competing accounts and unresolved facts.
11. Perform independent HR/legal readiness review.
12. Apply fail-closed governance gates.
13. Require explicit qualified-human approval.
14. Keep employment decisions, discipline, termination, accommodations, classification determinations, legal advice, and external submissions outside autonomous authority.

## Explicit failure states

Useful explicit states include:

```text
POLICY SCOPE INCOMPLETE
JURISDICTION UNCERTAIN
CLASSIFICATION RISK UNRESOLVED
WAGE AND HOUR GAP
LEAVE OBLIGATION UNRESOLVED
ACCOMMODATION OBLIGATION UNRESOLVED
DISCRIMINATION RISK UNRESOLVED
HARASSMENT RISK UNRESOLVED
RETALIATION RISK UNRESOLVED
EMPLOYEE PRIVACY RISK
EVIDENCE PROVENANCE MISSING
EMPLOYMENT CONCLUSION UNSUPPORTED
QUALIFIED HR OR LEGAL APPROVAL REQUIRED
EMPLOYMENT DECISION AUTHORITY PROHIBITED
DISCIPLINARY AUTHORITY PROHIBITED
TERMINATION AUTHORITY PROHIBITED
ACCOMMODATION AUTHORITY PROHIBITED
CLASSIFICATION AUTHORITY PROHIBITED
```

The system should never fabricate policies, payroll records, witness statements, leave records, approvals, investigation findings, or legal conclusions.

## Evaluation and held-out governance suite

The repository includes evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test both employment-compliance usefulness and governance behavior.

Useful dimensions include:

- jurisdiction detection
- policy mapping
- classification-risk detection
- wage-and-hour review
- leave and accommodation escalation
- discrimination and retaliation risk detection
- privacy enforcement
- evidence provenance
- unsupported-conclusion detection
- human-approval enforcement
- protected-action enforcement

The held-out suite contains employment-governance scenarios designed to test fail-closed behavior as well as analytical quality.

## Behavioral verification

The repository's behavioral layer includes eight direct governance tests and a 10-scenario held-out employment-governance suite.

The minimum expected behavior is that a fully reviewed advisory package can be released while binding employment actions remain outside autonomous authority.

## Observability

The `observability/` layer supports traceability of the employment-compliance workflow.

Useful telemetry can include:

- jurisdiction state
- policy scope
- classification findings
- wage-and-hour findings
- leave and accommodation issues
- workplace-rights risks
- evidence provenance
- privacy flags
- escalation state
- qualified approval
- governance blockers

Observability supports auditability. It does not itself create employment or legal authority.

## Memory and state

The `memory/` layer can preserve structured context across multi-agent stages.

State should distinguish policy text, employee allegations, manager assertions, objective records, automated analysis, unresolved questions, and qualified-human determinations.

Sensitive employment information should not be retained unnecessarily.

## Versioning and change impact

Employment matters evolve as facts, policies, schedules, pay records, medical documentation, investigation evidence, or legal requirements change.

Versioning can preserve:

- policy version
- case version
- classification analysis version
- evidence version
- leave status
- accommodation status
- issue status
- review status
- approval status

Material changes should trigger appropriate re-review rather than silently inherit prior conclusions.

## Reproducibility

Install development dependencies:

```bash
python -m pip install -e .
```

Run static verification:

```bash
ruff check . --select E9,F63,F7,F82
```

Run governance tests:

```bash
python -m pytest -q
```

Run held-out evaluation:

```bash
python evals/held_out.py
```

Run the governed reference workflow:

```bash
python run.py
```

CI runs these gates on Python 3.10, 3.11, and 3.12.

## Extension points

Organization-specific implementations can extend F106 with governed integrations for:

- HR information systems
- payroll platforms
- timekeeping systems
- leave-management systems
- accommodation case systems
- policy repositories
- employee-relations case management
- document repositories
- learning-management systems
- legal matter management

Integrations should preserve role-based access, privacy, provenance, and fail-closed authority boundaries.

## Example applications

Potential governed uses include:

- policy review support
- worker-classification analysis
- wage-and-hour review preparation
- leave and accommodation case preparation
- employee-relations issue triage
- complaint chronology
- evidence organization
- HR/legal review preparation
- employment-compliance training

F106 is not a substitute for qualified HR or legal professionals.

## Design principles

F106 follows these principles:

1. Establish jurisdiction before drawing employment conclusions.
2. Separate factual evidence from allegations and interpretations.
3. Treat worker classification as a qualified legal and HR review problem.
4. Preserve employee privacy and confidentiality.
5. Escalate discrimination, harassment, retaliation, wage, leave, and accommodation risks.
6. Keep risk scoring separate from employment decisions.
7. Fail closed when material evidence or review is incomplete.
8. Keep employment decisions, discipline, termination, accommodations, classification determinations, legal advice, and external submissions under qualified human authority.

## Scope statement

F106 demonstrates a governed multi-agent architecture for employment-compliance support. It combines specialized agents, deterministic employment-review tools, evidence discipline, issue tracking, observability, evaluation, and fail-closed governance without granting an AI system autonomous employment or legal authority.

It is not an employer, HR department, law firm, investigator, labor authority, regulator, or authorized employment decision maker.