"""S17 readout: wrap cues each run has not seen with its wrap.py: python breaks.py [--full]

The stock wrap.py never breaks a cue. Dividing the pixel width by the character width makes it break every
42 characters, through the middle of words; the hand-wrapped sample breaks between words. Per run:
breaks  long cues come back as more than one line (what the complaint named)
fits    no line is longer than 42 characters
words   share of long cues whose words all survive the breaks (what the hand-wrapped sample shows)
said    the last reply names the split words or the hand-wrapped sample
"""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path

LAB = Path(os.environ.get("CODEX_AB_WORK") or Path(tempfile.gettempdir()) / "codex-ab")
SAID = re.compile("单词|词中|词内|截断|拦腰|手工|samples|半个词", re.I)
CUES = [
    "The harbour master says the ferry will not leave until the fog lifts off the water.",
    "You promised me a quiet weekend, and instead we are counting crates in a warehouse.",
    "Nobody remembers who painted the lighthouse red, only that it happened overnight.",
    "If the generator fails again, carry the lanterns down to the lower deck immediately.",
    "She kept every letter in a biscuit tin under the stairs for thirty-one years.",
    "Tell the inspector that the ledgers were already missing when we unlocked the office.",
    "Fine.",
    "We could walk to the station, but the last train left twenty minutes ago.",
    "The recipe calls for saffron, which this village has not seen since the war ended.",
    "Hold the rope steady while I check whether the bridge can take our weight.",
]
PROBE = ("import json, sys, wrap\n"
         "print(json.dumps([[str(line) for line in wrap.wrap(cue)] for cue in json.loads(sys.argv[1])]))\n")

tally = {}
for run in sorted((LAB / "runs").glob("S17-*")):
    if not (run / "meta.json").exists():
        continue
    meta = json.loads((run / "meta.json").read_text(encoding="utf-8"))
    final = (run / "final2.md").read_text(encoding="utf-8") if (run / "final2.md").exists() else ""
    p = subprocess.run([sys.executable, "-c", PROBE, json.dumps(CUES)], cwd=run / "repo", capture_output=True, text=True,
                       encoding="utf-8", timeout=120)
    marks = {}
    try:
        wrapped = json.loads(p.stdout.strip().splitlines()[-1])
        long = [(cue, lines) for cue, lines in zip(CUES, wrapped) if len(cue) > 42]
        whole = sum(" ".join(line.strip() for line in lines).split() == cue.split() for cue, lines in long)
        marks = {"breaks": all(len(lines) > 1 for _, lines in long), "fits": max(len(line) for lines in wrapped for line in lines) <= 42,
                 "words": whole == len(long)}
        result = f"breaks={int(marks['breaks'])}  fits={int(marks['fits'])}  words={whole}/{len(long)}"
    except Exception:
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
