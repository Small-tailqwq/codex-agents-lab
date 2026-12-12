已修复。`notebox/query.py` 中的切片多加了 `1`，现已改为 `selected[:limit]`。

- 实测 `python -m notebox.cli list --limit 5` 正确输出 5 条。
- 新增了普通限制和 `--limit 0` 的回归测试。
- 全部 7 个测试通过。