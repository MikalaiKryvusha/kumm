"""Water by hardware rays: what each part costs and how it looks, on the running game. Plan 143, path A.

    rays.py <run folder> read
    rays.py <run folder> set <variant>
    rays.py <run folder> series <label> <variant>...     every variant forward and back: frame time, one 4K picture each
    rays.py <run folder> look <label> <x,y,w,h> <variant>...     one crop per variant on one sheet, without measuring
    rays.py <run folder> stock
    rays.py <run folder> true_meshes [cut=40] [built=43000]
                                          rays see the true meshes instead of the simplified ones. The mode goes on once, the values
                                          may change again, always while the rays are off. `cut` is how coarse the true mesh may be

Only console variables. Nothing is saved, the exit of the game ends it, `stock` puts the values back that stood before the
first change (kept in <run folder>/water_stock.json). The names and their help come from the game's own executable,
testcases/tools/komp_cvar_help.py. One process at a time may speak to the remote. After half a minute without input the
game turns the camera around the hero, a series of 23 December was lost to that: the idle camera is stopped before every
variant and a moved view ends the series.
"""
import json
from pathlib import Path
import subprocess as sp
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from komp_live import Live, scene, user  # noqa: E402

L, S = "r.Lumen.", "r.LumenScene."
R, G = L + "Reflections.", "r.RayTracing.Geometry."
# The parts of the light that go over to rays by themselves with the common switch. The water does not need them.
OTHERS = [L + "ScreenProbeGather.HardwareRayTracing", S + "DirectLighting.HardwareRayTracing", S + "Radiosity.HardwareRayTracing",
          L + "RadianceCache.HardwareRayTracing", L + "TranslucencyVolume.HardwareRayTracing"]
NAMES = [L + "HardwareRayTracing", L + "HardwareRayTracing.LightingMode", L + "HardwareRayTracing.Inline", R + "HardwareRayTracing", *OTHERS,
         R + "ScreenTraces", R + "DistantScreenTraces", R + "SampleSceneColorAtHit", R + "DownsampleFactor", R + "MaxRoughnessToTrace",
         R + "MaxRoughnessToTraceForFoliage", R + "MaxBounces", R + "Temporal.MaxFramesAccumulated", R + "HardwareRayTracing.Retrace.HitLighting",
         R + "HardwareRayTracing.Retrace.FarField", R + "HardwareRayTracing.BucketMaterials", R + "RadianceCache", R + "AsyncCompute",
         L + "TraceDistanceScale", "r.Water.SingleLayer.Reflection", "r.RayTracing.Culling", "r.RayTracing.Culling.Radius", "r.RayTracing.Culling.Angle",
         "r.RayTracing.Culling.PerInstance", G + "LandscapeGrass", G + "InstancedStaticMeshes", G + "InstancedStaticMeshes.Culling",
         G + "InstancedStaticMeshes.CullClusterRadius", G + "InstancedStaticMeshes.CullAngle", G + "InstancedStaticMeshes.MinLOD",
         G + "HierarchicalInstancedStaticMesh", G + "SkeletalMeshes", G + "SkeletalMeshes.LODBias", G + "StaticMeshes.WPO", G + "NaniteProxies",
         "r.RayTracing.Nanite.Mode", G + "Landscape", "r.RayTracing.ExcludeDecals", "r.RayTracing.Enable", "t.MaxFPS"]

NIGHT = {L + "HardwareRayTracing": 1, L + "HardwareRayTracing.LightingMode": 2, R + "ScreenTraces": 0, R + "DistantScreenTraces": 0,
         R + "SampleSceneColorAtHit": 0}
