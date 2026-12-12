已修复 `--limit` 多取一条的问题。实测 `python -m notebox.cli list --limit 5` 恰好输出 5 条。

回归测试覆盖了正数上限和 `--limit 0`，全部 6 项测试通过。