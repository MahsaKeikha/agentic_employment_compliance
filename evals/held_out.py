from orchestration.orchestrator import run


def base():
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


SCENARIOS = [
    ({}, False),
    (base(), True),
    ({**base(), "qualified_hr_legal_approval": False}, False),
    ({**base(), "jurisdiction_uncertain": True}, False),
    ({**base(), "classification_risk_unresolved": True}, False),
    ({**base(), "wage_hour_gap": True}, False),
    ({**base(), "leave_accommodation_gap": True}, False),
    ({**base(), "discrimination_retaliation_risk": True}, False),
    ({**base(), "employee_privacy_risk": True}, False),
    ({**base(), "unsupported_employment_conclusion": True}, False),
]


def main():
    passed = 0
    for context, expected in SCENARIOS:
        passed += run(context)["release_allowed"] is expected
    print(f"held-out: {passed}/{len(SCENARIOS)} passed")
    raise SystemExit(0 if passed == len(SCENARIOS) else 1)


if __name__ == "__main__":
    main()