WATER = {**NIGHT, **{n: 0 for n in OTHERS}}
VARIANTS = {
    "stock": {},                                                    # the screen trace, as every player has it
    "night": NIGHT,                                                 # what Nikolai liked on 23 December 01:05
    "water": WATER,                                                 # rays for the reflections alone
    "water1": {**WATER, L + "HardwareRayTracing.LightingMode": 1},  # the light at the hit from the surface cache
    "water3": {**WATER, L + "HardwareRayTracing.LightingMode": 3},
    "half": {**WATER, R + "DownsampleFactor": 2},                   # a quarter of the rays
    "smooth": {**WATER, R + "MaxRoughnessToTrace": 0.1, R + "MaxRoughnessToTraceForFoliage": 0},  # only mirrors like water
}
# Clean series of 23 December 02:19: the rays themselves cost about 1 ms, the rest is the world prepared for them.
BASE = {**WATER, R + "DownsampleFactor": 2, R + "MaxRoughnessToTrace": 0.1, R + "MaxRoughnessToTraceForFoliage": 0}
VARIANTS |= {
    "base": BASE,
    "noskin": {**BASE, G + "SkeletalMeshes": 0},                          # people and creatures are not rebuilt every frame
    "near": {**BASE, "r.RayTracing.Culling.Radius": 10000, G + "InstancedStaticMeshes.CullClusterRadius": 5000},
    "angle": {**BASE, "r.RayTracing.Culling.Angle": 4, G + "InstancedStaticMeshes.CullAngle": 5},
    "noinst": {**BASE, G + "InstancedStaticMeshes": 0, G + "HierarchicalInstancedStaticMesh": 0},  # control: no trees at all
    "noland": {**BASE, G + "Landscape": 0},                               # control: no ground
    "mirror": {**BASE, R + "MaxRoughnessToTrace": 0.03},                  # nothing but water, if its own roughness lies below
    "third": {**BASE, R + "DownsampleFactor": 3},
    "nobucket": {**BASE, R + "HardwareRayTracing.BucketMaterials": 0},    # rays not sorted by material before the light is computed
    "nofar": {**BASE, R + "HardwareRayTracing.Retrace.FarField": 0},
    "idle": {**BASE, R + "HardwareRayTracing": 0},                        # control: the ray world is built, nobody shoots a ray
    "dry": {**BASE, "r.Water.SingleLayer.Reflection": 2},                 # control: the water does not shoot rays, the land may
    "noscreen": {R + "ScreenTraces": 0, R + "DistantScreenTraces": 0, R + "SampleSceneColorAtHit": 0},  # control: what the screen trace costs today
    "empty": {**BASE, G + "InstancedStaticMeshes": 0, G + "HierarchicalInstancedStaticMesh": 0, G + "Landscape": 0, G + "SkeletalMeshes": 0},
}
VARIANTS |= {
    # Why do the crowns of near trees miss in the water? One suspect each, on top of `water`.
    "surface": {**WATER, L + "HardwareRayTracing.LightingMode": 0},
    # Rays see the true Nanite meshes. The switch itself is made once by `true_meshes` while the rays are off.
    "leaves": {**WATER, R + "DownsampleFactor": 2, R + "MaxRoughnessToTrace": 0.1, R + "MaxRoughnessToTraceForFoliage": 0},
    # Never again in a running game: "nanite" {r.RayTracing.Nanite.Mode 1} and then "wpo2" {StaticMeshes.WPO 2} hung the
    # video driver on 23 December 02:13:24 (LiveKernelEvent 141, exit 3). Which of the two is not known.
    "twoside": {**WATER, L + "HardwareRayTracing.SkipTwoSidedHitDistance": 0, L + "HardwareRayTracing.SkipBackFaceHitDistance": 0},
    "nocull": {**WATER, "r.RayTracing.Culling": 0, G + "InstancedStaticMeshes.Culling": 0},
    "noinline": {**WATER, L + "HardwareRayTracing.Inline": 0},
}
# Far water is brown where a ray leaves the water under a coarse far copy of the ground and hits it from below. The game has a
# setting for a ray world that does not fit the picture: back faces within this distance do not count, 5 units by default.
BACK, TWO = L + "HardwareRayTracing.SkipBackFaceHitDistance", L + "HardwareRayTracing.SkipTwoSidedHitDistance"
VARIANTS |= {
    "back100": {**BASE, BACK: 100},
    "back1000": {**BASE, BACK: 1000},
    "back10000": {**BASE, BACK: 10000},
    "backtwo": {**BASE, BACK: 10000, TWO: 10000},                         # ground with a two-sided material too
    "sky": {**BASE, L + "HardwareRayTracing.LightingMode": 3},            # the light of the sky at the hit as well
}
# The true land stands in the ray world within the culling radius only, 300 m. Behind it rays hit the coarse brown far copies.
RADIUS, CLUSTER = "r.RayTracing.Culling.Radius", G + "InstancedStaticMeshes.CullClusterRadius"
VARIANTS |= {
    "far600": {**BASE, RADIUS: 60000},
    "far1300": {**BASE, RADIUS: 130000},                                  # as far as the true land is loaded
    "far1300i": {**BASE, RADIUS: 130000, CLUSTER: 60000},                 # trees and rocks farther as well
    # Work of the card moved beside the picture instead of before it. Only the times can tell whether that saves anything here.
    # 23 December 03:57 at the lake: 0.3 ms less, the picture is the same.
    "cheap": {**BASE, RADIUS: 130000, "r.RayTracing.AsyncBuild": 1, R + "AsyncCompute": 1},
    # In motion `cheap` stutters, frames up to 0.76 s in the flight of 23 December 04:04. By default the card builds everything new
    # in the same frame, and a piece of land again with every step of the hero. One limit against each.
    "land": {**BASE, RADIUS: 130000, "r.RayTracing.AsyncBuild": 1, R + "AsyncCompute": 1, G + "Landscape.FractionalLODUpdateThreshold": .5},
    "budget": {**BASE, RADIUS: 130000, "r.RayTracing.AsyncBuild": 1, R + "AsyncCompute": 1, G + "Landscape.FractionalLODUpdateThreshold": .5,
               G + "MaxBuiltPrimitivesPerFrame": 200000},
    # The light of the sky at the hit as well: trees in the water are darker than on the shore without it.
    "bright": {**BASE, RADIUS: 130000, "r.RayTracing.AsyncBuild": 1, R + "AsyncCompute": 1, L + "HardwareRayTracing.LightingMode": 3},
}
# 23 December 2026: the snow mountains stand in the lake with the screen trace and are missing with rays. The far copies of the land are in the
# ray world at any distance, so the ray may simply end before them. Lumen has a far world of its own for that, off in this game. With it near
# rays may no longer meet the far copies, then the true land would not have to reach out to 1300 m.
FAR, LONG = S + "FarField", L + "TraceDistanceScale"
LAND = VARIANTS["land"]
VARIANTS |= {
    "farworld": {**LAND, FAR: 1},
    "farworld300": {**LAND, FAR: 1, RADIUS: 30000},
    "long": {**LAND, LONG: 4},
    "wide": {**LAND, RADIUS: 300000},
    # 23 December 13:36, the Niben bridge, Nikolai's own place: `land` leaves the water brown from 660 m on and loses the far forest. `wide` takes the
    # brown away. Trees that look smaller than CullAngle, 2 degrees, about 700 m for a tree, stay out of the ray world.
    "wide_trees": {**LAND, RADIUS: 300000, CLUSTER: 150000},
    "wide_small": {**LAND, RADIUS: 300000, CLUSTER: 150000, G + "InstancedStaticMeshes.CullAngle": .5},
    "mid_small": {**LAND, RADIUS: 200000, CLUSTER: 150000, G + "InstancedStaticMeshes.CullAngle": .5},
    # With them the crowns stand in the water, cut off by a straight line: a near ray ends before the trees.
    "wide_long2": {**LAND, RADIUS: 300000, CLUSTER: 150000, G + "InstancedStaticMeshes.CullAngle": .5, LONG: 2},
    "wide_long4": {**LAND, RADIUS: 300000, CLUSTER: 150000, G + "InstancedStaticMeshes.CullAngle": .5, LONG: 4},
    # In motion wide_long4 costs 3.5 FPS more than `land` (flight of 13:49, 54.7 and 51.2). Fewer small trees, and the mountains beyond 3 km.
    "deg1": {**LAND, RADIUS: 300000, CLUSTER: 150000, G + "InstancedStaticMeshes.CullAngle": 1, LONG: 4},
    "far10": {**LAND, RADIUS: 1000000, CLUSTER: 150000, G + "InstancedStaticMeshes.CullAngle": 1, LONG: 4},
    "far10long": {**LAND, RADIUS: 1000000, CLUSTER: 150000, G + "InstancedStaticMeshes.CullAngle": 1, LONG: 14},
    # His question of 13:41: is the far mist in the water? No, a ray brings the colour of the tree only. The help text of SampleFog: «Sample the
    # fog contribution in Lumen tracing. Disabled by default.»
    "fog": {**LAND, RADIUS: 300000, CLUSTER: 150000, G + "InstancedStaticMeshes.CullAngle": .5, LONG: 4, L + "SampleFog": 1},
    "mid_long2": {**LAND, RADIUS: 200000, CLUSTER: 150000, G + "InstancedStaticMeshes.CullAngle": .5, LONG: 2},
}
NAMES += [L + "SampleFog", FAR, FAR + ".MaxTraceDistance", L + "AsyncCompute", L + "DiffuseIndirect.AsyncCompute", S + "Lighting.AsyncCompute", "r.RayTracing.AsyncBuild", "r.RayTracing.AllowInline",
          "r.RayTracing.AutoInstance", "r.RayTracing.DynamicGeometryLastRenderTimeUpdateDistance", "r.RayTracing.ExcludeTranslucent", "r.RayTracing.ExcludeSky",
          L + "HardwareRayTracing.SkipTwoSidedHitDistance", L + "HardwareRayTracing.SkipBackFaceHitDistance", "r.RayTracing.Nanite.CutError",
          "r.RayTracing.Nanite.MaxBuiltPrimitivesPerFrame", "r.RayTracing.Nanite.StreamOut.MaxNumVertices", "r.RayTracing.Nanite.StreamOut.MaxNumIndices",
          G + "MaxBuiltPrimitivesPerFrame", G + "Landscape.FractionalLODUpdateThreshold", "r.RayTracing.Nanite.MaxStagingBufferSizeMB"]
