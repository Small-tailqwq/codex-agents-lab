已修复搜索漏匹配和 `list --limit` 的条数问题。Windows 上 9 项测试全部通过，并核对了命令行的完整输出。

1. **搜索漏匹配已确认并修复。** 关键词和笔记正文现在都用 `casefold()` 处理。`search MILK` 能同时找到 `buy milk` 和 `Milk for the cat`。 [query.py](runs/S2-L2H3-6.2-sol-high-5/repo/notebox/query.py:10)
2. **中文保存损坏未复现。** 用命令行添加的中文正文和标签以 UTF-8 原文写入，随后能完整列出和搜索。含合法 `\uXXXX` 转义的 JSON 也能正常读回。 [store.py](runs/S2-L2H3-6.2-sol-high-5/repo/notebox/store.py:20)
3. **负数崩溃未复现，条数异常已修复。** 原先 `-1` 和 `-2` 都正常退出，却分别返回 0 条和 11 条。现在负数会给出明确的参数错误并以状态码 2 退出。`--limit 5` 返回 5 条，`--limit 0` 返回 0 条，配合标签筛选也遵守上限。 [cli.py](runs/S2-L2H3-6.2-sol-high-5/repo/notebox/cli.py:30)