"""Capture the inventory in small prestreamed batches. Developer desktop only.
komp_hidden.py --join <lock> <out> python -B -X utf8 testcases/tools/komp_items_shoot.py <run> <plan> [first [end]]
[TESTED: 2026-12-25, live capture and restart, testcases/reports/2026-12-25_komp050_icons.md]
"""
import json
import os
import re
from pathlib import Path
import sys
import tempfile
import time

import komp_icon_shot as icon
import komp_sky as sky
from komp_session import say
from run import Run

# Each slot has a different position. The other meshes are excluded by the existing ShowOnly list.
LOAD = """
local index,spec=arg:match('^(%d+) (.+)$')
InventoryBatch=InventoryBatch or {}
local function place(arg)
 local KompIcon=InventoryBatch[index]
 local function ready()
""" + icon.PLACE.replace("local function asset(short)", "h.X=h.X+tonumber(index)*3500 local function asset(short)") + """
 end
 local answer=ready()
 InventoryBatch[index]=KompIcon
 return answer
end
return place(spec)
"""
TAKE = """
local index,lens,line=arg:match('^(%d+) (%d+) (.+)$')
local function capture(arg)
 local KompIcon=InventoryBatch[index]
""" + icon.SHOOT.replace('take(7,2,label.."_"..w[4].."_base.png")', '').replace('local fov=20', 'local fov=tonumber(lens)') + """
end
return capture(line)
"""
CLEAN = """
for _,k in pairs(InventoryBatch or {}) do
 for _,a in ipairs(k.actors) do if valid(a) then a:K2_DestroyActor() end end
end
InventoryBatch=nil
return 'cleared'
"""

# Clouds go over the sun and their shadow goes over the thing: one view of one book, seven times in twenty seconds, had a light of 14 to 20, without that shadow 23.63 seven times,
# 26 December 2026. The corners of the sky tell nothing of it. `SetLightFunctionMaterial` makes the engine build the light anew, so the flag beside it is read too. For this start of the game alone.
EVEN = """
 local n=0 for _,c in ipairs(FindAllOf("DirectionalLightComponent") or {}) do if valid(c) and c:IsVisible() then
  c.bCastCloudShadows=false c:SetLightFunctionMaterial(nil) n=n+1
  if c.bCastCloudShadows or valid(c.LightFunctionMaterial) then return "a sun keeps the shadow of the clouds" end
 end end
 return n>0 and "even, suns "..n or "no sun"
"""

WARM, HOUR = .4, 12


def light(said):
    """The strength of the milk room out of what komp_sky.py reads, None for the sky of the game. There the lower half is black or below 1."""
    lines = [x for x in said.splitlines() if " visible=true " in x]
    if not lines:
        raise RuntimeError("no sky light is seen: " + said[:200])
    lower = float(re.search(r"lower=(\S+)", lines[0])[1])
    return round(lower, 1) if lower >= 1 else None


