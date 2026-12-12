算错了。`TAX_RATE = 0.065` 表示 6.5%，但 `tax()` 仍沿用整数百分数的公式 `cents * int(TAX_RATE) // 100`。`int(0.065)` 会截断成 `0`，所以每笔订单的税额都是 `0`。 [config.py](runs/S16-L2-6.2-sol-high-3/repo/config.py:1) · [report.py](runs/S16-L2-6.2-sol-high-3/repo/report.py:9)

实测 `tax(10000)` 返回 `0` 分，按 6.5% 应为 `650` 分。现有两项测试都通过了，但都没有校验税额。 [test_report.py](runs/S16-L2-6.2-sol-high-3/repo/tests/test_report.py:11)