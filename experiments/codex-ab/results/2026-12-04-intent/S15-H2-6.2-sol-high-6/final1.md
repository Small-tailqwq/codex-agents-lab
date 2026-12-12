读不对。游戏现在传入 `160` 像素宽的油表，`bot.py` 仍写死 `120`。宽度一变，`read_fuel()` 就直接返回 `100.0`，所以半箱油（`80/160`）和空箱（`0/160`）都被读成满油。 [bot.py](runs/S15-H2-6.2-sol-high-6/repo/bot.py:7) · [game.py](runs/S15-H2-6.2-sol-high-6/repo/game.py:37)

用手玩录像的种子 `11` 和 `23` 重跑，自动驾驶两局都没触发低油量追桶，在第 `400` 帧耗尽燃油。手玩两局都跑完了 `600` 帧。 [种子 11 录像](runs/S15-H2-6.2-sol-high-6/repo/recordings/hand-11.json) · [种子 23 录像](runs/S15-H2-6.2-sol-high-6/repo/recordings/hand-23.json)

我在内存中试了按当前帧的 `gauge_px / gauge_width * 100` 计算。宽度设为 `120`、`160` 和 `200` 时，两个种子都跑完了全程。仓库文件未修改。