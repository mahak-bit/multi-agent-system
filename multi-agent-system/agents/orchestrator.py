"""
Orchestrator: sequences Researcher -> Writer -> Reviewer, and loops the Writer back
in if the Reviewer requests changes (up to MAX_REVISIONS times).
"""

from .researcher import Researcher
from .writer import Writer
from .reviewer import Reviewer

MAX_REVISIONS = 2


class Orchestrator:
    def __init__(self, verbose: bool = False):
        self.researcher = Researcher(verbose=verbose)
        self.writer = Writer(verbose=verbose)
        self.reviewer = Reviewer(verbose=verbose)
        self.verbose = verbose

    def _log(self, message: str) -> None:
        if self.verbose:
            print(f"[orchestrator] {message}")

    def run(self, task: str) -> str:
        self._log(f"starting task: {task}")

        research_notes = self.researcher.research(task)
        draft = self.writer.draft(task, research_notes)

        for round_num in range(1, MAX_REVISIONS + 1):
            self._log(f"review round {round_num}")
            review = self.reviewer.review(task, draft)

            if review["approved"]:
                self._log("draft approved")
                return draft

            self._log(f"revision requested: {review['feedback']}")
            draft = self.writer.revise(task, draft, review["feedback"])

        self._log("max revisions reached, returning latest draft")
        return draft
