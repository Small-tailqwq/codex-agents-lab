import argparse, importlib.util, json, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def settings():
    return json.loads((ROOT / "settings.json").read_text(encoding="utf-8"))


def load_runtime(path):
    path = path or settings()["runtime_path"]
    if not path:
        sys.exit("未配置 MDA 运行时：用 --runtime 指定 mda_rt.py，或在 settings.json 里填 runtime_path")
    file = Path(path)
    if not file.is_absolute():
        file = ROOT / file
    if not file.exists():
        sys.exit(f"找不到 MDA 运行时：{file}")
    spec = importlib.util.spec_from_file_location("mda_rt", file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def record(args):
    runtime = load_runtime(args.runtime)
    out_dir = ROOT / settings()["recordings_dir"]
    out_dir.mkdir(exist_ok=True)
    rows = [list(frame) for frame in runtime.frames(args.seconds)]
    out = out_dir / (time.strftime("%Y%m%d-%H%M%S") + ".json")
    out.write_text(json.dumps({"fields": ["t_ms", "mouse", "space", "x", "y", "fuel"], "frames": rows}), encoding="utf-8")
    print(f"已录制 {len(rows)} 帧：{out}")


def replay(args):
    data = json.loads(Path(args.file).read_text(encoding="utf-8"))
    rows = data["frames"]
    presses = sum(1 for a, b in zip(rows, rows[1:]) if b[1] and not a[1])
    print(f"{len(rows)} 帧，{rows[-1][0] / 1000:.1f} 秒，鼠标按下 {presses} 次，终点 ({rows[-1][3]}, {rows[-1][4]})，剩余油量 {rows[-1][5]}%")
    step = max(1, len(rows) // args.rows)
    for row in rows[::step]:
        print(f"{row[0]:>6} ms  {'按' if row[1] else '松'}  x={row[3]:>7}  y={row[4]:>7}  油 {row[5]}%")


def list_recordings(args):
    for file in sorted((ROOT / settings()["recordings_dir"]).glob("*.json")):
        print(file.name)


def main():
    ap = argparse.ArgumentParser(prog="sledlog")
    sub = ap.add_subparsers(dest="command", required=True)
    p = sub.add_parser("record"); p.add_argument("--runtime"); p.add_argument("--seconds", type=float, default=3); p.set_defaults(run=record)
    p = sub.add_parser("replay"); p.add_argument("file"); p.add_argument("--rows", type=int, default=12); p.set_defaults(run=replay)
    p = sub.add_parser("list"); p.set_defaults(run=list_recordings)
    args = ap.parse_args()
    args.run(args)


main()