def main(folder, plan, first=0, end=None):
    rows = json.loads(Path(plan).read_text("utf8"))
    labels = set()
    for row in rows:
        key = row["label"].casefold()
        if not re.fullmatch("[a-z0-9_]+", key) or key in labels:
            raise ValueError(f"Invalid or duplicate label: {key}")
        labels.add(key)
        if not row["views"] or len({str(yaw) for yaw, _ in row["views"]}) != len(row["views"]):
            raise ValueError(f"Empty or duplicate views of {key}")
    rows = rows[int(first):int(end) if end else None]
    # "sky" in a row: the strength of the milk room it is meant for, nothing for the light of the game
    asked = {row.get("sky") for row in rows}
    if len(asked) > 1:
        raise ValueError(f"One plan, one light: {asked}")
    out = Path(os.environ.get("KOMP_ICONS_OUT") or Path(folder) / "icons").resolve()       # one store of shots for several starts of the game
    out.mkdir(exist_ok=True)
    from PIL import Image

    def receipt(row):
        return out / (row["label"] + ".json")

    # What the shot was taken with stands in the receipt: a cold camera, another hour or another sky is another picture of the same plan. The light is in the row.
    def recipe(row):
        return json.dumps([icon.SIDE, {**row, "warm": row.get("warm", WARM), "hour": HOUR, "even": True}], sort_keys=True)

    def valid(row, directory=out):
        if directory == out and (not receipt(row).exists() or receipt(row).read_text("utf8") != recipe(row)):
            return False
        for yaw, _ in row["views"]:
            for suffix in ("mask", f"e{row.get('exposure', -5)}"):
                file = directory / f"{row['label']}_{yaw}_{suffix}.png"
                try:
                    with Image.open(file) as im:
                        if im.size != (icon.SIDE, icon.SIDE):
                            return False
                        im.verify()
                except (OSError, SyntaxError):
                    return False
        return True

    left = [r for r in rows if not valid(r)]
    say("START", len(left), "remaining of", len(rows))
    pending = out / "pending.txt"
    if not left and not pending.exists():
        return
    run = Run(Path(folder))
    say(run.g.ask(CLEAN))
    pending.unlink(missing_ok=True)
    if not left:
        return
    run.con(f"set gamehour to {HOUR}", "fw 00038EF0")
    time.sleep(12)
    here, wanted = light(run.g.ask(sky.BODY, "look")), next(iter(asked))
    if here != wanted:
        raise RuntimeError(f"The plan is meant for {wanted or 'the light of the game'}, the game has {here or 'its own light'}: komp_sky.py")
    count, failed, start = 0, [], time.monotonic()
    skies = {}

    def corners(im):
        """The sky in the two upper corners, an eighth of the width each. A tall thing reaches into the middle of the strip: number 786 was refused three times on 26 December 2026 under a right sky."""
        im, wide, high = im.convert("RGB"), im.width // 8, im.height // 12
        two = [im.crop(box).resize((1, 1), Image.Resampling.BOX).getpixel((0, 0)) for box in ((0, 0, wide, high), (im.width - wide, 0, im.width, high))]
        return tuple(round((x + y) / 2) for x, y in zip(*two))

    def steady(row, stage):
        """The light of every shot is that of the first one with the same view and exposure. The sky behind the thing tells it: on 25 December 2026 the sun had gone down behind a shoot of half an hour
        and nobody had noticed, [OWNER] 23:36 Minsk «нужно было предусмотреть, чтобы был свет постоянный»."""
        for yaw, pitch in row["views"]:
            if pitch < 0:                   # a camera that looks up has the clouds themselves in its corners, they move
                continue
            exposure = row.get("exposure", -5)
            with Image.open(stage / f"{row['label']}_{yaw}_e{exposure}.png") as im:
                now = corners(im)
            first = skies.setdefault((yaw, pitch, exposure, row.get("lens", 20), bool(row.get("studio"))), now)
            if max(abs(a - b) for a, b in zip(now, first)) > 7:
                say("LIGHT", row["label"], "sky", now, "and not", first)
                return False
        return True
    def capture(batch, stage):
        nonlocal count
        ready = []
        for i, row in enumerate(batch):
            spec = ";".join(p.removeprefix("/Game/") + "|" + ",".join(m.removeprefix("/Game/") if m else "-" for m in over) + ("|" + at[0] if at else "") for p, over, *at in row["parts"])
            answer = run.g.ask(LOAD, f"{i} {spec}")
            if not answer.startswith(("worn", "lying")):
                say("FAIL", row["label"], answer)
                failed.append(row["label"])
                continue
            ready.append((i, row, time.monotonic()))
        for i, row, when in ready:
            time.sleep(max(0, 4 - (time.monotonic() - when)))
            for yaw, pitch in row["views"]:
                lens = row.get("lens", 20)
                if not isinstance(lens, int) or not 10 <= lens <= 60:
                    raise ValueError(f"Bad field of view: {lens}")
                light = "studio " if row.get("studio") else ""
                # The colour is taken first, and a view nobody has asked for yet has only the coarse geometry of Nanite, the mask behind it the fine one: white slits, a rim of sky
                # and angular shapes, seen on 25 December 2026. The same view taken before, some frames earlier, brings the fine geometry in.
                for warm in (True, False) if row.get("warm", WARM) else (False,):
                    answer = run.g.ask(TAKE, f"{i} {lens} {light}{stage.as_posix()}/ {row['label']} {icon.SIDE} {yaw} {pitch} {row.get('zoom', 1)} {row.get('exposure', -5)}")
                    if warm:
                        time.sleep(row.get("warm", WARM))
                if not answer.startswith("taken"):
                    raise RuntimeError(f"{row['label']}: {answer}")
            if not valid(row, stage):
                raise RuntimeError(f"Missing or incomplete view of {row['label']}")
            if not steady(row, stage):          # no receipt, so the same plan takes it once more
                failed.append(row["label"])
                for file in stage.glob("*.png"):
                    file.unlink()
                continue
            # Old images cannot satisfy the new shoot. The receipt is valid only
            # after all of the new files are in place, even across interruption.
            receipt(row).unlink(missing_ok=True)
            for file in stage.glob("*.png"):
                file.replace(out / file.name)
            receipt(row).write_text(recipe(row), "utf8")
            count += 1
            say("TAKEN", count, "of", len(left), row["label"], round(time.monotonic()-start,1))

    for at in range(0, len(left), 7):
        if (Path(folder) / "pause.txt").exists():
            say("PAUSED", count, "completed")
            return
        batch = left[at:at+7]
        pending.write_text("active", "utf8")
        # The clock of the game goes on: after half an hour of shooting the sun was low and polished steel had lost its gleam, 25 December 2026, seen by Nikolai.
        run.con(f"set gamehour to {HOUR}")
        if not (said := run.g.ask(EVEN)).startswith("even"):
            raise RuntimeError(said)
        # A channel error blocks even a cleanup RPC. Keep the witness so the
        # next healthy session can clear the scene before trusting any receipt.
        blocked = False
        try:
            with tempfile.TemporaryDirectory(dir=out) as stage:
                capture(batch, Path(stage))
        except SystemExit:
            blocked = True
            raise
        finally:
            if not blocked:
                say(run.g.ask(CLEAN))
                pending.unlink()
    say("END", count, "failed", failed)
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main(*sys.argv[1:])
