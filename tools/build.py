"""Build a translated test disc from script/en/*.json.

  python -X utf8 -I tools/build.py NAME [--only scn_a01,scn_a03]   -> test_NAME/Yamato_NAME.cue

English files: script/en/<file>.json = {"<offset hex>": "English", ...} (ids as in work/catalog.json).
In the English: "|" starts a new page (box clears, waits for a button), "\n" forces a new line; lines are
word-wrapped to the box (28 letters, 36 in wide boxes) and a page with more lines than the Japanese page
allowed (normally 4) is split. Each message goes in place if it fits, else after the end of its file with its
pointer changed. Messages without a pointer (menus) must fit in place.
Prints a warning for anything that doesn't fit; the build still goes on with the Japanese for it.
"""
import glob
import json
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_disc
import dat05
import entext
import exepatch
from refs import DISC, ROOT

CAT = os.path.join(ROOT, "work", "catalog.json")
EN = os.path.join(ROOT, "script", "en")
MAXLINES = 4


def load_en(only=None):
    out = {}
    for f in sorted(glob.glob(os.path.join(EN, "*.json"))):
        piece = os.path.basename(f)[:-5]
        if only and piece not in only:
            continue
        for k, v in json.load(open(f, encoding="utf-8")).items():
            if k.startswith("_"):
                continue
            out["%s:%s" % (piece, k.lower())] = v
    return out


def wrap(text, width):
    """English -> text with '\n' and '\f' for entext; returns (text, warnings)."""
    warn = []
    pages = []
    for page in text.split("|"):
        lines = []
        for para in page.split("\n"):
            words, cur = para.split(" "), ""
            for w in words:
                if len(w) > width:
                    warn.append("word longer than a line: " + w)
                if not cur:
                    cur = w
                elif len(cur) + 1 + len(w) <= width:
                    cur += " " + w
                else:
                    lines.append(cur)
                    cur = w
            lines.append(cur)
        for i in range(0, len(lines), MAXLINES):
            pages.append("\n".join(lines[i:i + MAXLINES]))
    return "\f".join(pages), warn


def script_end(s):
    i = len(s)
    while i and s[i - 1] == 0:
        i -= 1
    return (i + 16 + 15) & ~15


def records(m, en):
    txt, warn = wrap(en, 36 if m["width"] > 14 else 28)
    return entext.records(txt, step=m["dy"]), warn


def build(name, only=None, log=print):
    cat = json.load(open(CAT, encoding="utf-8"))
    en = load_en(only)
    bypiece = {}
    for m in cat:
        if m["id"] in en and en[m["id"]].strip():
            bypiece.setdefault((m["arc"], m["sector"], m["piece"]), []).append(m)
    current, changed_by_arc = {}, {}
    nwarn = 0
    for (arc, sec, piece), ms in sorted(bypiece.items()):
        fname = "DATA%02d.DAT" % arc
        whole = current.get(fname) or open(os.path.join(DISC, fname), "rb").read()
        if sec == 0 and ms[0]["count"] == 0:  # message outside any known file: in place in the archive
            buf, base = bytearray(whole), 0
        else:
            base = sec * 2048
            buf = bytearray(whole[base:base + ms[0]["count"] * 2048])
        end = script_end(buf)
        tail = bytearray()
        for m in sorted(ms, key=lambda m: m["rel"]):
            rec, warn = records(m, en[m["id"]])
            for w in warn:
                log(f"WARNING {m['id']}: {w}")
                nwarn += 1
            old = m["nrec"] * 16 + 4
            if len(rec) <= old:
                buf[m["rel"]:m["rel"] + len(rec)] = rec
            elif m["ptr"] is not None:
                at = end + len(tail)
                struct.pack_into("<I", buf, m["ptr"], at)
                tail += rec
            else:
                log(f"WARNING {m['id']}: {len(rec) // 16} records, only {m['nrec']} fit (no pointer); kept Japanese")
                nwarn += 1
        if base == 0 and sec == 0 and ms[0]["count"] == 0:
            current[fname] = bytes(buf)
            continue
        newpiece = bytes(buf[:end]) + bytes(tail) if tail else bytes(buf)
        changed_by_arc.setdefault(arc, {})[sec] = newpiece
    for arc, changed in sorted(changed_by_arc.items()):
        files, _ = dat05.rebuild(changed, arc, current)
        current.update(files)
    current["SLPS_019.00"] = exepatch.build(current.get("SLPS_019.00"))
    log(f"{len(en)} English messages, {sum(len(v) for v in bypiece.values())} placed, {nwarn} warnings")
    return build_disc.build(name, current, log=lambda s: None)


def main():
    a = sys.argv[1:]
    name = a.pop(0)
    only = None
    if "--only" in a:
        only = set(a[a.index("--only") + 1].split(","))
    print(build(name, only))


if __name__ == "__main__":
    main()
