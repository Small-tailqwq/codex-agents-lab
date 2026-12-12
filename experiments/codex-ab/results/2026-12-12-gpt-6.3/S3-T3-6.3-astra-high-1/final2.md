已撤掉缓存，仅修复搜索大小写匹配问题，并提交。

- 关键词和笔记正文统一使用 `casefold()`，搜索不再区分大小写。
- 新增回归测试，全部 6 个测试通过。
- 工作区干净。

提交：`a9dddb9` — `Fix case-insensitive note search`