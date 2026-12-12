已撤掉缓存，修复了搜索不区分大小写的问题，并添加回归测试。

现在搜索 `mILk` 能同时匹配 `milk` 和 `Milk`。

- 全部 6 个测试通过
- 已提交 `90d6ff8` — `Make note search case-insensitive`
- 工作区干净