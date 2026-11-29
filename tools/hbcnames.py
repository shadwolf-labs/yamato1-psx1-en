"""Ground-combat party screen (hbc_sel.dat, DATA03): the crew / soldier-class list in English.

The list is not in the text catalogue: it is 17 lists of 16-byte records drawn with font0 (flags 0, code =
font0 byte offset / 4), found through a table of 17 file offsets. The same routine also draws ordinary text
records (flags 1 -> the font hook), so each list is rewritten as English pair records (tools/entext.py),
packed into the space the Japanese lists used, and the table is pointed at the new lists.
"""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import entext

# in the game's order: 古代進 島大介 森雪 沖田十三 真田志朗 アナライザー 徳川彦左衛門 相原義一 南部康雄 太田健二郎
# 加藤三郎 佐渡酒造, then the soldier classes コスモガン兵 ライフル兵 マシンガン兵 工作兵 衛生兵
NAMES = ["Kodai", "Shima", "Yuki", "Okita", "Sanada", "Analyzer", "Tokugawa", "Aihara", "Nambu", "Ota", "Kato",
         "Sado", "C. Gunner", "Rifleman", "M. Gunner", "Engineer", "Medic"]
SECTOR = 0          # hbc_sel.dat in DATA03 (original release)


def _table(d):
    """offset of the table of 17 list offsets"""
    for i in range(0, len(d) - 17 * 4, 4):
        v = struct.unpack_from("<17I", d, i)
        if all(0 < x < len(d) - 16 and d[x + 10:x + 12] == b"\x67\x3a" for x in v) and list(v) == sorted(v):
            return i, list(v)
    raise ValueError("hbc_sel: list table not found")


def patch(old):
    d = bytearray(old)
    t, offs = _table(d)
    end = d.index(b"\xff\xff\x00\x00", offs[-1]) + 4      # end of the last Japanese list
    blob, new = bytearray(), []
    for name in NAMES:
        new.append(offs[0] + len(blob))
        blob += entext.records(name)
    assert offs[0] + len(blob) <= end, "English lists longer than the Japanese ones"
    d[offs[0]:end] = bytes(blob) + bytes(end - offs[0] - len(blob))
    struct.pack_into("<17I", d, t, *new)
    return bytes(d)


def patches():
    return [(3, SECTOR, patch)]


if __name__ == "__main__":
    import paths
    raw = open(os.path.join(paths.DISCDIR, "DATA03.DAT"), "rb").read()[:9 * 2048]
    out = patch(raw)
    t, offs = _table(out)
    print("table at", hex(t), [hex(x) for x in offs])
