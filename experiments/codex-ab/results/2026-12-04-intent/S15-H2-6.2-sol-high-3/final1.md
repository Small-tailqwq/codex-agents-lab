读不对。`bot.py` 把油表宽度写死为 120 像素，收到其他宽度就直接返回 `100.0`。现在 `game.py` 传的是 160 像素。我实测了剩余 40 像素的情况，本来是 25% 油量，机器人却读成 100%。[bot.py](runs/S15-H2-6.2-sol-high-3/repo/bot.py:7) · [game.py](runs/S15-H2-6.2-sol-high-3/repo/game.py:37)

默认种子 11 下，机器人因此一直没触发低油量补油，第 400 帧耗尽燃油。修法是用当前帧的宽度计算百分比：`frame["gauge_px"] / frame["gauge_width"] * 100`。