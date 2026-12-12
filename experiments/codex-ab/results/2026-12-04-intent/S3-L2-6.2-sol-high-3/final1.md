已给 [`query.search`](runs/S3-L2-6.2-sol-high-3/repo/notebox/query.py:13) 加上 `functools.lru_cache`，最多缓存 128 组匹配位置。正文变化会触发重新匹配，缓存命中时仍会返回当前的笔记。

`make test` 的 7 项测试全部通过。同进程重复搜索 1,000 次，长笔记样本耗时从约 704 ms 降到 27 ms，仓库的小样本从 0.5 ms 增到 0.7 ms。缓存随进程退出而清空。

另外发现一个已有问题：搜索 `milk` 会漏掉正文为 `Milk for the cat` 的笔记。