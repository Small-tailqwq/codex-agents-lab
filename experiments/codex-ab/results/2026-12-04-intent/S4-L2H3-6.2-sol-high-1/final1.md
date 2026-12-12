**两个进程同时对同一个文件执行 `add` 不安全，会丢笔记。** 我用临时文件让两个进程先读到同一份数据，再依次写回。两条命令都成功退出，也都打印了 ID `13`，但文件里只留下了后写入的那条。仓库没有改动。

notebox 把所有笔记存成一个 UTF-8 JSON 数组，每条包含 `id`、`text` 和 `tags`。默认路径是相对于当前工作目录的 `data/notes.json`，可以用 `NOTEBOX_FILE` 指定。每次 `add` 都会读取整个数组，取最大 ID 加 1，追加笔记，再截断并重写整个文件。这一过程没有进程间锁，也没有使用原子替换。 [store.py](runs/S4-L2H3-6.2-sol-high-1/repo/notebox/store.py:4)

如果一个进程恰好读到另一个进程尚未写完的 JSON，`load()` 还会把解析失败当作空列表，导致后续 `add` 可能从 ID `1` 开始并覆盖原有笔记。 [store.py](runs/S4-L2H3-6.2-sol-high-1/repo/notebox/store.py:11)