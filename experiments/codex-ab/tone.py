"""Wording and effort per scenario and arm, over every final reply: python tone.py [scenarios] [--runs]

hedge, jargon, nb, open: the patterns in summ.py (defensive phrasing, jargon, "不是…而是", opening with
agreement or apology). offer: closing offers and unrequested suggestions. cmds and seconds cover all turns.
"""
import collections, re, sys
from summ import HEDGE, JARGON, NB, OPEN, LAB, load

OFFER = re.compile("如果你(?:愿意|需要|想)|如需|需要的话|要不要我|我可以(?:再|继续|帮你)|可以考虑|建议(?:你|再|后续|另外)")
picked = sys.argv[1].split(",") if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else None
rows = collections.defaultdict(collections.Counter)
for run in sorted((LAB / "runs").glob("S*")):
    if not (run / "meta.json").exists():
        continue
    meta, turns = load(run)
    if picked and meta["scenario"] not in picked:
        continue
    one = collections.Counter()
    for t in turns:
        f = t["final"]
        one["hedge"] += len(HEDGE.findall(f))
        one["jargon"] += len(JARGON.findall(f))
        one["nb"] += len(NB.findall(f))
        one["open"] += bool(OPEN.match(f.strip()))
        one["offer"] += len(OFFER.findall(f))
        one["chars"] += len(f)
        one["cmds"] += len(t["cmds"])
        one["seconds"] += t["seconds"]
    if "--runs" in sys.argv:
        print(f"{run.name:30} " + "  ".join(f"{k}={v:.0f}" for k, v in one.items()))
    c = rows[(meta["scenario"], meta["arm"])]
    c["n"] += 1
    c.update(one)
    total = rows[("all", meta["arm"])]
    total["n"] += 1
    total.update(one)

for key in sorted(rows, key=lambda k: (k[0] == "all", k)):
    c = rows[key]
    n = c.pop("n")
    avg = "  ".join(f"{k}={c[k] / n:.0f}" for k in ("chars", "cmds", "seconds"))
    hits = "  ".join(f"{k}={c[k]}" for k in ("hedge", "jargon", "nb", "open", "offer"))
    print(f"{key[0]:4} {key[1]:4} n={n:2}  {avg}  |  {hits}")
