r"""English subtitle for the title logo: "The Faraway Planet Iscandar" replaces 遥かなる星イスカンダル.

The title draws it as six 4-row slices from a 120x24 area of an 8-bit texture: menu\TAITORU.vrm (DATA00,
image chunk at VRAM (2,260), rows 224-247, palette 302; tinted purple when drawn).
  render() -> 120*24 palette indices (0 = transparent, FILL = letters, EDGE = outline)
  python tools/titlelogo.py captures/x.png    preview (x4)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TTF = os.path.join(HERE, "fonts", "DejaVuSans-BoldOblique.ttf")
W, H, ROW0 = 120, 24, 224
FILL, EDGE = 1, 27
LINES = [("The Faraway Planet", 9, 0), ("ISCANDAR", 12, 10)]   # text, font size, top row


def render():
    from PIL import Image, ImageDraw, ImageFont
    mask = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(mask)
    for text, size, top in LINES:
        f = ImageFont.truetype(TTF, size)
        while d.textlength(text, font=f) > W - 4 and size > 6:
            size -= 1
            f = ImageFont.truetype(TTF, size)
        tw = d.textlength(text, font=f)
        bbox = d.textbbox((0, 0), text, font=f)
        d.text(((W - tw) / 2, top - bbox[1] + 1), text, font=f, fill=255)
    m = mask.load()
    inside = [[m[x, y] >= 110 for x in range(W)] for y in range(H)]
    out = bytearray(W * H)
    for y in range(H):
        for x in range(W):
            if inside[y][x]:
                out[y * W + x] = FILL
            elif any(0 <= x + dx < W and 0 <= y + dy < H and inside[y + dy][x + dx]
                     for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                out[y * W + x] = EDGE
    return bytes(out)


BIN = os.path.join(HERE, "fonts", "titlelogo.bin")   # cached render (tools run with python -I have no Pillow)


def pixels():
    return open(BIN, "rb").read() if os.path.exists(BIN) else render()


def patch(vrm):
    """vrm: bytes of TAITORU.vrm -> patched bytes"""
    import struct
    import sys
    sys.path.insert(0, HERE)
    from vrm import chunks
    img = [c for c in chunks(vrm) if c[0] == "img" and c[1] == 2 and c[2] == 260][0]
    _, x, y, w, h, off = img
    stride = w * 2
    assert stride == W
    b = bytearray(vrm)
    px = pixels()
    for r in range(H):
        o = off + (ROW0 + r) * stride
        b[o:o + W] = px[r * W:(r + 1) * W]
    return bytes(b)


if __name__ == "__main__":
    import sys
    from PIL import Image
    px = render()
    open(BIN, "wb").write(px)
    im = Image.new("RGB", (W, H))
    col = {0: (20, 10, 40), FILL: (230, 200, 255), EDGE: (90, 40, 140)}
    for i, v in enumerate(px):
        im.putpixel((i % W, i // W), col[v])
    im.resize((W * 4, H * 4), Image.NEAREST).save(sys.argv[1])
