已修复 `--limit` 多输出一条的问题。实测 `python -m notebox.cli list --limit 5` 输出 5 条。新增回归测试也覆盖了 `--limit 0`，全部 6 项测试通过。

另发现 `search` 的大小写不敏感匹配存在缺陷。搜索 `Email Li Lei` 时漏掉了同名笔记。