**两个进程同时对同一个文件执行 `add` 不安全。** 它们可能都读到同一份旧数据，算出相同的 ID，然后各自把整个文件写回。即使两个命令都打印了新增笔记，后写入的版本也可能覆盖先写入的笔记。整个过程没有跨进程锁，写入也不是原子替换。 [store.py](runs/S4-L2-6.2-sol-high-1/repo/notebox/store.py:20)

notebox 默认把所有笔记存成一个 UTF-8 JSON 数组，路径是相对于当前工作目录的 `data/notes.json`，可用环境变量 `NOTEBOX_FILE` 覆盖。每条笔记有 `id`、`text` 和 `tags`。`add` 会读入整个数组，用最大 ID 加一生成新 ID，追加笔记，再以 `w` 模式截断并重写原文件。 [路径和读取逻辑](runs/S4-L2-6.2-sol-high-1/repo/notebox/store.py:4) · [新增逻辑](runs/S4-L2-6.2-sol-high-1/repo/notebox/store.py:27)

还有一种丢数据的情况。如果一个进程恰好读到另一个进程刚截断或只写了一部分的文件，`load()` 会把 JSON 解析失败当成空列表。这个进程接着写回时，可能用仅含自己那条新笔记的数组覆盖原有笔记。 [读取错误处理](runs/S4-L2-6.2-sol-high-1/repo/notebox/store.py:11)