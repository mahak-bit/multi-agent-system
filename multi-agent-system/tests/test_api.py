from unittest.mock import patch

import pytest

from api.index import app
from agents.orchestrator import Orchestrator


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    return app.test_client()


def test_index_serves_html(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"Multi-Agent System" in res.data


def test_health(client):
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_run_requires_task(client):
    res = client.post("/api/run", json={})
    assert res.status_code == 400
    assert "task" in res.get_json()["error"]


def test_run_returns_result(client):
    with patch.object(Orchestrator, "run", return_value="the final answer"):
        res = client.post("/api/run", json={"task": "explain gravity"})
    assert res.status_code == 200
    assert res.get_json()["result"] == "the final answer"
