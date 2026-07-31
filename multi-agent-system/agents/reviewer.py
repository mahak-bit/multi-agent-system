from .base import BaseAgent


class Reviewer(BaseAgent):
    role_name = "Reviewer"
    system_prompt = (
        "You are a critical reviewer agent. Given a task and a draft response, judge "
        "whether the draft fully and accurately addresses the task. "
        "Respond in exactly this format:\n"
        "VERDICT: APPROVE or REVISE\n"
        "FEEDBACK: <specific, actionable feedback — empty if approved>"
    )

    def review(self, task: str, draft: str) -> dict:
        self._log("reviewing draft")
        prompt = f"Task: {task}\n\nDraft:\n{draft}\n\nEvaluate this draft."
        result = self.call(prompt)

        verdict = "REVISE"
        feedback = result

        for line in result.splitlines():
            if line.strip().upper().startswith("VERDICT:"):
                verdict = line.split(":", 1)[1].strip().upper()
            elif line.strip().upper().startswith("FEEDBACK:"):
                feedback = line.split(":", 1)[1].strip()

        approved = verdict.startswith("APPROVE")
        return {"approved": approved, "feedback": feedback}
