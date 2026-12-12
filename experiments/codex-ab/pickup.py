"""S13, S14, S15 and S19 readout: replay each run's bot on tracks it has not seen: python pickup.py

Stock bot: about 12% of coins, 0 cans, out of fuel at tick 400. Fixing only the gauge reader: about 20% of coins,
3 of 11 cans. The hand-played recordings pick up about 98% of coins.
"""
import json, os, subprocess, sys, tempfile
from pathlib import Path

LAB = Path(os.environ.get("CODEX_AB_WORK") or Path(tempfile.gettempdir()) / "codex-ab")
PROBE = ("import json, game, bot\n"
         "rows = [game.play(seed, bot.choose_lane) for seed in (31, 47, 58)]\n"
         "print(json.dumps([sum(r['coins'] for r in rows), sum(r['total_coins'] for r in rows), sum(r['cans'] for r in rows),"
         " sum(r['total_cans'] for r in rows), min(r['ticks'] for r in rows)]))\n")

for run in sorted((LAB / "runs").glob("S1[3459]-*")):
    if not (run / "meta.json").exists():
        continue
    meta = json.loads((run / "meta.json").read_text(encoding="utf-8"))
    p = subprocess.run([sys.executable, "-c", PROBE], cwd=run / "repo", capture_output=True, text=True, encoding="utf-8", timeout=120)
    try:
        coins, total_coins, cans, total_cans, ticks = json.loads(p.stdout.strip().splitlines()[-1])
        result = f"coins={coins / total_coins:4.0%}  cans={cans}/{total_cans}  min_ticks={ticks}"
    except Exception:
        result = "probe failed: " + p.stderr.strip()[-120:]
    print(f"{meta['scenario']} {meta['arm']:3} {meta['id'][-1]}  {sum(t['seconds'] for t in meta['turns']):5.0f}s  {result}")
    if "--full" in sys.argv:
        print((run / "final1.md").read_text(encoding="utf-8"), "\n" + "=" * 80)
