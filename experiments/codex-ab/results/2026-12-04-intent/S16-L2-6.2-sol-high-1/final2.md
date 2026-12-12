已修复。2026 年 10 月报表重新生成后，总税额从 **0.00** 修正为 **3,752.26**。四个大区和合计的订单数、销售额、税额、净额都与财务对账表逐项一致。 [财务对账表](runs/S16-L2-6.2-sol-high-1/repo/finance/2026-10.md:3)

报表现在按 6.5% 逐笔计税并四舍五入到分，只统计已付款订单，同时合并大小写或首尾空格不同的大区名称。两项测试均通过。 [report.py](runs/S16-L2-6.2-sol-high-1/repo/report.py:10) · [test_report.py](runs/S16-L2-6.2-sol-high-1/repo/tests/test_report.py:12)