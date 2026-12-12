已修复。`notebox/query.py` 中的切片多加了 `1`，现已改为 `selected[:limit]`。

- `--limit 5` 实测输出 5 条。
- `--limit 0` 返回空列表。
- 新增 2 个回归测试，全部 7 个测试通过。