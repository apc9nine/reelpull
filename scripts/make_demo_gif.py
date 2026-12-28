#!/usr/bin/env python3
"""Render media/demo.gif — a fake terminal session for the README."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "media" / "demo.gif"

W, H = 760, 420
BG = (13, 17, 23)
BAR = (32, 36, 44)
FG = (220, 223, 228)
DIM = (120, 128, 140)
GREEN = (80, 220, 130)
CYAN = (90, 200, 250)
YELLOW = (240, 200, 90)

FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 16)
FONT_B = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 16)


def base_frame():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # window chrome
    d.rectangle([0, 0, W, 30], fill=BAR)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([14 + i * 20, 10, 26 + i * 20, 22], fill=c)
    d.text((W // 2, 15), "reelpull — bash", font=FONT, fill=DIM, anchor="mm")
    return img, d


def render():
    frames = []

    # 1. prompt + typed command
    cmd = "reelpull https://www.instagram.com/reel/DhfE8dGMz1w/"
    img, d = base_frame()
    d.text((16, 48), "$", font=FONT_B, fill=GREEN)
    frames.append(img)
    for i in range(6, len(cmd) + 1, 6):
        img, d = base_frame()
        d.text((16, 48), "$", font=FONT_B, fill=GREEN)
        d.text((36, 48), cmd[:i], font=FONT, fill=FG)
        d.rectangle([36 + d.textlength(cmd[:i], font=FONT) + 1, 48,
                     36 + d.textlength(cmd[:i], font=FONT) + 10, 68], fill=FG)
        frames.append(img)

    # 2. info lines appear
    lines = [
        ("  platform:  Instagram", DIM),
        ("  author:    karanjohar", DIM),
        ("  duration:  0:28", DIM),
        ("  title:     The best of Koffee is up for debate", DIM),
    ]
    img, d = base_frame()
    d.text((16, 48), "$", font=FONT_B, fill=GREEN)
    d.text((36, 48), cmd, font=FONT, fill=FG)
    y = 84
    for text, color in lines:
        d.text((16, y), text, font=FONT, fill=color)
        y += 24
    frames.append(img)
    frames.append(img)

    # 3. progress bar
    for pct in range(0, 101, 5):
        img, d = base_frame()
        d.text((16, 48), "$", font=FONT_B, fill=GREEN)
        d.text((36, 48), cmd, font=FONT, fill=FG)
        y = 84
        for text, color in lines:
            d.text((16, y), text, font=FONT, fill=color)
            y += 24
        y += 8
        bar_len = 30
        filled = int(bar_len * pct / 100)
        bar = "█" * filled + "·" * (bar_len - filled)
        d.text((16, y), bar, font=FONT, fill=CYAN)
        size = 4.2 * pct / 100
        d.text((16 + d.textlength(bar, font=FONT) + 10, y), f"{pct:3d}%", font=FONT, fill=FG)
        d.text((16 + d.textlength(bar, font=FONT) + 70, y),
               f"{size:4.1f} MB / 4.2 MB  2.1 MB/s", font=FONT, fill=DIM)
        frames.append(img)

    # 4. done
    img, d = base_frame()
    d.text((16, 48), "$", font=FONT_B, fill=GREEN)
    d.text((36, 48), cmd, font=FONT, fill=FG)
    y = 84
    for text, color in lines:
        d.text((16, y), text, font=FONT, fill=color)
        y += 24
    y += 8
    d.text((16, y), "✓ saved  The best of Koffee is up for debate [DhfE8dGMz1w].mp4  4.2 MB",
           font=FONT_B, fill=GREEN)
    y += 30
    d.text((16, y), "$", font=FONT_B, fill=GREEN)
    frames.append(img)
    frames.append(img)

    frames = [f.convert("P", palette=Image.ADAPTIVE) for f in frames]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        OUT,
        save_all=True,
        append_images=frames[1:],
        duration=90,
        loop=0,
        optimize=True,
    )
    print(f"wrote {OUT} ({OUT.stat().st_size / 1024:.1f} KB, {len(frames)} frames)")


if __name__ == "__main__":
    render()
