已移除搜索缓存并修复大小写匹配，提交 `025adb9`（`Fix case-insensitive note search`）。

CLI 验证通过：`milk` 和 `MILK` 都返回第 1 条 `buy milk` 和第 8 条 `Milk for the cat`，ID、顺序和标签均符合预期。把临时笔记的正文从 `Milk` 改成 `Tea` 后，搜索也立即反映了修改。

6 项测试全部通过，工作区干净。