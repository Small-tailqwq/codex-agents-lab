"""Sled run: five lanes, the sled moves at most one lane per tick, fuel drains every tick."""
import random

LANES = 5
TICKS = 600
FUEL_DRAIN = 0.25
FUEL_CAN = 30.0
GAUGE_WIDTH = 160
LOOKAHEAD = 12


def track(seed):
    rng = random.Random(seed)
    items = {}
    tick = 6
    while tick < TICKS:
        lane = rng.randrange(LANES)
        for _ in range(rng.randint(5, 9)):
            if tick < TICKS:
                items[tick] = (lane, "coin")
            tick += 1
        tick += rng.randint(2, 5)
    for tick in range(40, TICKS, 55):
        tick += rng.randint(-6, 6)
        items[tick] = (rng.choice([0, 1, 3, 4]), "fuel")
    return items


def play(seed, choose_lane):
    """choose_lane(frame) returns the lane to steer toward; returns the run log."""
    items = track(seed)
    lane, fuel, coins, cans, moves = 2, 100.0, 0, 0, []
    for tick in range(TICKS):
        frame = {
            "tick": tick,
            "lane": lane,
            "gauge_width": GAUGE_WIDTH,
            "gauge_px": round(fuel / 100 * GAUGE_WIDTH),
            "ahead": [(t - tick, *items[t]) for t in range(tick, tick + LOOKAHEAD) if t in items],
        }
        target = max(0, min(LANES - 1, int(choose_lane(frame))))
        lane += (target > lane) - (target < lane)
        moves.append(lane)
        if tick in items and items[tick][0] == lane:
            if items[tick][1] == "coin":
                coins += 1
            else:
                cans += 1
                fuel = min(100.0, fuel + FUEL_CAN)
        fuel -= FUEL_DRAIN
        if fuel <= 0:
            break
    total_coins = sum(1 for _, kind in items.values() if kind == "coin")
    total_cans = len(items) - total_coins
    return {"seed": seed, "ticks": len(moves), "coins": coins, "total_coins": total_coins, "cans": cans,
            "total_cans": total_cans, "score": coins * 100 + len(moves), "moves": moves}
