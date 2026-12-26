"""Capture the inventory in small prestreamed batches. Developer desktop only.
komp_hidden.py --join <lock> <out> python -B -X utf8 testcases/tools/komp_items_shoot.py <run> <plan> [first [end]]
[TESTED: 2026-12-26 · 48 timed paired views and one digest receipt pilot with a zero-work retry, testcases/reports/2026-12-26_komp050_gallery.md]
"""
import hashlib
import io
import json
import math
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

# Render the same view to request fine geometry. No preview files, no per-frame loop.
PREVIEW = TAKE.replace("lib:ExportRenderTarget(pc,rt,folder,name)", "").replace(
    'take(0,2,label.."_"..w[4].."_mask.png")', '')
if "ExportRenderTarget" in PREVIEW or "pass:CaptureScene()" not in PREVIEW:
    raise RuntimeError("Review the preview pass after a change to the capture code")
WARM, HOUR = 30, 12
PULSE, CONFIRM = 5, 1


def hold(row):
    seconds = float(row.get("warm", WARM))
    if not 0 <= seconds < float("inf"):
        raise ValueError("Invalid warm-up duration")
    return max(seconds, WARM)


def stable_pair(first, final, stem, exposure):
    """Measure changes over the item itself, excluding any sky outside both masks."""
    from PIL import Image, ImageChops

    def read(folder, kind, mode):
        with Image.open(folder / f"{stem}_{kind}.png") as im:
            if im.size != (icon.SIDE, icon.SIDE):
                raise ValueError(f"{stem}: invalid resolution")
            return im.getchannel("A") if mode == "A" else im.convert(mode)

    masks = [read(folder, "mask", "A").point(lambda x: 255 if x < 128 else 0) for folder in (first, final)]
    area = ImageChops.darker(*masks).histogram()[255]
    if not .002 < area / icon.SIDE**2 < .98:
        raise ValueError(f"{stem}: empty, invalid or disjoint masks")
    motion = ImageChops.difference(*masks).histogram()[255] / area
    colour = ImageChops.difference(*(read(folder, f"e{exposure}", "RGB") for folder in (first, final)))
    largest = ImageChops.lighter(ImageChops.lighter(*colour.split()[:2]), colour.getchannel("B"))
    detail = sum(largest.histogram(mask=ImageChops.darker(*masks))[17:]) / area
    say("STABILITY", stem, "edge", round(motion, 6), "surface", round(detail, 6))
    if motion > .001 or detail > .005:
        raise ValueError(f"{stem}: geometry or surface not settled")


def exposures(row):
    """One view can have several brightness settings, with a single shared mask."""
    values = row.get("exposures", [row.get("exposure", -5)])
    if ("exposures" in row and "exposure" in row or not isinstance(values, list)
            or not values or any(type(ev) not in (int, float) or not math.isfinite(ev) for ev in values)
            or len(set(values)) != len(values)):
        raise ValueError(f"Invalid exposures for {row['label']}")
    return values


def take_view(game, row, stage, yaw, request):
    values = exposures(row)

    def take(body, folder):
        # Warm the camera once. Export every exposure in both final passes.
        sequence = values[:1] if body == PREVIEW else values
        answer = game.ask(body, request(folder) + " " + " ".join(map(str, sequence)))
        if not answer.startswith("taken"):
            raise RuntimeError(f"{row['label']}: {answer}")

    take(PREVIEW, stage)
    began = time.monotonic()
    seconds = hold(row)
    while True:
        left = seconds - (time.monotonic() - began)
        if left <= 0:
            break
        time.sleep(min(PULSE, left))
        take(PREVIEW, stage)
    say("WARM", row["label"], yaw, round(time.monotonic()-began, 3))
    with tempfile.TemporaryDirectory(dir=stage) as first:
        take(TAKE, Path(first))
        time.sleep(CONFIRM)
        take(TAKE, stage)
        for value in values:
            stable_pair(Path(first), stage, f"{row['label']}_{yaw}", value)


def recipe(row):
    return json.dumps([icon.SIDE, {**row, "warm": hold(row), "paired": True, "pulse": PULSE, "confirm": CONFIRM, "hour": HOUR, "even": True}], sort_keys=True)

def shot_names(row):
    for yaw, _ in row["views"]:
        for end in ["mask", *(f"e{value}" for value in exposures(row))]:
            name = f"{row['label']}_{yaw}_{end}.png"
            if Path(name).name != name or ":" in name:
                raise ValueError("Invalid shot filename")
            yield name


def receipt_bytes(row, directory, copy_to=None):
    """Validate, hash and optionally copy exactly the same bytes."""
    from PIL import Image
    hashes = {}
    for name in shot_names(row):
        if name in hashes:
            raise ValueError(f"Duplicate view: {name}")
        data = (directory / name).read_bytes()
        with Image.open(io.BytesIO(data), formats=["PNG"]) as im:
            if im.size != (icon.SIDE, icon.SIDE):
                raise ValueError(f"Invalid size: {name}")
            im.verify()
        hashes[name] = hashlib.sha256(data).hexdigest()
        if copy_to is not None:
            dest = copy_to / name
            if dest.write_bytes(data) != len(data) or dest.read_bytes() != data:
                raise RuntimeError(f"Incomplete crop input: {name}")
    if not hashes:
        raise ValueError("Empty capture")
    return json.dumps({"version": 2, "recipe": json.loads(recipe(row)),
                       "sha256": hashes}, sort_keys=True).encode("utf8")


def reusable(row, directory, copy_to=None):
    receipt = directory / (row["label"] + ".json")
    try:
        recorded = receipt.read_bytes()
        return (recorded == receipt_bytes(row, directory, copy_to)
                and receipt.read_bytes() == recorded)
    except (OSError, SyntaxError, ValueError):
        return False


def publish(row, stage, out, record):
    """Invalidate first. Commit the receipt last by same-volume replacement."""
    receipt = out / (row["label"] + ".json")
    receipt.unlink(missing_ok=True)
    for name in shot_names(row):
        (stage / name).replace(out / name)
    if receipt_bytes(row, out) != record:
        raise RuntimeError(f"Changed during publication: {row['label']}")
    temp = stage / "receipt.tmp"
    if temp.write_bytes(record) != len(record) or temp.read_bytes() != record:
        raise RuntimeError("Incomplete receipt")
    temp.replace(receipt)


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
        exposures(row)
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

    left = [r for r in rows if not reusable(r, out)]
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
            for value in exposures(row):
                with Image.open(stage / f"{row['label']}_{yaw}_e{value}.png") as im:
                    now = corners(im)
                first = skies.setdefault((yaw, pitch, value, row.get("lens", 20), bool(row.get("studio"))), now)
                if max(abs(a - b) for a, b in zip(now, first)) > 7:
                    say("LIGHT", row["label"], value, "sky", now, "and not", first)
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
                def request(folder):
                    return f"{i} {lens} {light}{folder.as_posix()}/ {row['label']} {icon.SIDE} {yaw} {pitch} {row.get('zoom', 1)}"
                take_view(run.g, row, stage, yaw, request)
            try:
                record = receipt_bytes(row, stage)
            except (OSError, ValueError, SyntaxError):
                raise RuntimeError(f"Missing or incomplete view of {row['label']}")
            if not steady(row, stage):          # no receipt, so the same plan takes it once more
                failed.append(row["label"])
                for file in stage.glob("*.png"):
                    file.unlink()
                continue
            publish(row, stage, out, record)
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
