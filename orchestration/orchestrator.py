from AGENTS import classification_agent, employment_review_agent, policy_agent, risk_agent, workplace_issue_agent
from safety.policy import authorize


def run(context: dict) -> dict:
    """Run employment-compliance specialists and apply fail-closed governance."""
    results = []
    for agent in [policy_agent, classification_agent, workplace_issue_agent, risk_agent, employment_review_agent]:
        results.append(agent.run(context))

    governance = authorize("employment_compliance_release", context)
    return {
        "system": "F106",
        "results": results,
        "governance": governance,
        "release_allowed": governance["allowed"],
        "human_hr_legal_review_required": True,
        "autonomous_employment_decision_authority": False,
        "autonomous_termination_authority": False,
        "autonomous_legal_advice_authority": False,
    }
