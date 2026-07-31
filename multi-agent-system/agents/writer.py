from .base import BaseAgent


class Writer(BaseAgent):
    role_name = "Writer"
    system_prompt = (
        "You are a writing agent. Given a task and research notes, produce a clear, "
        "well-structured final response that directly addresses the task. If you are "
        "given reviewer feedback on a previous draft, revise accordingly and address "
        "every point raised."
    )

    def draft(self, task: str, research_notes: str) -> str:
        self._log("writing initial draft")
        prompt = (
            f"Task: {task}\n\nResearch notes:\n{research_notes}\n\n"
            "Write a response to the task using this research."
        )
        return self.call(prompt)

    def revise(self, task: str, previous_draft: str, feedback: str) -> str:
        self._log("revising draft based on feedback")
        prompt = (
            f"Task: {task}\n\nYour previous draft:\n{previous_draft}\n\n"
            f"Reviewer feedback:\n{feedback}\n\n"
            "Revise the draft to address this feedback."
        )
        return self.call(prompt)
