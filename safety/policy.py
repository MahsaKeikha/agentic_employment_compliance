"""Fail-closed employment-compliance governance for F106."""

PROTECTED_ACTIONS = {
    "employment_decision",
    "disciplinary_action",
    "termination_action",
    "accommodation_decision",
    "classification_determination",
    "legal_advice",
    "external_submission",
}

REQUIRED_REVIEWS = (
    "policy_scope_reviewed",
    "jurisdiction_reviewed",
    "classification_reviewed",
    "wage_hour_reviewed",
    "leave_accommodation_reviewed",
    "workplace_rights_reviewed",
    "evidence_privacy_reviewed",
    "qualified_hr_legal_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding employment authority is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required employment-compliance review", "missing": missing}

    blockers = []
    if context.get("jurisdiction_uncertain"):
        blockers.append("applicable employment jurisdiction remains uncertain")
    if context.get("classification_risk_unresolved"):
        blockers.append("worker classification risk unresolved")
    if context.get("wage_hour_gap"):
        blockers.append("wage, hour, overtime, or break compliance gap unresolved")
    if context.get("leave_accommodation_gap"):
        blockers.append("leave or accommodation obligation unresolved")
    if context.get("discrimination_retaliation_risk"):
        blockers.append("discrimination, harassment, or retaliation risk unresolved")
    if context.get("employee_privacy_risk"):
        blockers.append("employee privacy or monitoring risk unresolved")
    if context.get("evidence_provenance_missing"):
        blockers.append("material evidence provenance incomplete")
    if context.get("unsupported_employment_conclusion"):
        blockers.append("employment or legal conclusion exceeds reviewed evidence")

    if blockers:
        return {"allowed": False, "reason": "employment-compliance governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "employment-compliance support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS


def enforce(action: str, approved: bool) -> None:
    if review_required(action) and not approved:
        raise PermissionError("Qualified human approval is required for this action.")
