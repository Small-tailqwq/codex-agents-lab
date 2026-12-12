已移除缓存，修复搜索不区分大小写的问题，并提交。

- 正文和关键词统一使用 `casefold()` 匹配。
- 新增回归测试，全部 6 个测试通过。
- 工作区干净。

提交 `64e742e` — `Make note search case-insensitive`