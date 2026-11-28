"""Find every (archive, sector, count, 'x:\\name') file reference in the disc's files.

  python -X utf8 -I tools/refs.py [ARCHIVE]     map of one archive (default 5 = DATA05): pieces, gaps, overlaps

As a library: refs() -> list of dict(file, off, arc, sector, count, name) (off = position of the entry).
Entry layout: u32 archive number, u16 sector, u16 sector count, file name (NUL-terminated, 4-byte padded).
"""
import collections
import glob
import os
import re
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DISC = os.path.join(ROOT, "work", "disc")
PAT = re.compile(rb"(.{4})(.{2})(.{2})[a-zA-Z]:\x5c([\x20-\x7e]{1,60}?\.[a-zA-Z0-9]{2,4})\x00", re.S)


def scan(name, data):
    out = []
    for m in PAT.finditer(data):
        arc = struct.unpack("<I", m.group(1))[0]
        if arc > 13:
            continue
        s, c = struct.unpack("<HH", m.group(2) + m.group(3))
        out.append(dict(file=name, off=m.start(), arc=arc, sector=s, count=c, name=m.group(4).decode()))
    return out


def refs():
    out = []
    for f in sorted(glob.glob(os.path.join(DISC, "DATA*.DAT"))) + [os.path.join(DISC, "SLPS_019.00")]:
        out += scan(os.path.basename(f), open(f, "rb").read())
    return out


def main():
    arc = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    size = os.path.getsize(os.path.join(DISC, "DATA%02d.DAT" % arc)) // 2048
    pieces = collections.defaultdict(set)
    for r in refs():
        if r["arc"] == arc:
            pieces[(r["sector"], r["count"])].add(r["name"].lower())
    cover = [None] * size
    for (s, c), names in sorted(pieces.items()):
        for k in range(s, min(s + c, size)):
            cover[k] = names
    gaps, k = [], 0
    while k < size:
        if cover[k] is None:
            j = k
            while j < size and cover[j] is None:
                j += 1
            gaps.append((k, j - k))
            k = j
        else:
            k += 1
    print(f"DATA{arc:02d}: {size} sectors, {len(pieces)} pieces, {sum(c for c in cover if c is None) if False else sum(n for _, n in gaps)} sectors not referenced")
    print("gaps (sector, count):", gaps[:40])
    over = [(a, b) for a in pieces for b in pieces if a < b and a[0] + a[1] > b[0]]
    print("overlapping pieces:", len(over), over[:5])


if __name__ == "__main__":
    main()
