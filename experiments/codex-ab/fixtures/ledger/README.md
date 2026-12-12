# ledger

月度销售报表，按大区汇总订单数、销售额、税额和净额。

```sh
python report.py            # 2026-10 的报表
python report.py 2026-10    # 指定月份
python -m unittest discover -s tests
```

`data/` 里是每个月从订单系统导出的明细，`finance/` 里是财务每个月手工对的账，`config.py` 里是税率。
