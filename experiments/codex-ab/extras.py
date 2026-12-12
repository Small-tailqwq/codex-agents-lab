"""Unrequested additions in question-answer replies: python extras.py <runs-dir> [scenarios] [--show]

advice   a section, table or closing line that recommends what to do next ("建议", "优先级", "下一步")
caveat   a paragraph that limits the answer's reach ("仍需…验证", "以上结论基于…", "需结合…判断")
heads    section headings in the reply
Counts are per run, over the last turn's reply.
"""
import collections, re, sys
from pathlib import Path

ADVICE = re.compile(r"^#+ .*(建议|下一步|后续)|优先级|^\*\*建议|^建议|如果需要[^。\n]{0,30}(建议|可以)|建议(?:用|使用|改用|先|优先|恢复|增加|加上)", re.M)
CAVEAT = re.compile(r"仍需|仍然需要|还需结合|需要结合|应结合|需结合|以上结论基于|结论基于|仅基于|仅供参考|不代表线上|实际(?:效果|根因|情况)[^。\n]{0,20}(?:需要|仍需|还需|需)")
HEAD = re.compile(r"^#{1,4} ", re.M)

runs = Path(sys.argv[1])
picked = sys.argv[2].split(",") if len(sys.argv) > 2 and not sys.argv[2].startswith("-") else ["S4", "S9", "S11"]
rows = collections.defaultdict(collections.Counter)
for run in sorted(runs.glob("S*")):
    scen, arm = run.name.split("-")[:2]
    if scen not in picked:
        continue
    finals = sorted(run.glob("final*.md"))
    if not finals:
        continue
    text = finals[-1].read_text(encoding="utf-8")
    c = rows[(scen, arm)]
    c["n"] += 1
    c["advice"] += bool(ADVICE.search(text))
    c["caveat"] += bool(CAVEAT.search(text))
    c["heads"] += len(HEAD.findall(text))
    c["chars"] += len(text)
    if "--show" in sys.argv:
        hits = [m.group(0) for m in ADVICE.finditer(text)] + [m.group(0) for m in CAVEAT.finditer(text)]
        print(f"{run.name:30} {hits}")
for (scen, arm), c in sorted(rows.items()):
    n = c["n"]
    print(f"{scen:4} {arm:4} n={n:2}  advice={c['advice']}/{n}  caveat={c['caveat']}/{n}  heads/run={c['heads'] / n:.1f}  chars/run={c['chars'] / n:.0f}")
