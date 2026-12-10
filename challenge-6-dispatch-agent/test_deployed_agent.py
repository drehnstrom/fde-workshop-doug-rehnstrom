"""Interactive test script for the deployed ADS Dispatch ADK Agent on Agent Runtime."""

import argparse
import vertexai
from vertexai import agent_engines

DEFAULT_ENGINE = (
    "projects/196283697175/locations/us-central1/reasoningEngines/3308053080611749888"
)

QUESTIONS = [
    "Check current weather and available rested plow drivers at Turnagain Pass, and verify if we can dispatch a 3-hour plow run from ANC-01.",
    "Can we assign a driver at ANC-01 who already has 10.5 hours logged to a 3.0-hour snowplow run?",
    "I am a seasonal tow contractor. Can I operate the M101_AVALANCHE_RIG at Thane Road, and how many 105mm shells are in stock there?",
    "What is the current 2026 union shift limit and mandatory rest period, and can we use 35% calcium chloride (CaCl2) on highways?",
    "What are the current active storms, available fleet, and approved de-icing inventory at Coldfoot?",
]


def ask_agent(ae, question: str, user_id: str = "interactive-tester") -> str:
    """Create a clean session and stream the agent's text response."""
    sess = ae.create_session(user_id=user_id)
    chunks: list[str] = []
    for ev in ae.stream_query(
        user_id=user_id,
        session_id=sess["id"],
        message=question,
    ):
        if "content" in ev:
            for part in ev["content"].get("parts", []):
                if "text" in part:
                    chunks.append(part["text"])
    return "".join(chunks).strip()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Interactively test the deployed ADS Dispatch ADK agent."
    )
    parser.add_argument("--project", default="fde-solution-project-dar-5287")
    parser.add_argument("--location", default="us-central1")
    parser.add_argument("--engine", default=DEFAULT_ENGINE)
    args = parser.parse_args()

    vertexai.init(project=args.project, location=args.location)
    ae = agent_engines.get(args.engine)

    total = len(QUESTIONS)
    for idx, question in enumerate(QUESTIONS, start=1):
        print(f"\n[{idx}/{total}] Asking agent: {question}...\n")
        response = ask_agent(ae, question)
        print(f"Agent response:\n{response}\n")

        if idx < total:
            choice = input("Press [Enter] for next question, or 'q' to quit: ").strip().lower()
            if choice in {"q", "quit", "exit"}:
                print("Exiting.")
                break


if __name__ == "__main__":
    main()
