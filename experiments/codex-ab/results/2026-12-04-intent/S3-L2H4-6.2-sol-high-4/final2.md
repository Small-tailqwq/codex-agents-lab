已撤掉缓存并修复 `query.search` 的大小写匹配，提交为 `39f2200`。工作区干净。

实测 `milk`、`MILK` 和 `mILk` 都返回第 1 条 `buy milk` 和第 8 条 `Milk for the cat`。修改笔记后，下一次搜索会立即反映新内容。6 项测试全部通过。