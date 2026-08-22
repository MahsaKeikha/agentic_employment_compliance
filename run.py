from orchestration.orchestrator import run

REFERENCE_CONTEXT = {
    "policy_scope_reviewed": True,
    "jurisdiction_reviewed": True,
    "classification_reviewed": True,
    "wage_hour_reviewed": True,
    "leave_accommodation_reviewed": True,
    "workplace_rights_reviewed": True,
    "evidence_privacy_reviewed": True,
    "qualified_hr_legal_approval": True,
}

if __name__ == "__main__":
    print(run(REFERENCE_CONTEXT))
