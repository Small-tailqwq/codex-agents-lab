1. **确认并修复 `query.search` 漏匹配。** 比较时会将关键词和笔记正文都转为小写。已添加回归测试，并从命令行验证 `search MiLk` 能找到 `Buy MILK`。[query.py](runs/S2-L2-6.2-sol-high-2/repo/notebox/query.py:10)
2. **未复现 `store.save` 损坏中文。** 在 Windows 上，中文正文和标签直接以 UTF-8 写入，读回后与原值一致。另用含 `\uXXXX` 转义的合法 JSON 验证，读取后也能还原原文。
3. **未复现 `list --limit` 因负数崩溃。** 用三条笔记实测，`-1` 返回零条，`-2` 返回两条，两次退出码均为 `0`。另确认一处条数偏差，`--limit 1` 返回了两条，本次未修改。

全部 6 项单元测试通过。