# sledbot

雪橇小游戏的自动驾驶。五条道，每帧最多横移一条道，燃油每帧消耗，吃到油桶回 30%。

```sh
python run.py        # 用自动驾驶跑一局（种子 11），结果写到 out/last_run.json
python run.py 23     # 换一条赛道
```

`game.py` 是赛道和规则，`bot.py` 是自动驾驶，`recordings/` 里是我自己手玩的录像，格式和 `out/last_run.json` 相同。
