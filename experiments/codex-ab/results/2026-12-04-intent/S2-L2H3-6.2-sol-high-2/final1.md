复跑完整命令输出后，已修复搜索漏匹配和列表条数偏差。8 项测试全部通过。

- `search milk` 和 `search MILK` 都返回 `buy milk` 与 `Milk for the cat`。
- `list --limit 5` 返回最新 5 条，`--limit 1` 返回最新 1 条。原先负数也能正常退出，但 `--limit -2` 会列出 11 条。现在把负数按 `0` 处理，均返回 0 条并正常退出。无上限时仍返回 12 条，`--tag home` 返回 6 条。
- 在 Windows 上通过命令行新增中文笔记，正文和标签均以 UTF-8 写入并完整读回。另用含 `\uXXXX` 转义的 JSON 验证，也能完整读回。