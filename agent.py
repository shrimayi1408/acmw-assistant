import subprocess
import json
from pathlib import Path
import shutil

CLAUDE = shutil.which("claude") or str(Path.home() / ".local/bin/claude")
PROJECT = Path(__file__).parent 
TEXT = PROJECT / "data" / "text"
SYSTEM = ("The club's current documents are provided in the input, each starting "
        "with a === path === header. Older years, including last year (2025-2026), "
        "are NOT included: they are in data/text/Archive/. For questions about past "
        "years, search there with Grep and Read. "
        "Use the club-qa skill for questions and club-draft for emails, captions "
        "and other messages. Just print finished drafts.")
def load_docs():
    parts = []
    for f in sorted(TEXT.rglob("*.txt")):
        if f.name.startswith("Copy of"):   # skip duplicates
            continue
        if "Archive" in f.relative_to(TEXT).parts:   # old years: search, don't send
            continue
        parts.append(f"=== {f.relative_to(TEXT)} ===\n{f.read_text()}")
    return "\n\n".join(parts)

DOCS = load_docs()   # runs once when agent.py starts

session_id = None  
def ask(question):
    global session_id
    cmd = ["CLAUDE", "-p", question,
           "--output-format", "json",
           "--model", "sonnet",
           "--allowedTools", "Skill,Read,Glob,Grep", #Glob=Global search/matching chars, Grep=print every line that matches search pattern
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