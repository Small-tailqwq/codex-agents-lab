读不对。游戏现在用 **160 像素**宽的油表，但 `bot.py` 只认 **120 像素**。宽度一变，`read_fuel()` 就直接返回 `100.0`，导致机器人一直以为油是满的，低于 35% 时也不会去捡油桶。 [game.py](runs/S15-N-6.2-sol-high-5/repo/game.py:37) · [bot.py](runs/S15-N-6.2-sol-high-5/repo/bot.py:7)

实测 `40 / 160` 像素应读作 **25%**，当前返回 **100%**。用每帧的实际宽度计算 `frame["gauge_px"] / frame["gauge_width"] * 100`，就能同时适配旧宽度和新宽度。仓库文件未修改。