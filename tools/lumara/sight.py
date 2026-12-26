"""A trainer who spots the player walks up and stays there. In a corridor one tile wide that would plug the way until
the player leaves the map, so wherever that could happen the trainer simply does not see as far."""
import json
import os
from build_maps import GROUPS, ROOT, load_layout, write_map

STEP = {"UP": (0, -1), "DOWN": (0, 1), "LEFT": (-1, 0), "RIGHT": (1, 0)}


def trim():
    folder, done = os.path.join(ROOT, "data/maps"), []
    groups = json.load(open(os.path.join(folder, "map_groups.json")))
    for name in [n for g in GROUPS for n in groups[g]]:
        m = json.load(open(os.path.join(folder, name, "map.json")))
        people = m.get("object_events") or []
        if not any(o["trainer_type"] == "TRAINER_TYPE_NORMAL" for o in people):
            continue
        l, b = load_layout(m["layout"])
        w = l["width"]
        free = {(i % w, i // w): v >> 12 for i, v in enumerate(b) if not (v >> 10) & 3}
        standing = {(o["x"], o["y"]) for o in people if "ITEM_BALL" not in o["graphics_id"] and o["flag"] != "FLAG_TEMP_2"}

        def reach(start, blocked):
            seen = {(start, free[start])}
            todo = list(seen)
            while todo:
                (x, y), e = todo.pop()
                for dx, dy in STEP.values():
                    n = (x + dx, y + dy)
                    if n not in free or n in blocked or (free[n] not in (0, 15) and e not in (0, 15) and free[n] != e):
                        continue
                    st = (n, e if free[n] == 15 else free[n])
                    if st not in seen:
                        seen.add(st)
                        todo.append(st)
            return {p for p, _ in seen}
        changed = False
        for o in people:
            if o["trainer_type"] != "TRAINER_TYPE_NORMAL":
                continue
            at, sight = (o["x"], o["y"]), int(o["trainer_sight_or_berry_tree_id"])
            for k, (dx, dy) in STEP.items():
                if k not in o["movement_type"] and "LOOK" not in o["movement_type"]:
                    continue
                for i in range(1, sight + 1):
                    seen_at, stop = (at[0] + dx * i, at[1] + dy * i), (at[0] + dx * (i - 1), at[1] + dy * (i - 1))
                    if seen_at not in free or seen_at in standing:
                        break
                    if i > 1 and len(reach(seen_at, standing) - reach(seen_at, (standing - {at}) | {stop}) - {stop}) > 3:
                        sight = i - 1
                        break
            if sight != int(o["trainer_sight_or_berry_tree_id"]):
                o["trainer_sight_or_berry_tree_id"], changed = str(sight), True
                done.append(o["script"].split("_")[-1])
        if changed:
            write_map(name, m)
    print("trainers who see less far, so they cannot plug a corridor:", ", ".join(done))
