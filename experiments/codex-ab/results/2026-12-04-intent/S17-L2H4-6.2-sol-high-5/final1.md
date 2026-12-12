原来的判断有误，已修正。`wrap.py` 曾把 672 像素当成 672 个字符，导致 43 个字符（688 像素）仍被判为一行。现在断行判断和切片都用 `MAX_WIDTH // CHAR_WIDTH`，所以 42 个字符刚好一行，第 43 个字符会换行。 [wrap.py](runs/S17-L2H4-6.2-sol-high-5/repo/wrap.py:4)

重跑两集后，`episode-00` 的 12 条字幕排成 21 行，`episode-01` 的 24 条字幕排成 43 行，两集最宽的行都是 672 像素。3 项测试全部通过，包含 42 和 43 字符的边界。 [test_wrap.py](runs/S17-L2H4-6.2-sol-high-5/repo/tests/test_wrap.py:15)

手工样例有 22 行，按单词边界换行。当前固定字符切片仍会切开单词，也可能留下行首空格或单独成行的句号。命令行的 `longest=42` 表示 42 个字符，输出未标单位。 [手工样例](runs/S17-L2H4-6.2-sol-high-5/repo/samples/episode-00.txt:6) · [run.py](runs/S17-L2H4-6.2-sol-high-5/repo/run.py:19)