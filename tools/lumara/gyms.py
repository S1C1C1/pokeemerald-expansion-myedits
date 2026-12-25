"""Gym rooms for the Lumara Isles that are composed from Hoenn gym tiles
(the other Lumara gyms reuse Hoenn gym rooms as they are)."""
from mapdata import load_layout


def _src(layout):
    l, b = load_layout(layout)
    w = l["width"]
    return l, (lambda x, y: b[y * w + x])


def emberfall_gym():
    """Fire gym: one long hall of Lavaridge Gym floor with short wall pillars."""
    l, at = _src("LAYOUT_LAVARIDGE_TOWN_GYM_1F")
    w, h = 17, 22
    cap, cap2, edge_top, edge_l = at(0, 0), at(0, 1), at(1, 2), at(0, 3)
    floor, decor, wall = at(1, 3), at(2, 3), at(16, 3)
    p_top, p_bot, p_shadow = at(10, 14), at(10, 15), at(10, 16)
    corner = at(0, 2)
    exit_l, exit_r = at(13, 18), at(14, 18)
    rows = []
    for y in range(h):
        if y == 0:
            r = [cap] * w
        elif y == 1:
            r = [cap2] * w
        elif y == 2:
            r = [corner] + [edge_top] * (w - 2) + [wall]
        else:
            r = [edge_l] + [floor] * (w - 2) + [wall]
        rows.append(r)
    # two walls across the hall make a zigzag path
    for y0, xs in ((7, range(0, 12)), (13, range(5, 17))):
        for x in xs:
            rows[y0][x] = cap
            rows[y0 + 1][x] = cap2
            rows[y0 + 2][x] = edge_top if x else corner
    for x in (5, 11):                       # gym statues by the entrance
        rows[18][x] = p_top
        rows[19][x] = p_bot
        rows[20][x] = p_shadow
    for x, y in ((5, 5), (12, 4), (14, 11), (3, 11), (9, 17), (2, 16), (14, 17)):
        rows[y][x] = decor
    rows[h - 1][8], rows[h - 1][9] = exit_l, exit_r
    return l, [v for r in rows for v in r], w, h


def skyreach_gym():
    """Dragon gym: Petalburg Gym's leader dais and entrance joined by a long hall."""
    l, at = _src("LAYOUT_PETALBURG_CITY_GYM")
    w = l["width"]
    top = [[at(x, y) for x in range(w)] for y in range(0, 8)]
    hall = [[at(x, 7) for x in range(w)] for _ in range(4)]
    bottom = [[at(x, y) for x in range(w)] for y in range(107, 112)]
    rows = top + hall + hall + bottom
    return l, [v for r in rows for v in r], w, len(rows)
