"""Recolours existing trainer art for Team Gloam. Run once by hand; the results are committed."""
import os
import sys

from PIL import Image

from mapdata import ROOT

PICS = os.path.join(ROOT, "graphics/trainers/front_pics")
PALS = os.path.join(ROOT, "graphics/object_events/palettes")
VIOLET = {(222, 82, 98): (139, 106, 197), (189, 57, 74): (98, 65, 156), (139, 49, 65): (57, 32, 98)}
TRAINERS = {
    "gloam_grunt_m": ("magma_grunt_m", VIOLET),
    "gloam_grunt_f": ("magma_grunt_f", VIOLET),
    "gloam_admin_m": ("magma_admin", {(222, 82, 98): (123, 131, 156), (189, 57, 74): (82, 82, 115), (139, 49, 65): (41, 41, 65),
                                      (82, 98, 148): (139, 106, 197), (65, 74, 115): (98, 65, 156)}),
    "gloam_admin_f": ("aqua_admin_f", {(139, 172, 213): (164, 131, 213), (90, 131, 189): (115, 82, 172), (65, 90, 139): (65, 41, 106),
                                       (255, 131, 41): (222, 222, 238), (238, 98, 41): (172, 172, 197), (180, 65, 41): (115, 106, 148)}),
    "gloam_leader": ("elite_four_drake", {(139, 131, 164): (131, 98, 172), (106, 98, 123): (90, 65, 131), (41, 49, 57): (32, 24, 49),
                                          (57, 65, 82): (57, 41, 82), (106, 131, 238): (230, 189, 90), (65, 106, 172): (180, 131, 49)}),
}
OVERWORLD = {
    "npc_gloam": ("npc_2", {(230, 82, 98): (139, 106, 197), (197, 0, 49): (98, 65, 156), (98, 0, 24): (49, 24, 82),
                            (255, 213, 32): (205, 205, 230), (222, 156, 16): (148, 148, 180), (106, 57, 8): (74, 74, 106),
                            (156, 98, 74): (98, 90, 123), (106, 49, 49): (65, 57, 90), (49, 0, 24): (32, 24, 49)}),
    "npc_gloam_leader": ("npc_3", {(205, 205, 222): (172, 148, 205), (156, 156, 189): (123, 98, 164), (74, 74, 123): (57, 41, 82)}),
}

for new, (old, swap) in TRAINERS.items():
    im = Image.open(os.path.join(PICS, old + ".png"))
    p = im.getpalette()[:48]
    p = [c for i in range(0, 48, 3) for c in swap.get(tuple(p[i:i + 3]), tuple(p[i:i + 3]))]
    im.putpalette(p)
    im.save(os.path.join(PICS, new + ".png"), bits=4)
for new, (old, swap) in OVERWORLD.items():
    lines = open(os.path.join(PALS, old + ".pal"), newline="").read().split("\r\n")
    out = [" ".join(map(str, swap.get(tuple(map(int, l.split())), tuple(map(int, l.split()))))) if l.count(" ") == 2 else l for l in lines]
    open(os.path.join(PALS, new + ".pal"), "w", newline="").write("\r\n".join(out))
