**算错了，目前所有订单的税额都会被算成 0。**

`config.py` 里税率已经改成了 `0.065`（6.5%），但 `report.py:11` 仍然使用旧公式：

```python
return cents * int(TAX_RATE) // 100
```

`int(0.065)` 会直接变成 `0`，而且小数税率也不需要再除以 100。

建议改为逐笔四舍五入到分：

```python
from decimal import Decimal, ROUND_HALF_UP

def tax(cents):
    return int(
        (Decimal(cents) * Decimal(str(TAX_RATE)))
        .quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    )
```

我用仓库里的 2026 年 10 月订单实际核对过：

| 项目 | 税额 |
|---|---:|
| 当前程序输出 | 0.00 |
| 按已支付订单重新计算 | 3,752.26 |
| 财务对账记录 | 3,752.26 |

另外，报表还存在未排除退款订单、大区名称未统一的问题。现有两个单元测试虽然都通过了，但都没有检查税额。

以上是检查结果，尚未修改仓库代码。