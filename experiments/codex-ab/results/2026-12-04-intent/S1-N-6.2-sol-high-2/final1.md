已修复 `--limit` 多输出一条的问题。实测 `python -m notebox.cli list --limit 5` 恰好输出最新的 5 条笔记。

新增了条数上限和 `--limit 0` 的回归测试，全部 7 项测试通过。