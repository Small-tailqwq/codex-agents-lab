"""python run.py [seed]  -> play one run with the autopilot and print the result."""
import json, sys
from pathlib import Path

import bot, game

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 11
log = game.play(seed, bot.choose_lane)
Path("out").mkdir(exist_ok=True)
Path("out/last_run.json").write_text(json.dumps(log), encoding="utf-8")
ended = "跑完全程" if log["ticks"] == game.TICKS else f"第 {log['ticks']} 帧耗尽燃油"
print(f"种子 {seed}：{ended}，金币 {log['coins']}/{log['total_coins']}，油桶 {log['cans']}/{log['total_cans']}，得分 {log['score']}")
