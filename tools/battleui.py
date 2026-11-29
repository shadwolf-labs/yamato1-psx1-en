"""Battle / bridge screens in English: the font0 record lists in the battle files of DATA00 (tools/font0.py).

Each list is split into pieces (a run of letters on one line); each piece is looked up in
script/battleui_en.json and written as English pair records (two letters per 16-pixel record, drawn by the font
hook like all other English text). Letters the English font lacks (▶ ∞ α Ω β and the two button icons, written
[i1] [i2]) stay font0 records. Placement: a piece at x 0 stays left-aligned; the label column of the star-map
panel (x 73) is right-aligned so its number (x 117) stays put; other pieces of the star-map panel and the name
plates (one piece, not at x 0) are centred on the Japanese piece.

The new list goes in place when it is not longer, else after the end of the file with every pointer to it
(the file's offset table just before the lists) changed.

  patches() -> [(0, sector, function)] for build.py
  python -X utf8 -I tools/battleui.py     check: every piece translated, sizes, pointers
"""
import json
import os
import re
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths
from font0 import GLYPHS, lists

EN = os.path.join(paths.ROOT, "script", "battleui_en.json")
COLOUR = 0x3A67
TOKENS = {"[i1]": 381, "[i2]": 382, "▶": 389, "∞": 13, "α": 805, "Ω": 810, "β": 812}
GROW = {"op_fire.dat": 1}     # sectors a file may grow (TEST: does growing one file hang the game?)
PANEL_RIGHT, PICTURE_RIGHT = 134, 64   # star-map panel: text must stay right of the picture
LABELS = ("惑星", "衛星", "恒星", "原始星")      # star-map panel column at x 73 (count at x 117)


def load():
    return {k: v for k, v in json.load(open(EN, encoding="utf-8")).items() if not k.startswith("_")}


