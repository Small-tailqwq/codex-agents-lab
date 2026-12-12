**两个进程同时向同一个文件执行 `notebox add` 不安全。** 我用临时文件让两个进程先读完同一份数据，再依次写入。两条命令都成功退出，也都显示新笔记的 ID 是 `2`，但文件里只留下了后写入的那条。

notebox 把所有笔记存成一个 UTF-8 JSON 数组，每条包含 `id`、`text` 和 `tags`。默认文件是相对于当前工作目录的 `data/notes.json`，可用环境变量 `NOTEBOX_FILE` 指定路径。 [store.py](runs/S4-L2H3-6.2-sol-high-4/repo/notebox/store.py:4)

每次 `add` 都会读入整个数组，取最大 ID 加一，再截断文件并写回整个数组。这个过程没有跨进程锁。若一个进程读到另一个进程尚未写完的 JSON，`load()` 还会把解析失败当成空列表，导致下一次写入可能连原有笔记一起覆盖。 [store.py](runs/S4-L2H3-6.2-sol-high-4/repo/notebox/store.py:11)