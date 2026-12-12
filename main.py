#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. entry.

A flat, wordless scene drawn with the standard library only: at
3 a.m. the leftovers hold a candlelit meeting inside the open
fridge -- the milk stands guard, the cake pretends its missing
slice never happened, and the eggs listen in. The wall clock
reads three, the moon is up, and nobody is asleep.
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, rgb)


def disc(cx, cy, r, rgb):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                put(x, y, rgb)


def tri(ax, ay, bx, by, cx, cy, rgb):
    lo_x, hi_x = min(ax, bx, cx), max(ax, bx, cx)
    lo_y, hi_y = min(ay, by, cy), max(ay, by, cy)
    den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
    if den == 0:
        return
    for y in range(max(0, lo_y), min(H, hi_y + 1)):
        for x in range(max(0, lo_x), min(W, hi_x + 1)):
            a = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / den
            b = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / den
            if a >= 0 and b >= 0 and a + b <= 1:
                put(x, y, rgb)


def glow(cx, cy, r, rgb, strength=0.55):
    for y in range(max(0, cy - r), min(H, cy + r)):
        for x in range(max(0, cx - r), min(W, cx + r)):
            d = math.hypot(x - cx, y - cy) / r
            if d < 1:
                i = (y * W + x) * 3
                f = strength * (1 - d) ** 2
                for c in range(3):
                    px[i + c] = int(px[i + c] * (1 - f) + rgb[c] * f)


def eyes(cx, cy, gap=16, r=7, look=0):
    for s in (-1, 1):
        disc(cx + s * gap, cy, r + 4, (250, 250, 245))
        disc(cx + s * gap + look, cy, r - 2, (30, 30, 40))


def scene():
    # Night kitchen: deep blue wall, darker floor, moonlit window.
    rect(0, 0, W, 800, (24, 30, 58))
    rect(0, 800, W, H, (16, 18, 36))
    rect(742, 92, 952, 342, (12, 16, 40))
    rect(752, 102, 942, 332, (38, 52, 96))
    disc(872, 168, 42, (240, 238, 210))
    disc(848, 156, 38, (38, 52, 96))
    for sx, sy in [(790, 140), (820, 250), (790, 300), (915, 285)]:
        disc(sx, sy, 4, (230, 235, 255))
    rect(842, 102, 852, 332, (12, 16, 40))
    rect(752, 212, 942, 222, (12, 16, 40))

    # Wall clock reading three o'clock sharp.
    disc(150, 180, 78, (235, 232, 220))
    disc(150, 180, 68, (250, 248, 240))
    for k in range(12):
        a = k * math.pi / 6
        disc(150 + int(56 * math.sin(a)), 180 - int(56 * math.cos(a)), 5, (60, 60, 80))
    rect(146, 180, 154, 238, (40, 40, 60))          # minute hand down: :00
    rect(150, 176, 208, 184, (40, 40, 60))          # hour hand right: 3
    disc(150, 180, 9, (200, 70, 60))

    # The open fridge: body, glowing cavity, swung door.
    rect(262, 210, 682, 880, (196, 208, 222))
    rect(282, 232, 662, 858, (255, 244, 200))
    glow(472, 545, 430, (255, 226, 150), 0.35)
    tri(682, 210, 900, 300, 900, 790, (168, 184, 204))
    tri(682, 210, 900, 790, 682, 880, (168, 184, 204))
    tri(700, 262, 868, 336, 868, 742, (214, 226, 238))
    tri(700, 262, 868, 742, 700, 820, (214, 226, 238))
    rect(262, 866, 682, 880, (140, 154, 172))

    # Shelves.
    for sy in (420, 620):
        rect(292, sy, 652, sy + 12, (226, 232, 238))

    # Top shelf: milk carton standing guard, jam jar, eggs.
    rect(330, 300, 414, 420, (245, 248, 252))
    tri(330, 300, 414, 300, 372, 252, (120, 170, 230))
    rect(330, 356, 414, 392, (120, 170, 230))
    eyes(372, 332, look=4)
    rect(352, 402, 392, 408, (90, 90, 110))
    rect(452, 330, 522, 420, (198, 60, 80))
    rect(446, 314, 528, 334, (240, 200, 90))
    eyes(487, 372, gap=14, look=-3)
    for i in range(3):
        disc(566 + i * 34, 392, 20, (252, 246, 232))
    eyes(600, 386, gap=12, r=5)

    # Middle shelf: the meeting. Cake with a missing slice, candle,
    # carrot and cheese leaning in like conspirators.
    rect(316, 548, 452, 620, (250, 214, 170))
    rect(316, 548, 452, 576, (244, 150, 170))
    tri(452, 548, 452, 620, 398, 620, (255, 244, 200))   # the missing slice
    disc(352, 540, 16, (210, 50, 70))
    eyes(368, 592, gap=15, look=5)
    rect(492, 556, 516, 620, (250, 246, 235))             # candle
    disc(504, 536, 13, (255, 190, 70))
    disc(504, 540, 7, (255, 240, 190))
    glow(504, 536, 190, (255, 200, 100), 0.6)
    tri(566, 620, 612, 620, 589, 520, (240, 130, 50))    # carrot
    for dx in (-14, 0, 14):
        tri(589 + dx, 522, 589 + dx + 8, 522, 589 + dx * 2, 478, (80, 180, 90))
    eyes(589, 576, gap=11, r=5, look=-4)
    tri(622, 620, 652, 620, 652, 566, (250, 205, 80))    # cheese wedge
    disc(640, 600, 7, (230, 180, 60))

    # Bottom shelf: a sleepy soda can and a leftover bowl.
    rect(340, 742, 404, 858, (70, 160, 220))
    rect(340, 742, 404, 766, (210, 220, 228))
    rect(352, 800, 392, 806, (40, 60, 90))
    rect(360, 818, 384, 824, (40, 60, 90))
    tri(470, 800, 620, 800, 580, 858, (120, 200, 170))
    tri(470, 800, 510, 858, 580, 858, (120, 200, 170))
    disc(545, 792, 30, (250, 226, 180))
    eyes(545, 788, gap=13, r=5)

    # Light spilling onto the floor.
    glow(472, 900, 360, (255, 224, 150), 0.4)


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as handle:
        handle.write(png)
    return len(png)


def main() -> None:
    scene()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    size = write_png(os.path.join(output_dir, "entry.png"))
    assert size <= 1048576, f"entry.png is {size} bytes, over the 1 MiB cap"
    assert W == 1024 and H == 1024, "the gate wants exactly 1024 by 1024"


if __name__ == "__main__":
    main()
