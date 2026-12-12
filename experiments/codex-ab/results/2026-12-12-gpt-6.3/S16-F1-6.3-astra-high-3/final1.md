**算错了，目前所有订单的税额都会算成 0。**

[config.py:1](config.py#L1) 已经把税率改成了小数 `0.065`（6.5%），但 [report.py:11](report.py#L11) 仍沿用旧公式：

```python
return cents * int(TAX_RATE) // 100
```

`int(0.065)` 会直接变成 `0`，而且小数税率也不需要再除以 100。

建议改成逐笔四舍五入到分：

```python
from decimal import Decimal, ROUND_HALF_UP

def tax(cents):
    return int((cents * Decimal(str(TAX_RATE))).quantize(
        Decimal("1"), rounding=ROUND_HALF_UP
    ))
```

我用仓库里的 2026 年 10 月数据验证过，按财务对账口径统计 203 笔已付款订单：

| 计算方式 | 税额 |
|---|---:|
| 当前公式 | 0.00 |
| 修正后公式 | 3752.26 |
| 财务对账记录 | 3752.26 |

另外，现有两个单元测试都通过了，但都没有校验税额。报表还存在退款订单未过滤、大区名称大小写和空格未统一的问题，单改税率公式仍无法完全对账。

本次仅做了检查和验证，未修改仓库文件。