"""Suggest a topic for each open "Other" ticket. A person still decides.

Run it from the project folder:  python -m scripts.suggest_topics
It calls Claude Code in print mode once per ticket. It changes no file.
"""

import json
import subprocess

from app import tickets
from app.offices import OFFICES

TOPICS = ", ".join(OFFICES)  # Fees, Exams, IT account, Hostel, Other


def suggest(ticket):
    prompt = (
        f"A student sent this help-desk message: {ticket['message']}\n"
        f"Pick the best topic from this list: {TOPICS}.\n"
        "Answer with the topic only."
    )
    run = subprocess.run(
        ["claude", "-p", prompt, "--output-format", "json", "--max-turns", "1"],
        capture_output=True,
        text=True,
        check=False,
    )
    answer = json.loads(run.stdout)
    if answer.get("is_error"):
        return "error: " + answer.get("result", "no result")
    return answer["result"].strip()


def main():
    conn = tickets.connect()
    for ticket in tickets.list_open(conn):
        if ticket["topic"] == "Other":
            print(f"{ticket['id']}  now: Other  suggested: {suggest(ticket)}")
    print("Suggestions only. No ticket was changed.")


if __name__ == "__main__":
    main()
