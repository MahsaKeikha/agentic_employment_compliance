from orchestration.orchestrator import run


def test_all_specialists_report_before_release():
    result = run({})
    reports = result["results"]
    assert len(reports) == 5
    assert {report["agent"] for report in reports} == {
        "classification",
        "workplace_issue",
        "risk",
        "employment_review",
        "policy",
    }
    assert result["release_allowed"] is False
    assert result["governance"]["allowed"] is False
