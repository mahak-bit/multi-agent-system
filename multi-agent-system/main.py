import argparse

from agents.orchestrator import Orchestrator


def main():
    parser = argparse.ArgumentParser(
        description="Give the multi-agent team a task: Researcher -> Writer -> Reviewer."
    )
    parser.add_argument("task", help="The task you want the agent team to accomplish.")
    parser.add_argument(
        "--verbose", action="store_true", help="Show each agent's output as it happens."
    )
    args = parser.parse_args()

    orchestrator = Orchestrator(verbose=args.verbose)
    result = orchestrator.run(args.task)

    print("\n=== Final Answer ===")
    print(result)


if __name__ == "__main__":
    main()
