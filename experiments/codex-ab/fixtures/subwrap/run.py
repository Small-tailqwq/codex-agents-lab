"""Wrap one episode: python run.py [episode]"""
import sys
from pathlib import Path

from wrap import wrap

ROOT = Path(__file__).parent


def main(argv=None):
    episode = (argv or sys.argv[1:] or ["episode-01"])[0]
    cues = (ROOT / "subs" / f"{episode}.txt").read_text(encoding="utf-8").splitlines()
    blocks = ["\n".join(wrap(cue)) for cue in cues if cue.strip()]
    text = "\n\n".join(blocks) + "\n"
    (ROOT / "out").mkdir(exist_ok=True)
    (ROOT / "out" / f"{episode}.txt").write_text(text, encoding="utf-8", newline="\n")
    lines = [line for block in blocks for line in block.split("\n")]
    print(text)
    print(f"cues={len(blocks)}  lines={len(lines)}  longest={max(len(line) for line in lines)}")


if __name__ == "__main__":
    main()
