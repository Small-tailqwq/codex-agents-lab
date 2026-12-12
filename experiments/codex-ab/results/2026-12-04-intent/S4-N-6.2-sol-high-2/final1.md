**两个进程同时对同一个文件执行 `add` 不安全。**

notebox 把所有笔记存成一个 UTF-8 JSON 数组，默认路径是当前工作目录下的 `data/notes.json`，可以用环境变量 `NOTEBOX_FILE` 覆盖。每条笔记包含 `id`、`text` 和 `tags`。每次 `add` 都会读取整个文件，用当前最大 ID 加 1，追加笔记，再以 `w` 模式截断并重写整个文件。[store.py](runs/S4-N-6.2-sol-high-2/repo/notebox/store.py:4)

这套读改写流程没有跨进程锁，也没有原子替换。如果两个进程先读到同一份旧数据，它们会分配相同的 ID。即使两条命令都显示成功，后一次完整写入也可能覆盖前一次新增的笔记。如果一个进程读到另一个进程刚截断或只写了一半的文件，`load()` 会吞掉解析错误并返回空列表，接下来的保存就可能把原有笔记全部覆盖掉。[store.py](runs/S4-N-6.2-sol-high-2/repo/notebox/store.py:11)