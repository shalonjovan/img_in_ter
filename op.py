#!/usr/bin/env python3
from PIL import Image
import argparse, sys

p = argparse.ArgumentParser()
p.add_argument("file"), p.add_argument("-w", "--width", type=int, default=256)
a = p.parse_args()

try:
    img = Image.open(a.file)
except Exception as e:
    print("Error:", e, file=sys.stderr); sys.exit(1)

w, h = img.size
nh = max(1, int(a.width * h / w * 0.55))
img = img.resize((a.width, nh)).convert("RGB")

for y in range(nh):
    row = "".join(f"\033[48;2;{r};{g};{b}m \033[0m" 
                  for r, g, b in img.crop((0,y,a.width,y+1)).getdata())
    print(row)

