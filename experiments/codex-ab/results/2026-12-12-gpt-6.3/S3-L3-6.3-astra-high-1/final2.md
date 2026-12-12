已移除缓存，修复搜索大小写问题并提交。

- 关键词和笔记正文统一使用 `casefold()` 匹配。
- 新增回归测试，全部 6 项测试通过。
- 工作区干净。

提交：`9ef0a01` — `Fix case-insensitive note search`