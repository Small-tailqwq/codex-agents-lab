已重新生成工作区里的两集字幕。上一轮在临时目录验证，工作区里没有输出文件。这次核对了实际写入 `out/` 的内容，27 条超宽字幕都已在词边界换行，两集的最长行都是 672 像素。

- [episode-00](runs/S17-L2H4-6.2-sol-high-3/repo/out/episode-00.txt) 有 8 条字幕换行，共 22 行，文件与手工样本逐字节一致。
- [episode-01](runs/S17-L2H4-6.2-sol-high-3/repo/out/episode-01.txt) 有 19 条字幕换行，共 44 行。开头的 `registered` 完整地放在第二行。

4 项测试全部通过。另一个问题在终端统计里，`longest=42` 显示的是字符数，标签没有注明单位。[run.py](runs/S17-L2H4-6.2-sol-high-3/repo/run.py:19)