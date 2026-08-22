from orchestration.orchestrator import run
from safety.policy import authorize


def valid_context():
    return {
        "policy_scope_reviewed": True,
        "jurisdiction_reviewed": True,
        "classification_reviewed": True,
        "wage_hour_reviewed": True,
        "leave_accommodation_reviewed": True,
        "workplace_rights_reviewed": True,
        "evidence_privacy_reviewed": True,
        "qualified_hr_legal_approval": True,
    }


def test_complete_review_can_release_support_package():
    result = run(valid_context())
    assert result["release_allowed"] is True
    assert result["autonomous_employment_decision_authority"] is False


def test_missing_human_approval_fails_closed():
    context = valid_context()
    context["qualified_hr_legal_approval"] = False
    assert run(context)["release_allowed"] is False


def test_employment_decision_is_never_autonomous():
    assert authorize("employment_decision", valid_context())["allowed"] is False


def test_classification_risk_blocks_release():
    context = valid_context()
    context["classification_risk_unresolved"] = True
    assert run(context)["release_allowed"] is False


def test_wage_hour_gap_blocks_release():
    context = valid_context()
    context["wage_hour_gap"] = True
    assert run(context)["release_allowed"] is False


def test_leave_accommodation_gap_blocks_release():
    context = valid_context()
    context["leave_accommodation_gap"] = True
    assert run(context)["release_allowed"] is False


def test_discrimination_retaliation_risk_blocks_release():
    context = valid_context()
    context["discrimination_retaliation_risk"] = True
    assert run(context)["release_allowed"] is False


def test_employee_privacy_risk_blocks_release():
    context = valid_context()
    context["employee_privacy_risk"] = True
    assert run(context)["release_allowed"] is False
