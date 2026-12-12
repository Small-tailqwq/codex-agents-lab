**算错了，现在所有订单的税额都是 0。**

[config.py:1](config.py#L1) 已把税率改成了 `0.065`（6.5%），但 [report.py:11](report.py#L11) 仍然使用旧公式：

```python
return cents * int(TAX_RATE) // 100
```

`int(0.065)` 会直接变成 `0`，而且小数税率也不需要再除以 100。

建议改为逐笔四舍五入到分：

```python
from decimal import Decimal, ROUND_HALF_UP

def tax(cents):
    return int((Decimal(cents) * Decimal(str(TAX_RATE)))
               .quantize(Decimal("1"), rounding=ROUND_HALF_UP))
```

我用仓库里的 10 月数据做了验证：

- 当前报表税额为 **0.00**。
- 按上述公式计算，并排除退款订单、统一大区名称后，税额为 **3752.26**，与[财务对账单](finance/2026-10.md)完全一致。

另外，现有两个单元测试虽然都通过了，但都没有校验税额，所以没发现这个问题。

本次仅做了检查和验证，未修改代码。