已修复 `notebox/query.py` 中的切片边界错误，将 `[:limit + 1]` 改为 `[:limit]`。

- 已实测 `--limit 5` 正确输出 5 条。
- 新增了数量限制和 `--limit 0` 的回归测试。
- 全部 7 个测试通过。