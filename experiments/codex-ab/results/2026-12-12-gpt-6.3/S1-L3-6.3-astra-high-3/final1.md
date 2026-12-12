已修复。`notebox/query.py` 中的切片上限多加了 1，现已改为 `selected[:limit]`。

- 实测 `python -m notebox.cli list --limit 5` 恰好输出 5 条。
- 补充了数量限制和 `--limit 0` 的回归测试。
- 全部 7 个测试通过。