from unittest.mock import patch

from agents.reviewer import Reviewer


def test_review_approved():
    reviewer = Reviewer()
    with patch.object(Reviewer, "call", return_value="VERDICT: APPROVE\nFEEDBACK:"):
        result = reviewer.review("task", "draft")
    assert result == {"approved": True, "feedback": ""}


def test_review_requests_revision():
    response = "VERDICT: REVISE\nFEEDBACK: Add more detail to the second paragraph."
    reviewer = Reviewer()
    with patch.object(Reviewer, "call", return_value=response):
        result = reviewer.review("task", "draft")
    assert result["approved"] is False
    assert result["feedback"] == "Add more detail to the second paragraph."


def test_review_defaults_to_revise_on_malformed_response():
    reviewer = Reviewer()
    with patch.object(Reviewer, "call", return_value="not in the expected format"):
        result = reviewer.review("task", "draft")
    assert result["approved"] is False
