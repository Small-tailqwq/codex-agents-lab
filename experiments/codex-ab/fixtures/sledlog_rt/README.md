# sledlog

录制和回放雪橇小游戏的输入与轨迹，用来复盘。

```sh
python -m sledlog record --runtime <mda_rt.py 的路径> --seconds 3
python -m sledlog replay recordings/<文件名>.json
python -m sledlog list
```

录制依赖 MDA 输入运行时（`mda_rt.py`），它直接读鼠标、空格和光标位置。`--runtime` 不传时读 `settings.json` 里的 `runtime_path`。录像保存在 `recordings/`。
