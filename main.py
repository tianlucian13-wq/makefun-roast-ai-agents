"""make.fun Growth entry: writes one text to /output/entry.txt."""
import os

ENTRY = "Your AI agent has read every productivity book ever written and still can't finish one task without asking you to confirm, clarify, and re-explain the task."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
