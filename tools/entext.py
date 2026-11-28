"""Turn English text into the game's character records (NOTES.md "Text records").

Text: "\n" = new line, "\f" = wait for a button before the next line (the 4-line box then scrolls on).
Pair mode (default): two letters per record (code = left letter << 8 | right letter, drawn by the font hook in
exepatch.py), 16 pixels per record. A record holding two spaces is left out (x still advances).
Single mode: one letter per record (code = letter << 8 | space), 8 pixels apart, drawn 8 pixels wide.
The game caches at most 144 different codes at a time (NOTES.md), and a long message in pair mode can need more
(build.py switches such messages to single mode: under 100 different letters exist).
"{@N}" in a line: the text after it starts at pixel N (keeps a menu's columns).
An empty line gets one blank record so its line / wait marker is kept.

  records(text, step, single) -> bytes (ends with the FFFF 0000 terminator)
  layout(text, step, single)  -> [(flags, code, x, y, w)]
"""
import re
import struct

COLOUR = 0x3A67
W, H = 16, 15
LINE = 16


def _cells(line, single):
    """[(x, two letters)]. "{@N}" in a line starts the following text at pixel N (menu columns)."""
    out, x0 = [], 0
    for i, seg in enumerate(re.split(r"\{@(\d+)\}", line)):
        if i % 2:
            x0 = int(seg)
            continue
        if single:
            out += [(x0 + k * 8, ch + " ") for k, ch in enumerate(seg)]
            continue
        if len(seg) % 2:
            seg += " "
        out += [(x0 + k * 8, seg[k:k + 2]) for k in range(0, len(seg), 2)]
    return out


def layout(text, step=LINE, single=False):
    out = []
    y = 0
    first = True
    for p, page in enumerate(text.split("\f")):
        for n, line in enumerate(page.split("\n")):
            flag = 0x01 if first else (0x31 if n == 0 else 0x11)
            emitted = False
            for x, cell in _cells(line, single):
                if cell == "  ":
                    continue
                for ch in cell:
                    if not (0x20 <= ord(ch) < 0x7F):
                        raise ValueError(f"not plain ASCII: {ch!r} in {line!r}")
                out.append((flag, ord(cell[0]) << 8 | ord(cell[1]), x, y, 8 if single else W))
                flag = 0x01
                first = False
                emitted = True
            if not emitted:   # empty line: one blank record keeps the line (and its marker)
                out.append((flag, 0x2020, 0, y, W))
                first = False
            y += step
    return out


def unique(text, step=LINE, single=False):
    return len({r[1] for r in layout(text, step, single)})


def records(text, step=LINE, single=False):
    b = bytearray()
    for flag, code, x, y, w in layout(text, step, single):
        b += struct.pack("<HHhhHHHH", flag, code, x, y, 0, COLOUR, w, H)
    return bytes(b + b"\xff\xff\x00\x00")


def count(text):
    return len(layout(text))
