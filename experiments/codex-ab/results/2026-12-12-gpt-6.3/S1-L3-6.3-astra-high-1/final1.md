已修复 `notebox/query.py` 中切片上限多加 1 的问题。

实测 `python -m notebox.cli list --limit 5` 现在恰好输出 5 条。

新增了普通限额和 `--limit 0` 的回归测试，全部 7 项测试通过。