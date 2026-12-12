**两个进程同时对同一个文件执行 `add` 不安全。**

notebox 把所有笔记存在一个 UTF-8 JSON 数组里，每条包含 `id`、`text` 和 `tags`。默认路径是相对于当前工作目录的 `data/notes.json`，可以用环境变量 `NOTEBOX_FILE` 指定其他路径。 [store.py](runs/S4-N-6.2-sol-high-4/repo/notebox/store.py:4)

每次 `add` 都会读入整个文件，用「当前最大 ID + 1」生成新 ID，把笔记追加到内存里的数组，再用 `"w"` 模式截断并重写原文件。整个过程没有锁，也没有原子替换。两个进程如果读到同一份旧数据，就会分配相同的 ID。即使两次命令都报告成功，后一次写入也可能覆盖前一次新增的笔记。 [store.py](runs/S4-N-6.2-sol-high-4/repo/notebox/store.py:20)

如果一个进程恰好在另一个进程截断文件后、写完之前读取，`load()` 会把 JSON 解析失败当成空列表。这个进程接着保存时，还可能用仅含新笔记的数组覆盖原有笔记。 [store.py](runs/S4-N-6.2-sol-high-4/repo/notebox/store.py:11)