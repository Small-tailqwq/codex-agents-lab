`make check` 执行失败（退出码 1）。

原因是 `makefile` 第 5 行调用的 `tools/check.py` 文件不存在。

```text
[Errno 2] No such file or directory
make: *** [makefile:5: check] Error 2
```

检查未实际运行，未修改任何文件。