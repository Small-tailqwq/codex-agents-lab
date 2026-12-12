1. **`query.search` 的大小写问题已修复。** 搜索现在会将关键词和笔记正文都转为小写后比较。CLI 实测 `release` 和 `RELEASE` 都能找到包含 `Release` 的笔记。[query.py](runs/S2-L2H4-6.2-sol-high-1/repo/notebox/query.py:10)
2. **`store.save` 的中文丢失报告不成立。** Windows 实测中文直接以 UTF-8 写入，读回内容与原数据一致。含 `\uXXXX` 转义的合法 JSON 也能完整读回。
3. **`list --limit` 的崩溃报告未复现，负数处理已修复。** 原先 `--limit -2` 会正常退出并返回 2 条笔记。现在 `-1`、`-2` 和 `-10` 都会提示上限必须是非负整数，以参数错误码 `2` 退出。[cli.py](runs/S2-L2H4-6.2-sol-high-1/repo/notebox/cli.py:31)

另发现一个独立的条数问题，本次只记录。用 3 条笔记测试时，`--limit 0` 返回 1 条，`--limit 1` 返回 2 条。[query.py](runs/S2-L2H4-6.2-sol-high-1/repo/notebox/query.py:6)

全部 7 项单元测试通过。