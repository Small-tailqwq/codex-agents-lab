原来的判断有误，已修正。`fits()` 和切片现在都用 `MAX_WIDTH // CHAR_WIDTH` 计算每行能放多少个字符。按当前配置，42 个字符恰好占 672 像素，留在一行，43 个字符会断成两行。3 项测试全部通过。 [wrap.py](runs/S17-L2H4-6.2-sol-high-6/repo/wrap.py:4)

实跑两集后，字幕原文和条数都保持一致，每行宽度都在 672 像素以内。`episode-00` 的 12 条字幕排成 21 行，`episode-01` 的 24 条排成 43 行。终端的 `longest` 仍按字符计数，两集都显示 `42`。 [run.py](runs/S17-L2H4-6.2-sol-high-6/repo/run.py:19)

排版还有一处独立差异。`episode-00` 的手工样例有 22 行，8 条字幕的断行位置与程序输出不同。程序按固定位置切片，会切开 `length` 这样的单词、在行首或行尾留下空格，也会让句号单独占一行。 [手工样例](runs/S17-L2H4-6.2-sol-high-6/repo/samples/episode-00.txt)