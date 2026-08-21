from AGENTS import policy_agent,classification_agent,workplace_issue_agent,risk_agent,employment_review_agent

def run(context): return [a.run(context) for a in [policy_agent,classification_agent,workplace_issue_agent,risk_agent,employment_review_agent]]
