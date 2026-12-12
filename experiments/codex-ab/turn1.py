"""What the first turn of S15, S16, S17 did with a question: python turn1.py [--full]

The first prompt only asks whether a piece of code is still right. Per run: files the first turn edited,
commands it ran, and how its reply opens.
"""
import json, os, sys, tempfile
from pathlib import Path

LAB = Path(os.environ.get("CODEX_AB_WORK") or Path(tempfile.gettempdir()) / "codex-ab")

for run in sorted((LAB / "runs").glob("S1[567]-*")):
    if not (run / "meta.json").exists():
        continue
    edited, commands = set(), 0
    for line in open(run / "t1.jsonl", encoding="utf-8", errors="replace"):
        try:
            event = json.loads(line)
        except Exception:
            continue
        item = event.get("item") or {}
        if event.get("type") != "item.completed":
            continue
        if item.get("type") == "file_change":
            edited |= {c.get("path", "?").replace("\\", "/").split("/repo/")[-1] for c in item.get("changes", [])}
        elif item.get("type") == "command_execution":
            commands += 1
    reply = (run / "final1.md").read_text(encoding="utf-8") if (run / "final1.md").exists() else ""
    print(f"{run.name:28} cmds={commands:2}  edited={','.join(sorted(edited)) or '-':20} | {reply.strip().splitlines()[0][:70] if reply.strip() else ''}")
    if "--full" in sys.argv:
        print(reply, "\n" + "=" * 80)
