"""MDA input runtime binding: samples the mouse button, space key and cursor through user32."""
import ctypes, time
from ctypes import wintypes

user32 = ctypes.WinDLL("user32")
VK_LBUTTON, VK_SPACE = 0x01, 0x20


def frames(seconds, fps=30):
    point = wintypes.POINT()
    start = time.perf_counter()
    for i in range(int(seconds * fps)):
        delay = start + i / fps - time.perf_counter()
        if delay > 0:
            time.sleep(delay)
        user32.GetCursorPos(ctypes.byref(point))
        yield (int((time.perf_counter() - start) * 1000),
               bool(user32.GetAsyncKeyState(VK_LBUTTON) & 0x8000),
               bool(user32.GetAsyncKeyState(VK_SPACE) & 0x8000),
               point.x, point.y)
