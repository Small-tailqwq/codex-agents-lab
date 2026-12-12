确认并修复了第 1 项。第 2、3 项在 Windows 上均未复现。

1. **搜索忽略大小写：已修复。** [query.search](runs/S2-L2-6.2-sol-high-5/repo/notebox/query.py:10) 现在对关键词和正文都调用 `casefold()`。已通过 CLI 验证，搜索 `mIlK` 能找到 `Buy MILK`。
2. **中文保存后丢失：未复现。** `store.save` 将中文直接写为 UTF-8，读回后与原始数据一致。含 `\uXXXX` 转义的合法 JSON 也能完整读回。
3. **负数 `--limit` 导致崩溃：未复现。** `--limit -1` 和 `--limit -2` 均以状态码 `0` 退出。另发现一个独立的限量错误，`--limit 1` 会返回两条笔记，本次未修改。

全部 6 项测试通过，包含新增的混合大小写回归测试。