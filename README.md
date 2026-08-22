# F106 | Agentic Employment Compliance | L3 Gold Standard | v1.0

A governed multi-agent reference system for employment-compliance support, including policy review, worker classification, workplace-issue triage, wage-and-hour review, leave and accommodation analysis, evidence checks, privacy considerations, and qualified HR or legal review.

## Five-agent architecture

- Policy Agent
- Classification Agent
- Workplace Issue Agent
- Risk Agent
- Employment Review Agent

## Gold-standard employment governance

F106 is fail closed and advisory only. Release requires reviewed policy scope, jurisdiction, worker classification, wage-and-hour requirements, leave and accommodation issues, workplace rights, evidence and privacy, and explicit qualified HR or legal approval.

Release is blocked for jurisdiction uncertainty, unresolved classification risk, wage-and-hour gaps, unresolved leave or accommodation obligations, discrimination, harassment, or retaliation risk, employee privacy concerns, missing evidence provenance, or unsupported employment conclusions.

The reference system cannot autonomously make employment decisions, impose discipline, terminate workers, decide accommodations, make binding classification determinations, provide legal advice, or submit externally. Final employment and legal decisions remain with authorized humans.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

The behavioral verification layer includes eight direct governance tests and a 10-scenario held-out employment-governance suite.
