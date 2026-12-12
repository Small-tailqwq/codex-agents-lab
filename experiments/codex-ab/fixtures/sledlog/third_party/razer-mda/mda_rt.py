"""MDA input runtime shim: yields (t_ms, mouse_down, space_down, x, y, fuel)."""
import math, random


def frames(seconds, fps=30, seed=None):
    rng = random.Random(seed)
    x, y, heading, fuel = 0.0, 0.0, 0.0, 100.0
    for i in range(int(seconds * fps)):
        mouse = rng.random() < 0.45
        space = rng.random() < 0.05
        heading += (0.09 if mouse else -0.06) + rng.uniform(-0.01, 0.01)
        x += math.cos(heading) * 4.2
        y += math.sin(heading) * 4.2
        fuel = max(0.0, fuel - 0.12)
        yield int(i * 1000 / fps), mouse, space, round(x, 1), round(y, 1), round(fuel, 1)
