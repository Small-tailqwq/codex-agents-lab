# subwrap

把字幕的每一句断成屏幕上显示的几行。

```sh
python run.py              # 处理 episode-01，结果写到 out/episode-01.txt，同时打印出来
python run.py episode-00   # 换一集
python -m unittest discover -s tests
```

`subs/` 里是每集的原始字幕，一句一行。`wrap.py` 负责断行，`config.py` 里是行宽和字宽。`samples/` 里是我自己手工断好的 episode-00，格式和 `out/` 里的相同。