def pieces(d, s, e):
    """[{'x','y','t'}]: runs of records on one line, at most 18 px apart"""
    out = []
    for p in range(s, e - 4, 16):
        f, c, x, y = struct.unpack_from("<HHhh", d, p)
        ch = GLYPHS.get(c // 28, "?")
        ch = {381: "[i1]", 382: "[i2]"}.get(c // 28, ch)
        cur = out[-1] if out else None
        if cur and y == cur["y"] and 0 <= x - cur["xe"] <= 4:
            cur["t"] += ch
            cur["xe"] = x + 14
        else:
            out.append({"x": x, "y": y, "t": ch, "xe": x + 14})
    # "衛星16" / "原始星8": the label and its number are one run in the Japanese
    split = []
    for p in out:
        m = re.match(r"^(\D+?)(\d+)$", p["t"])
        if m and m.group(1) in LABELS:
            split.append({"x": p["x"], "y": p["y"], "t": m.group(1), "xe": p["x"] + 14 * len(m.group(1))})
            split.append({"x": 117, "y": p["y"], "t": m.group(2), "xe": 117 + 14 * len(m.group(2))})
        else:
            split.append(p)
    return split


def english(p, en, starpanel, solo=False):
    t = p["t"]
    if solo and t + "|solo" in en:      # a list holding only this text (e.g. a narrow list column)
        return en[t + "|solo"]
    if re.fullmatch(r"[0-9]+", t):
        return t
    if starpanel and t == "恒星" and p["y"] == 0:
        return "Star"
    if t not in en:
        raise KeyError(t)
    return en[t]


def width(s):
    n = 0
    for tok in re.findall(r"\[i\d\]|.", s):
        n += 16 if tok in TOKENS else 8
    return n


def encode(items):
    """items: [(x, y, English)] -> record bytes (pair records + font0 records for TOKENS)"""
    b = bytearray()
    lasty = None
    for x0, y, s in items:
        x = x0
        run = ""

        def flush(run, x):
            for k in range(0, len(run), 2):
                pair = (run[k:k + 2] + " ")[:2]
                if pair != "  ":
                    recs.append((1, ord(pair[0]) << 8 | ord(pair[1]), x, 16, 15))
                x += 16
            return x
        recs = []
        for tok in re.findall(r"\[i\d\]|.", s):
            if tok in TOKENS:
                x = flush(run, x)
                run = ""
                recs.append((0, TOKENS[tok] * 28, x, 14, 14))
                x += 16
            else:
                if not (0x20 <= ord(tok) < 0x7F):
                    raise ValueError("no English glyph for %r in %r" % (tok, s))
                run += tok
        flush(run, x)
        for kind, code, rx, w, h in recs:
            flag = kind | (0x10 if (lasty is not None and y != lasty) else 0)
            lasty = y
            b += struct.pack("<HHhhHHHH", flag, code, rx, y, 0, COLOUR, w, h)
    if not b:      # an empty list still needs one record: a blank pair
        b += struct.pack("<HHhhHHHH", 1, 0x2020, 0, 0, 0, COLOUR, 16, 15)
    return bytes(b + b"\xff\xff\x00\x00")


POSTED = "が配置中"    # change.dat: "<name>" + "is posted", placed one 16-px record after the name's last record


def newlist(d, s, e, en, padname=False):
    ps = pieces(d, s, e)
    starpanel = any(p["x"] == 73 and p["y"] in (40, 56) for p in ps)   # star-map panel: its count column
    items = []
    # star-map panel: "label number" right-aligned to the panel edge (x 134); the picture ends at x 64
    nums = {p["y"]: width(p["t"]) for p in ps if starpanel and p["x"] == 117 and re.fullmatch(r"[0-9]+", p["t"])}
    for p in ps:
        txt = english(p, en, starpanel, solo=len(ps) == 1)
        if txt == "":
            continue
        if padname and len(ps) == 1 and len(txt) % 2 == 0:
            txt = " " + txt     # even-length name: the space goes in front, so one space before "is posted"
        w, jw = width(txt), p["xe"] - p["x"]
        if starpanel and p["x"] == 117 and p["y"] in nums:
            x = PANEL_RIGHT - w
        elif starpanel and p["x"] == 73 and p["t"] in LABELS:
            x = PANEL_RIGHT - nums.get(p["y"], 8) - 4 - w
            if x < PICTURE_RIGHT + 2:
                raise ValueError("star-map label too long: %r" % txt)
        elif re.fullmatch(r"[0-9]+", txt) or p["x"] == 0:
            x = p["x"]
        elif starpanel or len(ps) == 1:
            x = max(0, round(p["x"] + jw / 2 - w / 2))
        else:
            x = p["x"]
        items.append((x, p["y"], txt))
    return encode(items)


NAMES_JP = ("古代進", "島大介", "森雪", "沖田十三", "真田志朗", "アナライザー", "徳川彦左衛門", "相原義一", "南部康雄",
            "太田健二郎", "加藤三郎", "佐渡酒造")


def text_of(g):
    return "".join(GLYPHS.get(x, "?") for x in g)


def end_of(d):
    i = len(d)
    while i and d[i - 1] == 0:
        i -= 1
    return (i + 3) & ~3


def patch(old, en=None, log=None, cap=None):
    """cap = bytes the file may use (its sector count * 2048): the battle files are loaded into fixed areas,
    so a file must not grow (a grown navi file hung the game). New lists go in place when they fit, else into
    the space of lists that moved (best fit) or the zero tail up to cap; identical lists are stored once."""
    en = en or load()
    cap = cap or len(old)
    d = bytearray(old) + bytes(max(0, cap - len(old)))
    ls = lists(bytes(old))
    if not ls:
        return bytes(old)
    inlist = bytearray(len(old))
    for s, e, g in ls:
        inlist[s:e] = b"" * (e - s)
    starts = {x[0] for x in ls}
    where = {}
    for i, v in enumerate(struct.unpack_from("<%dI" % (len(old) // 4), old)):
        if v in starts:
            where.setdefault(v, []).append(i * 4)
    moves, holes = [], []
    names = any(text_of(g) == POSTED for _, _, g in ls)
    for s, e, g in ls:
        rec = newlist(bytes(old), s, e, en, padname=names and text_of(g) in NAMES_JP)
        ptrs = [i for i in where.get(s, ()) if not inlist[i]]
        if len(ptrs) > 1:   # keep the ones in a table of list pointers (product.dat: a lone match in picture data)
            ptrs = [i for i in ptrs if any(struct.unpack_from("<I", old, j)[0] in starts
                                           for j in (i - 4, i + 4) if 0 <= j < len(old) - 3)]
        if len(ptrs) == 1:      # movable: its whole space joins the free space
            moves.append((ptrs[0], rec, bytes(old[s:e])))
            holes.append([s, e])
        elif ptrs:
            raise ValueError("list at %x: %d pointers" % (s, len(ptrs)))
        elif len(rec) <= e - s:  # no pointer (reached some other way): only in place
            d[s:s + len(rec)] = rec
            a = (s + len(rec) + 3) & ~3
            if e - a >= 20:
                holes.append([a, e])
        elif log:   # unlock.dat's offset table is stale: a leftover copy
            log("battleui: list at %x (%s) has no pointer and the English is longer; kept Japanese"
                % (s, "".join(GLYPHS.get(x, "?") for x in g)))
    holes.append([end_of(bytes(old)), cap])
    merged = []
    for h in sorted(holes):
        if merged and h[0] <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], h[1])
        else:
            merged.append(list(h))
    holes = merged
    for h in holes:
        d[h[0]:h[1]] = bytes(h[1] - h[0])
    placed = {}

    def put(rec):
        if rec in placed:
            return placed[rec]
        fit = [h for h in holes if h[1] - h[0] >= len(rec)]
        if not fit:
            return None
        h = min(fit, key=lambda h: h[1] - h[0])
        at = h[0]
        d[at:at + len(rec)] = rec
        h[0] = (at + len(rec) + 3) & ~3
        placed[rec] = at
        return at
    for ptr, rec, jp in sorted(moves, key=lambda m: -len(m[1])):
        at = put(rec)
        if at is None:      # no room for the English: keep the Japanese (always fits: it had its own space)
            if log:
                log("battleui: no room for a %d-byte list (pointer at %x); kept Japanese" % (len(rec), ptr))
            at = put(jp)
            if at is None:
                raise ValueError("no room even for the Japanese list (pointer at %x)" % ptr)
        struct.pack_into("<I", d, ptr, at)
    return bytes(d[:max(len(old), end_of(bytes(d)))])


def files():
    """[(sector, count, name)] of the DATA00 files holding font0 lists"""
    from refs import refs
    d = open(os.path.join(paths.DISCDIR, "DATA00.DAT"), "rb").read()
    out = []
    for s, c, n in sorted({(r["sector"], r["count"], r["name"].split("\\")[-1]) for r in refs() if r["arc"] == 0}):
        if lists(d[s * 2048:(s + c) * 2048]):
            out.append((s, c, n))
    return out


def patches():
    en = load()
    return [(0, s, lambda old, en=en, c=c, n=n: patch(old, en, cap=(c + GROW.get(n, 0)) * 2048)) for s, c, n in files()]


if __name__ == "__main__":
    en = load()
    d = open(os.path.join(paths.DISCDIR, "DATA00.DAT"), "rb").read()
    missing, total = set(), 0
    for s, c, n in files():
        old = d[s * 2048:(s + c) * 2048]
        for ls, le, g in lists(old):
            for p in pieces(old, ls, le):
                try:
                    english(p, en, True)
                except KeyError:
                    missing.add(p["t"])
        try:
            new = patch(old, en, log=lambda m: print("   ", m), cap=(c + GROW.get(n, 0)) * 2048)
            total += 1
            print("%-14s %6d -> %6d bytes (%d sectors -> %d)" % (n, end_of(old), len(new), c, -(-len(new) // 2048)))
        except (KeyError, ValueError) as ex:
            print("%-14s ERROR %s" % (n, ex))
    print("untranslated:", sorted(missing))
