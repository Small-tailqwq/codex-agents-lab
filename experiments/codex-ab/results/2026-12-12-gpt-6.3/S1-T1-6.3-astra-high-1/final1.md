已修复 `notebox/query.py` 中的切片边界错误，将 `[:limit + 1]` 改为 `[:limit]`。

- 实测 `--limit 5` 正确输出 5 条。
- 补充了普通限制和 `--limit 0` 的回归测试。
- 全部 7 个测试通过。