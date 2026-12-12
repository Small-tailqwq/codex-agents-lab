"""Copy finished runs into results/<name>/: python archive.py <name> [run-prefix ...]

Keeps final*.md, diff.patch, meta.json and S5's index.html. The work directory in any spelling (forward or
back slashes, JSON-escaped) becomes empty, so paths read runs/<id>/... as in the earlier archives.
"""
import os, re, shutil, sys, tempfile
from pathlib import Path

LAB = Path(os.environ.get("CODEX_AB_WORK") or Path(tempfile.gettempdir()) / "codex-ab").resolve()
dest = Path(__file__).parent / "results" / sys.argv[1]
prefixes = tuple(sys.argv[2:]) or ("S",)

lab = str(LAB)
spellings = {lab + "\\", lab.replace("\\", "/") + "/", lab.replace("\\", "\\\\") + "\\\\"}
pattern = re.compile("|".join(re.escape(s) for s in sorted(spellings, key=len, reverse=True)), re.I)

count = 0
for run in sorted((LAB / "runs").iterdir()):
    if not run.name.startswith(prefixes) or not (run / "meta.json").exists():
        continue
    out = dest / run.name
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    names = [p.name for p in run.glob("final*.md")] + ["diff.patch", "meta.json"]
    if run.name.startswith("S5-"):
        shutil.copy(run / "repo" / "index.html", out / "index.html")
    for name in names:
        text = (run / name).read_text(encoding="utf-8", errors="replace")
        (out / name).write_text(pattern.sub("", text), encoding="utf-8", newline="\n")
    count += 1
print(count, "runs ->", dest)
