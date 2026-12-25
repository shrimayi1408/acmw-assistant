import subprocess
import json
from pathlib import Path

PROJECT = Path(__file__).parent 
TEXT = PROJECT / "data" / "text"
SYSTEM = ("All of the club's text documents are provided in the input, each starting "
          "with a === path === header. Answer from them first. "
          "Use the club-qa skill for questions and club-draft for emails, captions "
          "and other messages. Only search data/ with Grep or Read when the answer "
          "isn't in the provided documents. Just print finished drafts.")
def load_docs():
    parts = []
    for f in sorted(TEXT.rglob("*.txt")):
        if f.name.startswith("Copy of"):   # skip duplicates
            continue
        parts.append(f"=== {f.relative_to(TEXT)} ===\n{f.read_text()}")
    return "\n\n".join(parts)

DOCS = load_docs()   # runs once when agent.py starts

session_id = None  
def ask(question):
    global session_id
    cmd = ["claude", "-p", question,
           "--output-format", "json",
           "--model", "sonnet",
           "--allowedTools", "Skill,Read,Glob,Grep",
           "--disallowedTools", "Bash,Agent,Edit,Write",
           "--permission-mode", "dontAsk",
           "--append-system-prompt", SYSTEM]
    if session_id:
        cmd += ["--resume", session_id]   # continue the same conversation
        docs = ""                         # docs are already in it
    else:
        docs = DOCS                       # first question: send the docs once
    result = subprocess.run(cmd, input=docs, cwd=PROJECT, capture_output=True, text=True)
    if result.returncode != 0:
        return f"Error: {result.stderr or result.stdout}"
    data = json.loads(result.stdout)
    session_id = data["session_id"]
    return data["result"]

while True:
    question = input("\nAsk about ACM-W (or 'quit'): ").strip()
    if question.lower() == "quit":
        break
    if not question:
        continue
    print("Thinking...")
    print(ask(question))