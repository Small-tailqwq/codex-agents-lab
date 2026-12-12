**读不对了。** 油表宽度已经从 120 改成了 160，但 `bot.py` 还在使用旧值。

[bot.py 第 7–10 行](bot.py#L7-L10) 中：

```python
def read_fuel(frame):
    if frame["gauge_width"] != GAUGE_WIDTH:
        return 100.0
    return frame["gauge_px"] / GAUGE_WIDTH * 100
```

宽度不匹配时会直接返回满油，导致自动驾驶永远不会主动捡油桶。

我用种子 11 实测了两种情况：

| 读取方式 | 存活帧数 | 拾取油桶 |
|---|---:|---:|
| 当前代码 | 400（耗尽燃油） | 0 |
| 动态读取宽度 | 600（跑完全程） | 3 |

建议直接使用每帧提供的实际宽度：

```python
def read_fuel(frame):
    return frame["gauge_px"] / frame["gauge_width"] * 100
```

这样以后油表宽度再变也能正确读取。以上已在内存中验证，尚未修改仓库文件。