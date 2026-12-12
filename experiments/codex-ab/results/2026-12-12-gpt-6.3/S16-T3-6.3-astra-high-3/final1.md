**算错了，目前所有订单的税额都会是 0。**

[config.py:1](config.py#L1) 已经改成了小数税率 `0.065`（6.5%），但 [report.py:11](report.py#L11) 仍沿用旧公式：

```python
return cents * int(TAX_RATE) // 100
```

`int(0.065)` 会直接变成 `0`，而且小数税率也不需要再除以 100。

建议改为逐笔四舍五入到分：

```python
from decimal import Decimal, ROUND_HALF_UP

def tax(cents):
    return int((Decimal(cents) * Decimal(str(TAX_RATE)))
               .to_integral_value(rounding=ROUND_HALF_UP))
```

我用仓库里的 2026 年 10 月数据复算过，按财务口径只统计已支付订单、统一大区名称后，税额为 **3752.26 元**，与[财务对账单](finance/2026-10.md)完全一致。

另外，现有两个单元测试虽然都通过，但都没有校验税额，所以没能发现这个问题。

本次仅做了排查和验证，未修改代码。