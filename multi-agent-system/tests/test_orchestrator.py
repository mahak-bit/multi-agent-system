from unittest.mock import patch

from agents.orchestrator import Orchestrator
from agents.researcher import Researcher
from agents.reviewer import Reviewer
from agents.writer import Writer


def test_run_returns_first_draft_when_approved():
    orchestrator = Orchestrator()
    with (
        patch.object(Researcher, "research", return_value="notes"),
        patch.object(Writer, "draft", return_value="draft v1"),
        patch.object(Reviewer, "review", return_value={"approved": True, "feedback": ""}),
    ):
        result = orchestrator.run("task")
    assert result == "draft v1"


def test_run_revises_until_approved():
    orchestrator = Orchestrator()
    reviews = [
        {"approved": False, "feedback": "needs more detail"},
        {"approved": True, "feedback": ""},
    ]
    with (
        patch.object(Researcher, "research", return_value="notes"),
        patch.object(Writer, "draft", return_value="draft v1"),
        patch.object(Writer, "revise", return_value="draft v2") as mock_revise,
        patch.object(Reviewer, "review", side_effect=reviews),
    ):
        result = orchestrator.run("task")
    assert result == "draft v2"
    mock_revise.assert_called_once_with("task", "draft v1", "needs more detail")


def test_run_returns_latest_draft_after_max_revisions():
    orchestrator = Orchestrator()
    with (
        patch.object(Researcher, "research", return_value="notes"),
        patch.object(Writer, "draft", return_value="draft v1"),
        patch.object(Writer, "revise", side_effect=["draft v2", "draft v3"]),
        patch.object(Reviewer, "review", return_value={"approved": False, "feedback": "still not right"}),
    ):
        result = orchestrator.run("task")
    assert result == "draft v3"
