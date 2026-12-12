已修正多取一条的切片逻辑。实测 `python -m notebox.cli list --limit 5` 恰好输出 5 条笔记。

新增了条数上限和 `--limit 0` 的回归测试，全部 7 项测试通过。