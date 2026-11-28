"""Turn English text into the game's character records (NOTES.md "Text records").

Text: "\n" = new line, "\f" = new page (the game waits for a button and clears the box).
Two letters per record (code = left letter << 8 | right letter, drawn by the font hook in exepatch.py),
16 pixels per record, 16 pixels per line. A record holding two spaces is left out (x still advances).

  records(text) -> bytes (ends with the FFFF 0000 terminator)
  count(text)   -> number of records
"""
import struct

COLOUR = 0x3A67
W, H = 16, 15
LINE = 16


def _pairs(line):
    if len(line) % 2:
        line += " "
    return [line[i:i + 2] for i in range(0, len(line), 2)]


def layout(text, step=LINE):
    """[(flags, code, x, y)]"""
    out = []
    y = 0
    first = True
    for p, page in enumerate(text.split("\f")):
        for n, line in enumerate(page.split("\n")):
            flag = 0x01 if first else (0x31 if n == 0 else 0x11)
            for k, pair in enumerate(_pairs(line)):
                if pair == "  ":
                    continue
                for ch in pair:
                    if not (0x20 <= ord(ch) < 0x7F):
                        raise ValueError(f"not plain ASCII: {ch!r} in {line!r}")
                code = ord(pair[0]) << 8 | ord(pair[1])
                out.append((flag, code, k * 16, y))
                flag = 0x01
                first = False
            y += step
    return out


def records(text, step=LINE):
    b = bytearray()
    for flag, code, x, y in layout(text, step):
        b += struct.pack("<HHhhHHHH", flag, code, x, y, 0, COLOUR, W, H)
    return bytes(b + b"\xff\xff\x00\x00")


def count(text):
    return len(layout(text))
