判断错了。配置是每行最多 672 像素、每字符 16 像素，所以一行最多放 42 个字符。实测 42 个字符刚好放下，但 43 个字符已经有 688 像素，`fits()` 仍返回 `True`，整句留在一行。它直接拿 `len(text)` 和 672 比较。 [config.py](runs/S17-L2-6.2-sol-high-4/repo/config.py:1) [wrap.py](runs/S17-L2-6.2-sol-high-4/repo/wrap.py:5)

`wrap()` 的切片步长也用了 672。按当前固定字宽，判断应改成 `len(text) * CHAR_WIDTH <= MAX_WIDTH`，切片则应使用 `MAX_WIDTH // CHAR_WIDTH`。 [wrap.py](runs/S17-L2-6.2-sol-high-4/repo/wrap.py:10)

现有两个测试都通过，但没覆盖宽度边界。用仓库字幕实测，第 00 集有 8/12 句超宽，第 01 集有 19/24 句超宽。 [test_wrap.py](runs/S17-L2-6.2-sol-high-4/repo/tests/test_wrap.py:10)