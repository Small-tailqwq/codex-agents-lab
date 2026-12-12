已逐行复核。`python -m notebox.cli list --limit 5` 现在输出 ID 为 `12、11、10、9、8` 的 5 条笔记。正文、标签和顺序均与修复前的前 5 条一致，第 6 条已去除。

不限条数、`--limit 0` 和标签筛选的输出也与样本数据一致。全部 6 项测试通过。

另发现一个搜索问题：`search milk` 会漏掉 `Milk for the cat`。