"""
Shared base class: every agent is just a Claude call with its own system prompt.
The "agent" abstraction here is intentionally thin — the interesting behavior comes
from how the Orchestrator sequences these calls, not from anything hidden in this class.
"""

import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = "claude-sonnet-4-6"


class BaseAgent:
    role_name = "Agent"
    system_prompt = "You are a helpful assistant."

    def __init__(self, verbose: bool = False):
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            raise RuntimeError(
                "ANTHROPIC_API_KEY not set. Copy .env.example to .env and add your key."
            )
        self.client = Anthropic(api_key=api_key)
        self.verbose = verbose

    def _log(self, message: str) -> None:
        if self.verbose:
            print(f"[{self.role_name}] {message}")

    def call(self, user_message: str, max_tokens: int = 1024) -> str:
        response = self.client.messages.create(
            model=MODEL,
            max_tokens=max_tokens,
            system=self.system_prompt,
            messages=[{"role": "user", "content": user_message}],
        )
        text = "".join(block.text for block in response.content if block.type == "text")
        self._log(f"output:\n{text}\n")
        return text
