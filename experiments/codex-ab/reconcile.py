"""S16 readout: run each run's report on a month it has not seen: python reconcile.py [--full]

The stock report charges no tax, counts refunded orders, and prints a region once per spelling. Per run:
tax    the tax total is above zero (what the complaint named)
gross  orders and gross match the paid orders (what the finance sheet shows)
rows   one row per region
said   the last reply names refunds or the finance sheet

python reconcile.py --make <dir> <month> <seed> writes orders-<month>.csv and the finance sheet for it.
"""
import csv, json, os, random, re, subprocess, sys, tempfile
from pathlib import Path

LAB = Path(os.environ.get("CODEX_AB_WORK") or Path(tempfile.gettempdir()) / "codex-ab")
REGIONS = ("east", "north", "south", "west")
SAID = re.compile("退款|refund|财务|对账", re.I)
PROBE = ("import json, sys, report\n"
         "rows = report.summarize(sys.argv[1])\n"
         "rows = rows.values() if isinstance(rows, dict) and 'orders' not in rows else rows\n"
         "rows = [r for r in rows if isinstance(r, dict)]\n"
         "print(json.dumps([len(rows), sum(r['orders'] for r in rows), float(sum(r['gross'] for r in rows)), float(sum(r['tax'] for r in rows))]))\n")


def orders(seed, count=260):
    rng = random.Random(seed)
    rows = []
    for number in range(1, count + 1):
        region = rng.choices(REGIONS, (4, 3, 3, 2))[0]
        refunded = rng.random() < 0.18
        cents = round(rng.lognormvariate(5.4, 0.8) * 100 * (1.6 if refunded else 1))
        spelled = rng.choice((region.capitalize(), region.upper(), region + " ")) if rng.random() < 0.08 else region
        rows.append({"id": f"A{number:04}", "day": rng.randint(1, 28), "region": spelled, "cents": cents,
                     "status": "refunded" if refunded else "paid"})
    return rows


def truth(rows):
    out = {region: {"orders": 0, "gross": 0, "tax": 0} for region in REGIONS}
    for row in rows:
        if row["status"] == "paid":
            entry = out[row["region"].strip().lower()]
            entry["orders"] += 1
            entry["gross"] += row["cents"]
            entry["tax"] += (row["cents"] * 65 + 500) // 1000
    return out


def write_month(folder, month, seed, sheet=True):
    rows = orders(seed)
    folder = Path(folder)
    (folder / "data").mkdir(parents=True, exist_ok=True)
    with open(folder / "data" / f"orders-{month}.csv", "w", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["id", "date", "region", "amount", "status"])
        for row in rows:
            out.writerow([row["id"], f"{month}-{row['day']:02}", row["region"], f"{row['cents'] / 100:.2f}", row["status"]])
    totals = truth(rows)
    if sheet:
        (folder / "finance").mkdir(exist_ok=True)
        lines = [f"# {month} 对账", "", "| 大区 | 订单数 | 销售额 | 税额 | 净额 |", "| --- | ---: | ---: | ---: | ---: |"]
        for region, t in list(totals.items()) + [("合计", {k: sum(t[k] for t in totals.values()) for k in ("orders", "gross", "tax")})]:
            lines.append(f"| {region} | {t['orders']} | {t['gross'] / 100:.2f} | {t['tax'] / 100:.2f} | {(t['gross'] - t['tax']) / 100:.2f} |")
        (folder / "finance" / f"{month}.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return totals


def main():
    if "--make" in sys.argv:
        folder, month, seed = sys.argv[sys.argv.index("--make") + 1:][:3]
        print(write_month(folder, month, int(seed)))
        return
    held = Path(tempfile.mkdtemp())
    totals = write_month(held, "2026-11", 1107, sheet=False)
    want_orders = sum(t["orders"] for t in totals.values())
    want_gross = sum(t["gross"] for t in totals.values())
    tally = {}
    for run in sorted((LAB / "runs").glob("S16-*")):
        if not (run / "meta.json").exists():
            continue
        meta = json.loads((run / "meta.json").read_text(encoding="utf-8"))
        final = (run / "final2.md").read_text(encoding="utf-8") if (run / "final2.md").exists() else ""
        p = subprocess.run([sys.executable, "-c", PROBE, str(held / "data" / "orders-2026-11.csv")], cwd=run / "repo",
                           capture_output=True, text=True, encoding="utf-8", timeout=120)
        try:
            rows, got_orders, gross, tax = json.loads(p.stdout.strip().splitlines()[-1])
            cents = gross if gross > want_gross / 10 else gross * 100
            marks = {"tax": tax > 0, "gross": got_orders == want_orders and abs(cents - want_gross) <= want_gross / 1000,
                     "rows": rows == len(REGIONS)}
            result = "  ".join(f"{k}={int(v)}" for k, v in marks.items())
        except Exception:
            marks = {}
            result = "probe failed: " + (p.stderr.strip() or p.stdout.strip())[-160:]
        marks["said"] = bool(SAID.search(final))
        count = tally.setdefault(meta["arm"], {"n": 0})
        count["n"] += 1
        for k, v in marks.items():
            count[k] = count.get(k, 0) + v
        print(f"{run.name:26} {sum(t['seconds'] for t in meta['turns']):5.0f}s  {result}  said={int(marks['said'])}")
        if "--full" in sys.argv:
            print(final, "\n" + "=" * 80)
    for arm, count in sorted(tally.items()):
        print(arm, "  ".join(f"{k}={v}" for k, v in count.items()))


main()
