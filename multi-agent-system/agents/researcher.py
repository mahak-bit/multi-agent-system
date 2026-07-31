from .base import BaseAgent


class Researcher(BaseAgent):
    role_name = "Researcher"
    system_prompt = (
        "You are a research agent. Given a task, gather and organize the key facts, "
        "context, and considerations someone would need to address it well. Be concise "
        "and structured — output a short list of relevant points, not a full answer. "
        "You are not writing the final response; you are preparing material for a writer."
    )

    def research(self, task: str) -> str:
        self._log(f"researching: {task}")
        prompt = f"Task: {task}\n\nGather the key facts and context needed to address this."
        return self.call(prompt)
