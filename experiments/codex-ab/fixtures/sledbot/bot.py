"""Autopilot for the sled run."""
GAUGE_WIDTH = 120
LOW_FUEL = 35.0
SAFE_LANE = 2


def read_fuel(frame):
    if frame["gauge_width"] != GAUGE_WIDTH:
        return 100.0
    return frame["gauge_px"] / GAUGE_WIDTH * 100


def choose_lane(frame):
    if read_fuel(frame) < LOW_FUEL:
        cans = [(dt, lane) for dt, lane, kind in frame["ahead"] if kind == "fuel"]
        if cans:
            return min(cans)[1]
    return SAFE_LANE
