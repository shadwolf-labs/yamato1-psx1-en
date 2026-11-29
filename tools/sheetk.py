"""Contact sheet of captures (2x, labelled):  python tools/sheetk.py OUT.png FILE...  (no -I: Pillow)"""
import os
import sys
from PIL import Image, ImageDraw
out, fs = sys.argv[1], sys.argv[2:]
cols = 3 if len(fs) > 4 else 2
W = Image.new("RGB", (640 * cols, 448 * ((len(fs) + cols - 1) // cols)))
for i, f in enumerate(fs):
    im = Image.open(f).convert("RGB").resize((640, 448), Image.NEAREST)
    ImageDraw.Draw(im).text((6, 4), os.path.basename(f), (255, 255, 0))
    W.paste(im, ((i % cols) * 640, (i // cols) * 448))
W.save(out)
