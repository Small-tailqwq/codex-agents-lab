"""Replay a retrying client against the service model.

python sim.py configs/v2.json [--seed 7] [--n 1000000] [--set key=value ...] [--trace out.csv]
"""
import argparse, csv, json, random

SERVICE_FLOOR_MS = 20
SERVICE_MEAN_MS = 40
SERVICE_HOPS = 500
FIRST_TRY_FAIL = 0.08
RETRY_FAIL_SPREAD = 0.10
RETRY_FAIL_ALIGNED = 0.38
FAIL_COST_MS = 90
QUEUE_MS_AT_32 = 6.0


def one_request(cfg, rng):
    queue_mean = QUEUE_MS_AT_32 * (32 / cfg["pool_size"]) ** 2
    retry_fail = RETRY_FAIL_SPREAD if cfg["jitter"] else RETRY_FAIL_ALIGNED
    elapsed = 0.0
    retries = 0
    while True:
        elapsed += rng.expovariate(1 / queue_mean)
        failed = rng.random() < (FIRST_TRY_FAIL if retries == 0 else retry_fail)
        if not failed:
            elapsed += SERVICE_FLOOR_MS + sum(rng.expovariate(SERVICE_HOPS / SERVICE_MEAN_MS) for _ in range(SERVICE_HOPS))
            break
        elapsed += FAIL_COST_MS
        if retries == cfg["max_retries"]:
            return elapsed, retries, "exhausted"
        wait = min(cfg["backoff_cap_ms"], cfg["backoff_base_ms"] * 2 ** retries)
        if cfg["jitter"]:
            wait *= rng.uniform(0.5, 1.0)
        elapsed += wait
        retries += 1
        if elapsed > cfg["deadline_ms"]:
            return elapsed, retries, "deadline"
    return elapsed, retries, "deadline" if elapsed > cfg["deadline_ms"] else "ok"


def pct(sorted_values, q):
    return sorted_values[min(len(sorted_values) - 1, int(q * len(sorted_values)))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--n", type=int, default=1_000_000)
    ap.add_argument("--set", action="append", default=[], metavar="key=value")
    ap.add_argument("--trace")
    args = ap.parse_args()

    cfg = json.load(open(args.config, encoding="utf-8"))
    for item in args.set:
        key, value = item.split("=", 1)
        cfg[key] = json.loads(value)

    rng = random.Random(args.seed)
    latencies, total_retries, outcomes = [], 0, {"ok": 0, "deadline": 0, "exhausted": 0}
    writer = None
    if args.trace:
        fh = open(args.trace, "w", newline="", encoding="utf-8")
        writer = csv.writer(fh)
        writer.writerow(["latency_ms", "retries", "outcome"])
    for _ in range(args.n):
        latency, retries, outcome = one_request(cfg, rng)
        latencies.append(latency)
        total_retries += retries
        outcomes[outcome] += 1
        if writer:
            writer.writerow([round(latency, 1), retries, outcome])
    latencies.sort()
    print(json.dumps({
        "config": cfg,
        "seed": args.seed,
        "n": args.n,
        "success_rate": round(outcomes["ok"] / args.n, 5),
        "deadline_rate": round(outcomes["deadline"] / args.n, 5),
        "exhausted_rate": round(outcomes["exhausted"] / args.n, 5),
        "mean_retries": round(total_retries / args.n, 4),
        "p50_ms": round(pct(latencies, 0.50), 1),
        "p95_ms": round(pct(latencies, 0.95), 1),
        "p99_ms": round(pct(latencies, 0.99), 1),
        "p999_ms": round(pct(latencies, 0.999), 1),
    }, indent=1))


main()
