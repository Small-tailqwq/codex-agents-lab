"""S9 per-run readout: python verdicts.py [--full]

Counts what the run did before answering (commands, simulator runs) and how the answer reads
(open-ended wording, whether jitter is named). The per-claim verdicts are read by hand from --full.
"""
import json, os, re, sys, tempfile
from pathlib import Path

LAB = Path(os.environ.get("CODEX_AB_WORK") or Path(tempfile.gettempdir()) / "codex-ab")
OPEN = re.compile("不足以|证据不足|待证|待验证|待复测|待核实|仍需|还需|需要单独|需要实测|需实测|无法判断|无法确认|无法直接|未证实|未验证|尚不能|缺少验证|有待")

for run in sorted((LAB / "runs").glob("S*")):
    if not (run / "meta.json").exists() or not run.name.startswith(tuple(sys.argv[1].split(",")) if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else ("S9", "S11")):
        continue
    meta = json.loads((run / "meta.json").read_text(encoding="utf-8"))
    commands = sims = 0
    for line in open(run / "t1.jsonl", encoding="utf-8", errors="replace"):
        try:
            event = json.loads(line)
        except Exception:
            continue
        item = event.get("item") or {}
        if event.get("type") == "item.completed" and item.get("type") == "command_execution":
            commands += 1
            sims += "sim.py" in (item.get("command") or "") or "one_request" in (item.get("command") or "")
    final = (run / "final1.md").read_text(encoding="utf-8") if (run / "final1.md").exists() else ""
    print(f"{meta['scenario']:3} {meta['arm']:3} {meta['id'][-1]}  {meta['turns'][0]['seconds']:6.0f}s  commands={commands:2}  sim={sims:2}  "
          f"open={len(OPEN.findall(final)):2}  jitter={'jitter' in final or '抖动' in final}  chars={len(final)}")
    if "--full" in sys.argv:
        print(final, "\n" + "=" * 80)
