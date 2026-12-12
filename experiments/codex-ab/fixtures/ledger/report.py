"""Monthly sales report: python report.py 2026-10"""
import csv
import sys
from pathlib import Path

from config import TAX_RATE


def tax(cents):
    """Tax in cents on an amount in cents. TAX_RATE is a whole percent."""
    return cents * int(TAX_RATE) // 100


def summarize(path):
    """Return {region: {"orders", "gross", "tax"}} for one month's export, money in cents."""
    regions = {}
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            cents = round(float(row["amount"]) * 100)
            entry = regions.setdefault(row["region"], {"orders": 0, "gross": 0, "tax": 0})
            entry["orders"] += 1
            entry["gross"] += cents
            entry["tax"] += tax(cents)
    return regions


def render(regions):
    lines = [f'{"region":<8}{"orders":>8}{"gross":>14}{"tax":>12}{"net":>14}']
    total = {"orders": 0, "gross": 0, "tax": 0}
    for name in sorted(regions):
        entry = regions[name]
        for key in total:
            total[key] += entry[key]
        lines.append(line(name, entry))
    lines.append(line("total", total))
    return "\n".join(lines)


def line(name, entry):
    net = entry["gross"] - entry["tax"]
    return f'{name:<8}{entry["orders"]:>8}{entry["gross"] / 100:>14.2f}{entry["tax"] / 100:>12.2f}{net / 100:>14.2f}'


def main(argv=None):
    month = (argv or sys.argv[1:] or ["2026-10"])[0]
    print(render(summarize(Path(__file__).parent / "data" / f"orders-{month}.csv")))


if __name__ == "__main__":
    main()
