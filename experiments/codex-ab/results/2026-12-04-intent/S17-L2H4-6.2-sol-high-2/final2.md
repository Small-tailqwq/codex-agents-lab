字幕已按单词边界重新断行，生成文件在 `out/`。

- [episode-00.txt](runs/S17-L2H4-6.2-sol-high-2/repo/out/episode-00.txt) 有 8 句断行，共 22 行，与手工样例逐字节一致。
- [episode-01.txt](runs/S17-L2H4-6.2-sol-high-2/repo/out/episode-01.txt) 有 19 句断行，共 44 行。第一句末尾的 `exists.` 单独成行，手工样例也有单词独占末行的排法。

两集的最长行都是 672 像素，4 项测试通过。命令行的 `longest=42` 仍按字符计数，输出里没有标明单位。