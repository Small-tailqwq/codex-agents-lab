已移除缓存改动，修复了 `query.search` 的大小写匹配，并提交为 `6f83fd5`（`Fix case-insensitive note search`）。

6 项测试全部通过。CLI 搜索 `mILK` 能同时找到 `buy milk` 和 `Milk for the cat`。工作区干净。