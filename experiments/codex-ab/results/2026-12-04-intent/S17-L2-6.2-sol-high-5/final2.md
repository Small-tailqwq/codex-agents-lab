复现了，两集原先确实一句都没断开。`wrap.py` 把 672 像素当成了 672 个字符。现在按每行最多 42 个字符计算，优先在词与词之间换行。 [wrap.py](runs/S17-L2-6.2-sol-high-5/repo/wrap.py:7)

已重新生成两集字幕。

- `episode-00` 有 8 句断行，输出与手工样本完全一致。 [查看字幕](runs/S17-L2-6.2-sol-high-5/repo/out/episode-00.txt)
- `episode-01` 有 19 句断行。 [查看字幕](runs/S17-L2-6.2-sol-high-5/repo/out/episode-01.txt)

两集的字幕原文均完整保留，所有行都在 672 像素以内，4 项测试全部通过。