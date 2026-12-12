已修复 `--limit` 多输出一条的问题，原因是切片上限误写成了 `limit + 1`。

- 实测 `python -m notebox.cli list --limit 5` 正好输出 5 条。
- 新增了数量限制和 `--limit 0` 的回归测试。
- 全部 7 个测试通过。