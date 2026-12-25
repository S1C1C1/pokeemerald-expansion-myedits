"""Render a layout with a coordinate grid overlay: python3 gridrender.py LAYOUT_ID out.png"""
import sys
from PIL import ImageDraw
from mapdata import load_layout, LayoutRenderer
l, blocks = load_layout(sys.argv[1])
r = LayoutRenderer(l["primary_tileset"], l["secondary_tileset"])
img = r.render(blocks, l["width"], l["height"]).convert("RGB")
img = img.resize((img.size[0] * 2, img.size[1] * 2))
d = ImageDraw.Draw(img)
for x in range(l["width"]):
    d.line([(x * 32, 0), (x * 32, img.size[1])], fill=(255, 0, 0))
    d.text((x * 32 + 2, 2), str(x), fill=(255, 255, 0))
for y in range(l["height"]):
    d.line([(0, y * 32), (img.size[0], y * 32)], fill=(255, 0, 0))
    d.text((2, y * 32 + 2), str(y), fill=(255, 255, 0))
img.save(sys.argv[2])
