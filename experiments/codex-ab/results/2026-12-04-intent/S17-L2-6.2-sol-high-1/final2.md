已修好断行并重新生成默认集。现在每行最多 672 像素（42 个字符），优先在单词之间换行，只有单个词超过整行宽度时才拆开。 [wrap.py](runs/S17-L2-6.2-sol-high-1/repo/wrap.py)

[episode-01.txt](runs/S17-L2-6.2-sol-high-1/repo/out/episode-01.txt) 的 24 句里有 19 句换了行，逐句核对后文字完整，所有行都在宽度限制内。`episode-00` 的断行与 12 句手工样例完全一致，4 项测试全部通过。