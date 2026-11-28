"""Find the game's text messages (lists of 16-byte character records ending in FFFF 0000).

Record layout (little-endian, 16 bytes), checked on DATA05 at $130BC:
  +0 u16 flags   (1 = character, $31 = character that starts a new line; others listed by --types)
  +2 u16 Shift-JIS code
  +4 s16 x, +6 s16 y (pixels inside the box), +8 u16 ?, +10 u16 colour/CLUT, +12 u16 w, +14 u16 h
A message ends with a record whose flags are $FFFF.

  python -X utf8 -I tools/msgscan.py FILE...            list messages (offset, count, text with / at line starts)
  python -X utf8 -I tools/msgscan.py --types FILE...    histogram of flags / colour / size fields
  python -X utf8 -I tools/msgscan.py --json OUT FILE... write all messages to a JSON file
"""
import collections
import json
import os
import struct
import sys


def sjis_ok(c):
    a, b = c >> 8, c & 0xFF
    return (0x81 <= a <= 0x84 or 0x88 <= a <= 0x9F or 0xE0 <= a <= 0xEA) and 0x40 <= b <= 0xFC and b != 0x7F


def rec(d, i):
    return struct.unpack_from("<HHhhHHHH", d, i)


def messages(d):
    """yield (offset, [records]) for every run of >=1 character records followed by FFFF."""
    i = 0
    n = len(d) - 16
    while i <= n:
        f, c = struct.unpack_from("<HH", d, i)
        if f & 1 and sjis_ok(c) and f < 0x100:
            j = i
            recs = []
            while j <= n:
                r = rec(d, j)
                if r[0] == 0xFFFF:
                    break
                if not (r[0] < 0x100 and (sjis_ok(r[1]) or r[1] == 0)):
                    recs = None
                    break
                recs.append(r)
                j += 16
            if recs and j <= n and len(recs) >= 1 and all(r[6] < 64 and r[7] < 64 for r in recs):
                yield i, recs, j + 4
                i = j + 4
                continue
        i += 4


def text(recs):
    s = ""
    for r in recs:
        if r[0] & 0x30 and s:
            s += "/"
        s += struct.pack(">H", r[1]).decode("cp932", "replace") if r[1] else "_"
    return s


def main():
    a = sys.argv[1:]
    mode = None
    if a[0] in ("--types", "--json"):
        mode = a.pop(0)
        out = a.pop(0) if mode == "--json" else None
    allm = []
    hist = collections.defaultdict(collections.Counter)
    for f in a:
        d = open(f, "rb").read()
        for off, recs, end in messages(d):
            if mode is None:
                print("%s %07x %3d %s" % (os.path.basename(f), off, len(recs), text(recs)))
            elif mode == "--types":
                for r in recs:
                    hist["flags"][hex(r[0])] += 1
                    hist["field8"][hex(r[4])] += 1
                    hist["colour"][hex(r[5])] += 1
                    hist["size"][(r[6], r[7])] += 1
                    hist["dy"][r[3]] += 1
            else:
                allm.append({"file": os.path.basename(f), "off": off, "end": end, "n": len(recs), "text": text(recs),
                             "recs": recs})
    if mode == "--types":
        for k, c in hist.items():
            print(k, c.most_common(20))
    if mode == "--json":
        json.dump(allm, open(out, "w", encoding="utf-8"), ensure_ascii=False)
        print(len(allm), "messages,", sum(m["n"] for m in allm), "records,",
              len({m["text"] for m in allm}), "unique texts")


if __name__ == "__main__":
    main()
