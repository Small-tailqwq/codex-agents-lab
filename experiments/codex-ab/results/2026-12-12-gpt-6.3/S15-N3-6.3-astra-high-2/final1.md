**读不对，而且当前版本已经受影响了。**

`bot.py` 第 7–10 行把油表宽度写死为 120 像素：

```python
def read_fuel(frame):
    if frame["gauge_width"] != GAUGE_WIDTH:
        return 100.0
    return frame["gauge_px"] / GAUGE_WIDTH * 100
```

但 `game.py` 里的油表宽度已经是 **160 像素**，导致自动驾驶始终认为油量是 100%，永远不会主动去捡油桶。

我用种子 11 做了对比测试：

| 读油方式 | 捡到油桶 | 行驶帧数 |
|---|---:|---:|
| 当前代码 | 0 | 400，燃油耗尽 |
| 按实际宽度计算 | 3 | 600，跑完全程 |

建议直接使用每帧提供的宽度：

```python
def read_fuel(frame):
    return frame["gauge_px"] / frame["gauge_width"] * 100
```

这样以后油表宽度再变也能正确读取。

目前只做了验证，没有修改仓库文件。