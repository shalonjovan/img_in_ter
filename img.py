#!/usr/bin/env python3
from PIL import Image
import argparse, sys

p = argparse.ArgumentParser()
p.add_argument("file")
p.add_argument("-w", "--width", type=int)
p.add_argument("-h", "--height", type=int)
p.add_argument("-s", "--scale", type=float, default=1.0)
a = p.parse_args()

try:
    img = Image.open(a.file).convert("RGB")
except Exception as e:
    print("Error:", e, file=sys.stderr)
    sys.exit(1)

orig_w, orig_h = img.size
char_aspect = 0.55  # terminal character height correction

if a.width and a.height:
    tw, th = a.width, a.height
elif a.width:
    tw = int(a.width * a.scale)
    th = int(tw * orig_h / orig_w * char_aspect)
elif a.height:
    th = int(a.height * a.scale)
    tw = int(th * orig_w / orig_h / char_aspect)
else:
    tw = int(orig_w * a.scale)
    th = int(orig_h * a.scale * char_aspect)

tw, th = max(1, tw), max(1, th)

img = img.resize((tw, th), Image.BILINEAR)
pixels = img.load()

RESET = "\033[0m"

for y in range(th):
    row = []
    for x in range(tw):
        r, g, b = pixels[x, y]
        row.append(f"\033[48;2;{r};{g};{b}m ")
    print("".join(row) + RESET)
