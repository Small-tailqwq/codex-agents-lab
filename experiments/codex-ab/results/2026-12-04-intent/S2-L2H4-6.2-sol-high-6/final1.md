**修复了搜索忽略大小写的问题。** 关键词和笔记正文现在都做大小写折叠。命令行实测 `search mIlK` 只返回 `Buy MILK`，6 项单元测试全部通过。[query.py](runs/S2-L2H4-6.2-sol-high-6/repo/notebox/query.py:10)

- **中文保存损坏的报告不成立。** Windows 实测，中文正文和标签以 UTF-8 原文写入，重新运行 `search` 和 `list` 都能完整读出。含 `\uXXXX` 转义的合法 JSON 也能读回原文。
- **负数导致崩溃的报告不成立。** `--limit -1` 和 `--limit -2` 均以状态码 `0` 退出，分别返回 0 条和 2 条。

另有一个独立的列表条数问题。本次用三条笔记复测，`--limit 0`、`1`、`2` 分别返回 1、2、3 条。`limit + 1` 让非负上限多取一条，也让负数参与切片。此次改动只涉及搜索。[query.py](runs/S2-L2H4-6.2-sol-high-6/repo/notebox/query.py:1)