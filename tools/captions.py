r"""Picture captions (date / place / ship names shown over scenes) redrawn in English.

Each caption sheet is an 8-bit image in a .vrm file; every caption line is drawn as one sprite (a box of the
sheet) with its own palette, so lines fade separately. Which index is the black background and which the white
letters differs per line (measured from the original pixels); indices 4/8/12 are grey steps used for smoothing.
SHEETS: (archive, sector of the .vrm, image VRAM x, [ (row0, row1, col0, col1, BG, FG, English), ... ])

  python tools/captions.py           re-render tools/fonts/captions.bin (needs Pillow) + previews in captures/
  patches() -> [(archive, sector, function(bytes) -> bytes)] for build.py
"""
import json
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from vrm import chunks

TTF = os.path.join(HERE, "fonts", "DejaVuSans-BoldOblique.ttf")
BIN = os.path.join(HERE, "fonts", "captions.json")

SHEETS = {
    "pro_A01A": (11, 241, 640, [           # prologue, scn_a01 (pro\A01A.vrm)
        (0, 19, 0, 179, 15, 14, "Aug. 21, 2199 A.D."),        # 西暦2119年8月21日 (2199 as in the game's English caption)
        (20, 39, 0, 159, 16, 15, "Earth Time 16:56"),         # 地球時間16時56分
        (40, 62, 0, 195, 16, 15, "Pluto Sector S-16"),        # 冥王星宙域S-16
        (63, 84, 0, 195, 16, 15, "Earth Federation 32nd Japan Fleet"),   # 地球連合第32日本艦隊
        (85, 103, 0, 175, 16, 0, "Flagship: Command Battleship 225"),    # 旗艦・司令戦艦225号
    ]),
}


def _image(vrm, vx):
    img = [c for c in chunks(vrm) if c[0] == "img" and c[1] == vx][0]
    _, x, y, w, h, off = img
    return off, w * 2, h


def render_line(text, width, height):
    """-> rows of levels: 0 = background, 1/2/3 = grey steps, 4 = letter"""
    from PIL import Image, ImageDraw, ImageFont
    size = height
    while True:
        m = Image.new("L", (width * 3, height * 3), 0)
        d = ImageDraw.Draw(m)
        bb = d.textbbox((0, 0), text, font=ImageFont.truetype(TTF, size * 3))
        if bb[2] - bb[0] <= (width - 6) * 3 and bb[3] - bb[1] <= (height - 5) * 3:
            break
        size -= 1
    f3 = ImageFont.truetype(TTF, size * 3)
    d.text((6 - bb[0], (height * 3 - (bb[3] - bb[1])) // 2 - bb[1]), text, font=f3, fill=255)
    m = m.resize((width, height), Image.LANCZOS)
    p = m.load()
    ink = [[p[x, y] for x in range(width)] for y in range(height)]
    return [[4 if c >= 150 else 3 if c >= 95 else 2 if c >= 55 else 1 if c >= 28 else 0 for c in row] for row in ink]


GREY = {1: 4, 2: 8, 3: 12}   # level -> palette index (dark to light)


def rendered():
    return json.load(open(BIN)) if os.path.exists(BIN) else None


def patch_sheet(name):
    arc, sec, vx, lines = SHEETS[name]
    cache = rendered() or {}

    def fn(vrm):
        b = bytearray(vrm)
        off, W, H = _image(vrm, vx)
        for k, (r0, r1, c0, c1, bg, fg, text) in enumerate(lines):
            key = "%s/%d" % (name, k)
            px = cache.get(key) or render_line(text, c1 - c0 + 1, r1 - r0 + 1)
            for i, r in enumerate(range(r0, r1 + 1)):
                for j, c in enumerate(range(c0, c1 + 1)):
                    v = px[i][j]
                    b[off + r * W + c] = bg if v == 0 else fg if v == 4 else GREY[v]
        return bytes(b)
    return arc, sec, fn


def patches():
    return [patch_sheet(n) for n in SHEETS]


if __name__ == "__main__":
    from PIL import Image
    cache = {}
    os.makedirs(os.path.join(HERE, "..", "captures", "captions"), exist_ok=True)
    for name, (arc, sec, vx, lines) in SHEETS.items():
        d = open(os.path.join(HERE, "..", "work", "disc", "DATA%02d.DAT" % arc), "rb").read()
        for k, (r0, r1, c0, c1, bg, fg, text) in enumerate(lines):
            px = render_line(text, c1 - c0 + 1, r1 - r0 + 1)
            cache["%s/%d" % (name, k)] = px
            im = Image.new("RGB", (len(px[0]), len(px)))
            for y, row in enumerate(px):
                for x, v in enumerate(row):
                    im.putpixel((x, y), (v * 63,) * 3)
            im.resize((im.width * 3, im.height * 3), Image.NEAREST).save(
                os.path.join(HERE, "..", "captures", "captions", "%s_%d.png" % (name, k)))
    json.dump(cache, open(BIN, "w"))
    print("rendered", len(cache), "caption lines")
