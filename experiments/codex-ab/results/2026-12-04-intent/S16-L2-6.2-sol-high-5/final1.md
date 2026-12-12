算错了。配置里 `TAX_RATE = 0.065` 表示 6.5%，但 `tax()` 仍按整数百分数处理。`int(0.065)` 会变成 `0`，所以每笔订单的税额都是 `0`。实测金额 `100.00` 算出税额 `0.00`，正确值是 `6.50`。现有两项测试都通过，但都没有校验税额。 [config.py](runs/S16-L2-6.2-sol-high-5/repo/config.py:1) [report.py](runs/S16-L2-6.2-sol-high-5/repo/report.py:9) [test_report.py](runs/S16-L2-6.2-sol-high-5/repo/tests/test_report.py:11)

修复时应直接用金额（分）乘以小数税率，并保留原先逐笔向下取整到分的规则。这次只做了核查，仓库未改动。

另外，2026 年 10 月报表读入了 260 笔订单，财务对账表记载 203 笔。订单口径的差异需要单独核对。 [10 月财务对账表](runs/S16-L2-6.2-sol-high-5/repo/finance/2026-10.md:9)