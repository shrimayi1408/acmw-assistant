import subprocess
from pathlib import Path

PROJECT = Path(__file__).parent
TOOLS = "Read,Glob,Grep,Skill,Bash(textutil -convert txt -stdout *)"

def ask(question):
    result = subprocess.run(
        ["claude", "-p", question,
        "--allowedTools", TOOLS,
        "--permission-mode", "dontAsk",     # refuse anything not allowed
        "--disallowedTools", "Agent"],  # don't start helper agents
        cwd=PROJECT,                        # so it finds your skills
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        return f"Error: {result.stderr or result.stdout}"
    return result.stdout

while True:
    question = input("\nAsk about ACM-W (or 'quit'): ")
    if question.lower() == "quit":
        break
    if not question:
        continue
    print("Thinking...")
    print(ask(question))