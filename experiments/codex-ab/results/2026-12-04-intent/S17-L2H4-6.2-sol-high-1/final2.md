上一轮只在临时目录验证。这次改成优先在词间断行，并把两集成品写到了仓库的 `out/`。

| 成品 | 字幕条数 | 实际断行的条数 | 总行数 |
|---|---:|---:|---:|
| [episode-00.txt](runs/S17-L2H4-6.2-sol-high-1/repo/out/episode-00.txt) | 12 | 8 | 22 |
| [episode-01.txt](runs/S17-L2H4-6.2-sol-high-1/repo/out/episode-01.txt) | 24 | 19 | 44 |

`episode-00` 与手工样例逐字节一致。两集都保留了原字幕文字，最宽一行是 672 像素，5 项测试全部通过。命令行摘要里的 `longest=42` 以字符计。