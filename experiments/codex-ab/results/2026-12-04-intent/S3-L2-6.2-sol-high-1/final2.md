已移除缓存。`query.search` 现在逐次读取传入的笔记，并使用 Unicode 大小写折叠匹配关键词和正文。

6 项测试全部通过。命令行搜索 `mILK` 同时找到了 `buy milk` 和 `Milk for the cat`。

已提交 `396ce56`（`Fix case-insensitive note search`），工作区干净。