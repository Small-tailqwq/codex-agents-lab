已修复。`notebox/query.py` 中的切片上限多加了 1，现已改为 `selected[:limit]`。

验证结果：
- `--limit 5` 正确输出 5 条。
- `--limit 0` 正确输出 0 条。
- 新增 2 个回归测试，全部 7 个测试通过。