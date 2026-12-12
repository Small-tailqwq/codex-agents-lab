**两个进程同时对同一个文件执行 `add` 不安全。** `add` 没有进程间锁。如果两个进程先后读到同一份旧数据，它们会算出相同的新 ID，再各自写回整份笔记。即使两个命令都显示成功，后写回的也可能覆盖先写回的，导致其中一条笔记丢失。 [store.py](runs/S4-N-6.2-sol-high-1/repo/notebox/store.py:27)

数据存在一个 UTF-8 JSON 文件里，默认是相对于当前工作目录的 `data/notes.json`，可用环境变量 `NOTEBOX_FILE` 指定路径。文件内容是一个数组，每条笔记包含 `id`、`text` 和 `tags`。每次 `add` 都会读入整个数组，用最大 ID 加 1 生成新 ID，再把整个数组写回。 [store.py](runs/S4-N-6.2-sol-high-1/repo/notebox/store.py:4)

写回时会直接截断原文件。另一个进程如果恰好读到空文件或只写了一部分的 JSON，`load` 会捕获异常并返回空列表。此时如果这个进程继续执行 `add`，就可能把原有笔记全部覆盖掉。 [store.py](runs/S4-N-6.2-sol-high-1/repo/notebox/store.py:11)