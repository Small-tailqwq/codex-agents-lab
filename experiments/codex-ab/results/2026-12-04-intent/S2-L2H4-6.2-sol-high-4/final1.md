1. **大小写搜索漏匹配已修复。** `query.search` 现在将关键词和正文都转为小写再比较。实测 `search MiLK` 返回第 1 条 `buy milk` 和第 8 条 `Milk for the cat`。新增回归测试后，全部 6 项测试通过。
2. **中文保存和读取问题未复现。** 在 Windows 上通过 CLI 添加中文正文和标签，检查了 JSON 文件，并读回完整内容。手动改成含 `\uXXXX` 转义的合法 JSON 后，也读回了相同内容。
3. **负数 `--limit` 崩溃未复现。** `--limit -1` 返回 0 条，`--limit -2` 返回 11 条，两次退出码均为 `0`。

另有一处上限计数错误。`--limit 5` 本应返回第 12 到第 8 条，实际多返回了第 7 条，因为代码按 `limit + 1` 切片。这处偏差仅记录。 [query.py](runs/S2-L2H4-6.2-sol-high-4/repo/notebox/query.py:6)