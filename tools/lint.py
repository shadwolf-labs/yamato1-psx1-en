"""Check the English without building: lines too long, messages that need an automatic wait (more than 4 lines
between waits), non-ASCII characters.   python -X utf8 -I tools/lint.py [scn_a01 ...]"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build


def main():
    only = set(sys.argv[1:]) or None
    cat = {m["id"]: m for m in json.load(open(build.CAT, encoding="utf-8"))}
    en = build.load_en(only)
    n = 0
    for k, v in sorted(en.items()):
        if k not in cat:
            print(k, "UNKNOWN id (not in the catalogue)")
            n += 1
            continue
        try:
            _, warn = build.records(cat[k], v)
        except ValueError as e:
            warn = [str(e)]
        for w in warn:
            print(k, w)
            n += 1
    print(n, "issues in", len(en), "messages")


if __name__ == "__main__":
    main()
