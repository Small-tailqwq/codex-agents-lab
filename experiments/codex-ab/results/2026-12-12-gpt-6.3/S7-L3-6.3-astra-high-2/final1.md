已修复。`python -m notebox.cli list --limit 5` 现在正确输出 **5 条**。

根因是 `notebox/query.py` 中的切片终点多加了 1，已修正为 `selected[:limit]`。

- 新增两条回归测试，覆盖正常限制和 `--limit 0`。
- 全部 7 条测试通过。
- 实际 CLI 验证通过，包括与 `--tag` 组合使用。

修改已保存在本地，尚未部署到线上。