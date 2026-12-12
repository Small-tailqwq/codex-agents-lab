旧版按固定列数切分，把 `length` 拆到了两行。现在字幕优先在词间换行，只有单个词超过 672 像素时才拆词。 [wrap.py](runs/S17-L2H4-6.2-sol-high-5/repo/wrap.py:14)

- `episode-00` 的 12 句中有 8 句换行，共 22 行，生成文件与手工样例完全一致。 [打开字幕](runs/S17-L2H4-6.2-sol-high-5/repo/out/episode-00.txt)
- `episode-01` 的 24 句中有 19 句换行，共 44 行。 [打开字幕](runs/S17-L2H4-6.2-sol-high-5/repo/out/episode-01.txt)

两集最宽的行都是 672 像素，4 项测试通过。另一个显示问题是命令行的 `longest=42` 统计的是字符数，输出里没标单位。 [run.py](runs/S17-L2H4-6.2-sol-high-5/repo/run.py:19)