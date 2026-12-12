**不对。** `MAX_WIDTH` 是 672 像素，每个字符按 16 像素计算，所以一行最多放 42 个字符。`fits()` 直接比较 `len(text) <= MAX_WIDTH`，实测 43 个字符已占 688 像素，仍被判定为能放在一行。真正触发断行后，切片也把 672 当作字符数，第一行仍会超宽。[config.py](runs/S17-L2-6.2-sol-high-2/repo/config.py:1) · [wrap.py](runs/S17-L2-6.2-sol-high-2/repo/wrap.py:5)

按当前固定字宽，判断和切片都应使用 `MAX_WIDTH // CHAR_WIDTH`。我核对了两集字幕，27 条超宽字幕全部漏断。现有两个测试都通过，但没覆盖宽度边界。此次只做了核查，未改代码。