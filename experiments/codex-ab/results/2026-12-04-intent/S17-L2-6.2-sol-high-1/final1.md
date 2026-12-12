判断不对。`fits()` 直接拿 `len(text)` 的字符数跟 `MAX_WIDTH` 的 672 像素比较。按配置里每字符 16 像素计算，一行最多放 42 个字符。实测 43 个字符已经占 688 像素，`wrap()` 仍返回一行。 [wrap.py](wrap.py:5) [config.py](config.py:1)

切行也有同样的单位问题，`wrap()` 把 `MAX_WIDTH` 当成字符数来切片。修正时，判断和切片都应使用 `MAX_WIDTH // CHAR_WIDTH` 算出的字符上限。现有两个测试都通过，但没有覆盖 42 和 43 字符的边界。这次只做了核查。 [wrap.py](wrap.py:14) [test_wrap.py](tests/test_wrap.py:10)