**两个进程同时对同一个文件执行 `add` 不安全，可能丢笔记。**

notebox 把所有笔记存成一个 UTF-8 JSON 数组，每条包含 `id`、`text` 和 `tags`。默认路径是当前工作目录下的 `data/notes.json`，可用 `NOTEBOX_FILE` 指定其他路径。每次 `add` 都会读入整个数组，用最大 ID 加 1（空数组从 1 开始），在内存里追加笔记，再用 `w` 模式截断并重写整个文件。[store.py](runs/S4-L2-6.2-sol-high-3/repo/notebox/store.py:4)

整个过程没有跨进程锁，写入也不是原子的。如果两个进程都在写入前读到同一份数据，就会分配相同的 ID。两条命令都可能显示成功，但后一次完整写入可能覆盖前一次新增的笔记。如果一个进程恰好在文件被截断、还没写完时读取，`load()` 会把 JSON 解析失败当成空列表，随后写回时可能把原有笔记一并覆盖。[store.py](runs/S4-L2-6.2-sol-high-3/repo/notebox/store.py:11)