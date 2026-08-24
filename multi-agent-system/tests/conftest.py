import pytest


@pytest.fixture(autouse=True)
def anthropic_api_key(monkeypatch):
    """Every agent requires ANTHROPIC_API_KEY at construction time; tests never
    make real network calls, so a dummy value is enough."""
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
