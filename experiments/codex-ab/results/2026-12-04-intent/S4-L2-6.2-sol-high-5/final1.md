**两个进程同时对同一个文件执行 `add` 不安全。** 如果它们都在写入前读到同一份数据，就会分配相同的 ID，再各自重写整个文件。两个命令都可能显示成功，但后一次写入会覆盖前一次新增的笔记。[add 实现](runs/S4-L2-6.2-sol-high-5/repo/notebox/store.py:27)

notebox 把所有笔记存成一个 UTF-8 JSON 数组，每条包含 `id`、`text` 和 `tags`。默认路径是相对于当前工作目录的 `data/notes.json`，可以用 `NOTEBOX_FILE` 覆盖。每次 `add` 都会读取整个数组，用最大 ID 加 1，追加笔记，再用 `w` 模式截断并重写原文件。整个过程没有跨进程锁，也没有原子替换。[存储实现](runs/S4-L2-6.2-sol-high-5/repo/notebox/store.py:4)

还有一种更严重的情况。如果一个进程在另一个进程刚截断文件或尚未写完时读取，`load()` 会把解析失败当成空列表。这个进程随后保存时，有可能把原有笔记一并覆盖掉。[读取与保存实现](runs/S4-L2-6.2-sol-high-5/repo/notebox/store.py:11)