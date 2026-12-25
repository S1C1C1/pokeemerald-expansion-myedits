"""Render a numbered contact sheet of metatiles: python3 sheet.py PRIMARY SECONDARY START COUNT out.png"""
import sys
from PIL import Image, ImageDraw
from mapdata import LayoutRenderer

prim, sec, start, count, out = sys.argv[1], sys.argv[2], int(sys.argv[3], 0), int(sys.argv[4]), sys.argv[5]
r = LayoutRenderer(prim, sec)
cols = 16
rows = (count + cols - 1) // cols
cell = 40
img = Image.new("RGB", (cols * cell, rows * cell), (40, 40, 40))
d = ImageDraw.Draw(img)
for i in range(count):
    mid = start + i
    x, y = (i % cols) * cell, (i // cols) * cell
    img.paste(r.metatile_image(mid).resize((32, 32), Image.NEAREST), (x + 4, y))
    d.text((x + 2, y + 30), "%X" % mid, fill=(255, 255, 0))
img.save(out)