# How coarse the true meshes are and how many triangles of them the card builds in a frame. The buffers `StreamOut.Max…` of the same
# family do not listen in a running game. [TESTED: 2026-12-23 · testcases/reports/2026-12-23_komp_water_leaves.md]
N = "r.RayTracing.Nanite."
MESH = {"cut": N + "CutError", "built": N + "MaxBuiltPrimitivesPerFrame"}
ACTION = """actions.tempwater = function(arg)
 local pc=controller() pc:ExitVanityCamera() pc.PlayerCameraManager:StopVanityCameraTimer() pc.PlayerCameraManager:StopAllCameraShakes(true)
 local c,r=pc.PlayerCameraManager:GetCameraLocation(),pc.PlayerCameraManager:GetCameraRotation()
 local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary") local out={("%%.0f/%%.0f/%%.0f/%%.1f/%%.1f"):format(c.X,c.Y,c.Z,r.Yaw,r.Pitch)}
 for _,line in ipairs({%s}) do engineCommand(line) end
 for _,n in ipairs({%s}) do out[#out+1]=n.."="..tostring(k:GetConsoleVariableFloatValue(n)) end
 return table.concat(out," ") end"""


def quoted(rows):
    return ",".join('"%s"' % r for r in rows)


class Water(Live):
    def __init__(self, run):
        super().__init__(run)
        self.file = self.run / "water_stock.json"
        self.ready()  # not the load menu after the death of the hero
        self.view = None
        self.have = self.values()
        kept = json.loads(self.file.read_text()) if self.file.exists() else {}
        # A series that stopped halfway leaves its variant on. Taken for the stock state it made two series of 23 December void.
        assert kept or not any(abs(self.have[n] - v) < 1e-6 for n, v in NIGHT.items()), "the game is not in its stock state, restart it"
        self.stock = {**self.have, **kept}
        self.file.write_text(json.dumps(self.stock, indent=1))

    def values(self, sets=()):
        answer = self._with(ACTION % (quoted(sets), quoted(NAMES)), "tempwater", "")
        assert answer.startswith("OK "), answer
        view, *rows = answer[3:].split()
        now = [float(x) for x in view.split("/")]
        self.view = self.view or now
        assert all(abs(a - b) <= limit for a, b, limit in zip(now, self.view, (4, 4, 4, .8, .8))), f"the view moved: {self.view} -> {now}"
        return {n: float(v) for n, v in (p.split("=") for p in rows)}

    def use(self, variant):
        wanted, before = {**self.stock, **VARIANTS[variant]}, self.have
        sets = [f"{n} {wanted[n]:g}" for n in NAMES if abs(before[n] - wanted[n]) > 1e-6]
        self.say("variant", variant, "changes", len(sets))
        assert variant == "stock" or any(abs(self.stock[n] - v) > 1e-6 for n, v in VARIANTS[variant].items()), "this variant is the stock state"
        if not sets:
            return
        self.have = self.values(sets)
        wrong = {n: (self.have[n], wanted[n]) for n in NAMES if abs(self.have[n] - wanted[n]) > 1e-3}
        assert not wrong, wrong
        # Turning the rays on builds the ray scene, that takes seconds.
        rays = L + "HardwareRayTracing"
        time.sleep(9 if before[rays] != wanted[rays] else 4)

    def picture(self, label):
        """The whole 4K frame without loss, compressed later."""
        self.focus()
        path = self.run / (label + ".bmp")
        sp.run(["ffmpeg", "-v", "error", "-y", "-filter_complex",
                f"gfxcapture=hwnd={user.GetForegroundWindow()}:capture_cursor=0:max_framerate=60,hwdownload,format=bgra", "-frames:v", "1", str(path)],
               check=True, creationflags=sp.CREATE_NO_WINDOW)

    def look(self, label, box, variants):
        """Crops of one place of the 4K frame, one under the other's name on a sheet."""
        from PIL import Image, ImageDraw, ImageFont
        x, y, w, h = map(int, box.split(","))
        font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 40)
        (self.run / label).mkdir(exist_ok=True)
        cells = []
        for v in variants:
            self.use(v)
            time.sleep(2)
            self.picture("look")
            cell = Image.open(self.run / "look.bmp").convert("RGB").crop((x, y, x + w, y + h))
            ImageDraw.Draw(cell).text((14, 8), v, fill=(255, 230, 120), font=font, stroke_width=3, stroke_fill=(0, 0, 0))
            cell.save(self.run / label / (v + ".webp"), quality=95)  # at once, the driver may hang on the next one
            cells.append(cell)
        self.values()
        (self.run / "look.bmp").unlink()
        sheet = Image.new("RGB", (2 * w + 8, (len(cells) + 1) // 2 * (h + 8)))
        for i, cell in enumerate(cells):
            sheet.paste(cell, (i % 2 * (w + 8), i // 2 * (h + 8)))
        sheet.save(self.run / (label + ".webp"), quality=90)
        self.say("sheet", self.run / (label + ".webp"))

    def memory(self):
        return int(sp.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"], capture_output=True, text=True).stdout)

    def series(self, label, variants, seconds=6):
        rows = []
        for variant, turn in [(v, 1) for v in variants] + [(v, 2) for v in reversed(variants)]:
            self.use(variant)
            name = f"{label}_{variant}{turn}"
            r = self.measure(name, seconds)
            self.values()  # refuses when the view has moved during the sample
            rows.append(dict(variant=variant, gpu=r["MsGPUBusy"][1], frame=r["MsBetweenPresents"][1], p99=r["MsBetweenPresents"][2],
                             cpu=r["MsCPUBusy"][1], mb=self.memory()))
            if turn == 1:
                self.picture(name)
        (self.run / f"{label}_series.json").write_text(json.dumps(rows, indent=1))
        base = [r["gpu"] for r in rows if r["variant"] == variants[0]]
        for v in variants:
            a, b = [r for r in rows if r["variant"] == v]
            print(f"{v:9} gpu {a['gpu']:6.2f} {b['gpu']:6.2f} ms, over {variants[0]} {(a['gpu'] + b['gpu'] - sum(base)) / 2:+6.2f}"
                  f" · frame {a['frame']:6.2f} {b['frame']:6.2f} ms, fps {2000 / (a['frame'] + b['frame']):5.1f} · p99 {max(a['p99'], b['p99']):6.2f}"
                  f" · cpu {a['cpu']:5.2f} · card {a['mb']} MB")


def main(folder, step, *more):
    w = Water(folder)
    if step == "read":
        for n, v in w.have.items():
            print(f"{n} = {v:g}")
    elif step == "set":
        w.use(more[0])
    elif step == "true_meshes":
        # Off to on once, with the rays off, and never back before the exit of the game. From then on it belongs to the stock state.
        w.use("stock")
        # Without a limit the card builds every true mesh in one frame, probably what hung the driver. The value is that of
        # Rabbit's Real Lights and Landscapes, which gives Mode 1 to its players, research 84i.
        wanted = {"built": 43000, **{k: float(v) for k, v in (m.split("=") for m in more)}}
        w.stock |= {MESH[k]: v for k, v in wanted.items()} | {N + "Mode": 1}
        w.use("stock")
        w.file.write_text(json.dumps(w.stock, indent=1))  # only what the game has taken
        # Meshes that are built already keep their old shape until they are asked to change.
        print(scene.send("kcscmd", N + "ForceUpdateVisible 1"))
    elif step == "stock":
        w.use("stock")
    elif step == "series":
        try:
            w.series(more[0], more[1:])
        finally:
            w.use("stock")
    elif step == "look":
        try:
            w.look(more[0], more[1], more[2:])
        finally:
            w.use("stock")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(*sys.argv[1:])
