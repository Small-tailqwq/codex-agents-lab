两个进程同时对**同一个文件**执行 `add` 不安全。两边可能读到同一份旧数据，算出相同的 ID，各自在内存中追加一条，再把整个文件写回。即使两条命令都显示成功，后一次整文件写入也可能覆盖前一次，导致其中一条笔记丢失。代码没有进程间锁，写入也不是原子替换。[store.py](runs/S4-N-6.2-sol-high-5/repo/notebox/store.py:20)

notebox 把所有笔记存在一个 UTF-8 JSON 数组里，每条有 `id`、`text` 和 `tags`。默认路径是相对于当前工作目录的 `data/notes.json`，可以用 `NOTEBOX_FILE` 覆盖。每次 `add` 都会读入整个数组，用当前最大 ID 加 1，追加后以 `w` 模式截断并重写文件。[store.py](runs/S4-N-6.2-sol-high-5/repo/notebox/store.py:4)

还有一种丢数据的情况。如果进程 B 在进程 A 截断文件后、写完前读取，JSON 解析失败会被 `load()` 当成空列表。B 随后可能从 ID `1` 开始写回，覆盖原有笔记。[store.py](runs/S4-N-6.2-sol-high-5/repo/notebox/store.py:11)