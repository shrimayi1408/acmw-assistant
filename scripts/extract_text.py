import subprocess
from pathlib import Path

PROJECT = Path(__file__).parent.parent
RAW = PROJECT / "data" / "raw"
TEXT = PROJECT / "data" / "text"

count = 0
for docx in RAW.rglob("*.docx"):
    out = TEXT / docx.relative_to(RAW).with_suffix(".txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["textutil", "-convert", "txt",
                    "-output", str(out), str(docx)], check=True)
    count += 1

print(f"Converted {count} files into {TEXT}")