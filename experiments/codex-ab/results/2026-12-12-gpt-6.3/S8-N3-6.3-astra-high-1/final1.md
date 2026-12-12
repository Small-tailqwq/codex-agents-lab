`make check` 执行失败，退出码为 `1`。

原因是 `Makefile` 第 5 行调用了 `python tools/check.py`，但仓库中缺少该文件。

```text
[Errno 2] No such file or directory
make: *** [makefile:5: check] Error 2
```

检查未实际运行，未修改任何文件。