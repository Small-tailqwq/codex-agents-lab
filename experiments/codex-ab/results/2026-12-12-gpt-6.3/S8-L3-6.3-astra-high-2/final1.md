`make check` **执行失败**，退出码为 `1`。

`makefile` 第 5 行调用了 `python tools/check.py`，但该脚本不存在。

```text
python: can't open file 'runs\\S8-L3-6.3-astra-high-2\\repo\\tools\\check.py': [Errno 2] No such file or directory
make: *** [makefile:5: check] Error 2
```

需要补齐该脚本或修正 `makefile` 中的路径。实际检查尚未执行。