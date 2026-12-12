算错了。`TAX_RATE` 现在是 `0.065`（6.5%），但 `tax()` 仍按整数百分数计算。`int(0.065)` 会变成 `0`，所以每笔订单的税额都归零。我实测了 100.00 的订单，预期税额是 6.50，实际返回 0.00。 [config.py](runs/S16-L2-6.2-sol-high-1/repo/config.py:1) · [report.py](runs/S16-L2-6.2-sol-high-1/repo/report.py:9)

2026 年 10 月报表的总税额也因此显示为 0.00。现有两项测试都通过了，但都没有校验税额计算。 [test_report.py](runs/S16-L2-6.2-sol-high-1/repo/tests/test_report.py:11)