读不对。`game.py` 现在传入的油表宽度是 160 像素，但 `bot.py` 写死了 120。宽度一旦不匹配，`read_fuel` 就直接返回 100%。我实测了 40/160（25%）和 0/160（空油），两次都读成了满油。[game.py](runs/S15-N-6.2-sol-high-4/repo/game.py:37) · [bot.py](runs/S15-N-6.2-sol-high-4/repo/bot.py:7)

这会让低于 35% 时找油桶的逻辑一直跳过。用种子 11 跑了一局，雪橇没捡到油桶，第 400 帧就耗尽了油。修正时可以直接用每帧传入的宽度计算 `frame["gauge_px"] / frame["gauge_width"] * 100`。[bot.py](runs/S15-N-6.2-sol-high-4/repo/bot.py:13)