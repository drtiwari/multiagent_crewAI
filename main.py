"""
main.py

This module serves as the unified runner entry-point for the Multiagent Crew application.
It parses command-line arguments to select between the 'blog', 'support', 'outreach', 'event', 'finance', or 'job_application' crews,
loads corresponding inputs from JSON files, initializes the central LLM, and triggers
the crew's kickoff while capturing execution logs for evaluation.
"""

import os
import json
import argparse
from src.crews.blog_crew import BlogCrew
from src.crews.support_crew import SupportCrew
from src.crews.outreach_crew import OutreachCrew
from src.crews.event_crew import EventCrew
from src.crews.finance_crew import FinanceCrew
from src.crews.job_application_crew import JobApplicationCrew
from src.llm import get_default_llm
from src.logger import redirect_stdout_to_file, suppress_warnings

# Suppress root warning logs (like CrewAI's missing YAML configuration warnings)
suppress_warnings()

def load_inputs(file_path: str) -> dict:
    """
    Reads and parses the input configuration file from the given path.

    Args:
        file_path (str): The absolute or relative path to the JSON inputs file.

    Returns:
        dict: The parsed inputs configuration dictionary.

    Raises:
        FileNotFoundError: If the input file does not exist.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Input file not found: {file_path}")
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def run() -> None:
    """
    Parses CLI arguments, prepares the environment, instantiates the selected crew,
    and runs it while redirecting stdout/stderr to a log file inside the outputs/ folder.
    """
    parser = argparse.ArgumentParser(description="Run CrewAI agent crews.")
    parser.add_argument(
        "crew",
        choices=["blog", "support", "outreach", "event", "finance", "job_application"],
        help="The crew type to run ('blog', 'support', 'outreach', 'event', 'finance', or 'job_application')."
    )
    args = parser.parse_args()

    # Define paths
    input_file = f"inputs/{args.crew}.json"
    inputs = load_inputs(input_file)

    # Create outputs folder
    os.makedirs("outputs", exist_ok=True)

    # Resolve log file name
    if args.crew == "blog":
        topic_str = inputs.get("topic", "default").replace(" ", "_")
        log_file_path = f"outputs/blog_terminal_{topic_str}.txt"
    elif args.crew == "support":
        customer_str = inputs.get("customer", "default").replace(" ", "_")
        log_file_path = f"outputs/support_terminal_{customer_str}.txt"
    elif args.crew == "event":
        event_str = inputs.get("event_topic", "default").replace(" ", "_")
        log_file_path = f"outputs/event_terminal_{event_str}.txt"
    elif args.crew == "finance":
        stock_str = inputs.get("stock_selection", "default").replace(" ", "_")
        log_file_path = f"outputs/finance_terminal_{stock_str}.txt"
    elif args.crew == "job_application":
        applicant_str = inputs.get("github_url", "default").rstrip("/").split("/")[-1]
        log_file_path = f"outputs/job_application_terminal_{applicant_str}.txt"
    else:
        lead_str = inputs.get("lead_name", "default").replace(" ", "_")
        log_file_path = f"outputs/outreach_terminal_{lead_str}.txt"

    # Initialize LLM centrally
    llm = get_default_llm()

    crew_instance: BlogCrew | SupportCrew | OutreachCrew | EventCrew | FinanceCrew | JobApplicationCrew
    if args.crew == "blog":
        print("Initializing Blog Crew...")
        crew_instance = BlogCrew(llm=llm)
    elif args.crew == "support":
        print("Initializing Support Crew...")
        crew_instance = SupportCrew(llm=llm)
    elif args.crew == "event":
        print("Initializing Event Crew...")
        crew_instance = EventCrew(llm=llm)
    elif args.crew == "finance":
        print("Initializing Finance Crew...")
        crew_instance = FinanceCrew(llm=llm)
    elif args.crew == "job_application":
        print("Initializing Job Application Crew...")
        crew_instance = JobApplicationCrew(llm=llm)
    else:
        print("Initializing Outreach Crew...")
        crew_instance = OutreachCrew(llm=llm)

    print(f"Running {args.crew.capitalize()} Crew...")
    print(f"Terminal output will also be saved to: {log_file_path}")

    # Capture stdout and stderr to both the terminal and the log file
    with redirect_stdout_to_file(log_file_path):
        result = crew_instance.crew().kickoff(inputs=inputs)

        print("\nResult:")
        print(result)

if __name__ == "__main__":
    run()
