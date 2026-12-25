"""Prints a layout's metatile ids (hex) with a '#' for blocked cells."""
import sys
from mapdata import load_layout
l, b = load_layout(sys.argv[1])
w = l["width"]
y0, y1 = (int(v) for v in sys.argv[2].split(":")) if len(sys.argv) > 2 else (0, l["height"])
print("    " + " ".join("%4d" % x for x in range(w)))
for y in range(y0, y1):
    print("%3d " % y + " ".join("%3x%s" % (v & 0x3ff, "#" if (v >> 10) & 3 else " ") for v in b[y * w:(y + 1) * w]))
