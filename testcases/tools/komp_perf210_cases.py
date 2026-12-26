"""Parts C and E of testcases/TC_komp_perf210.md beside an open game that is in front: one word one case. [NOT-TESTED]

  komp_perf210_cases.py <run folder> keys NAME=VALUE ...    settings of OblivionPerfFix through OblivionPerfFixCustom.ini, live, read back from its log. They stay: `keys` alone clears them
  komp_perf210_cases.py <run folder> clouds                 C4, the bridge with three arches, CloudEmptyLayerFix 1 0 0 1, 26 s each
  komp_perf210_cases.py <run folder> bow <label>            C5, a lake with a raised bow, WaterReflectionFogFix 1 0
  komp_perf210_cases.py <run folder> shade <label>          C7, trees in the lake under a closed sky, RayHitCloudShade 1 0 and the price
  komp_perf210_cases.py <run folder> night                  C8, a road at 23:00, the player menu closes, MenuCloseExposureFix 1 0 0 1
  komp_perf210_cases.py <run folder> loading                C3, two journeys and back, LoadingScreenKeepsMoving 1 0, how long the picture stood
  komp_perf210_cases.py <run folder> price <label>          C6 and E1, the frame time at the lake as the game stands now, 20 s, with a still

Every case writes <run folder>/<case>.json and stills or films beside it. The settings file is put back at the end of a case. The weather is held with `fw`, the hour is set
before every state. The states come in the order 1 0 0 1 where time could pass for the key.
"""
import json
from pathlib import Path
import re
import subprocess as sp
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import numpy as np  # noqa: E402
from komp_live import Live, scene  # noqa: E402

BIN = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
CUSTOM, LOG = BIN / "OblivionPerfFixCustom.ini", BIN / "OblivionPerfFix.log"
CLEAR, OVERCAST = "00038EEE", "00038EEC"
BRIDGE = (71400, -78500, 1100, 73, -7)
LAKE = (50241, -120029, 2235, -172, -7)
MOVE = """local x,y,z,yaw,pitch=arg:match("^(%S+) (%S+) (%S+) (%S+) (%S+)$") local pc=controller() local h=pc:K2_GetPawn()
 h:K2_SetActorLocation({X=tonumber(x),Y=tonumber(y),Z=tonumber(z)},false,{},true)
 h:K2_SetActorRotation({Pitch=0,Yaw=tonumber(yaw),Roll=0},true) pc:SetControlRotation({Pitch=tonumber(pitch),Yaw=tonumber(yaw),Roll=0})
 local p=h:K2_GetActorLocation() return ("%.0f %.0f %.0f"):format(p.X,p.Y,p.Z)"""
VALUES = """local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary") local o={}
 for n in arg:gmatch("%S+") do o[#o+1]=n.."="..("%.4g"):format(k:GetConsoleVariableFloatValue(n)) end return table.concat(o," ")"""
RAYS = "r.Lumen.HardwareRayTracing r.Lumen.Reflections.Allow r.Lumen.Reflections.ScreenTraces r.RayTracing.Nanite.Mode r.RayTracing.Nanite.CutError Altar.GraphicsOptions.EnableHardwareRaytracing"


class Case:
    def __init__(self, folder, name):
        self.g, self.name, self.found = Live(folder), name, []
        self.g.ready()
        self.g.no_idle_camera()
        self.first = CUSTOM.read_bytes()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        CUSTOM.write_bytes(self.first)
        scene.send("wcam", "stop")
        self.g.lua("controller():SetIgnoreLookInput(false) return 'free'")
        (self.g.run / (self.name + ".json")).write_text(json.dumps(self.found, indent=1), "utf8")

    def ask(self, body, arg=""):
        said = self.g.lua(body, arg)
        assert said.startswith("OK"), said
        return said[2:].strip()

    def keys(self, **wanted):
        """Written as a player writes them. The log has to name the new value, else the state was not there."""
        size = LOG.stat().st_size
        CUSTOM.write_text("[Fixes]\n" + "".join(f"{k}={v}\n" for k, v in wanted.items()), "utf8")
        time.sleep(4)
        with LOG.open("rb") as f:
            f.seek(size)
            new = [x for x in f.read().decode("utf8", "replace").splitlines() if re.search("|".join(wanted) + "|customini", x)]
        self.g.say("keys", wanted, *[x[24:230] for x in new[:4]])
        # A misspelt or dead key would pass for «no difference». Its own words are not known for every key, so the count of settings that came into force is asked.
        assert new, f"the log says nothing of {wanted}, the state is not proven"
        return new

    def sky(self, weather, hour):
        scene.send("kcscmd", "fw " + weather)
        time.sleep(1)
        self.g.say("hour", scene.send("whour", str(hour)))

    def camera(self, x, y, z, yaw, pitch):
        said = scene.send("wcam", f"{x} {y} {z} {yaw} {pitch}")
        assert "moved" in said, said

    def note(self, **row):
        self.found.append(row)
        self.g.say("RESULT", json.dumps(row))

    def light(self, film, box="iw:ih:0:0", size=(420, 78)):
        """Mean brightness of every frame inside a box of the film, 0 to 255, and the mean change of a pixel from frame to frame."""
        w, h = size
        raw = sp.run(["ffmpeg", "-v", "error", "-i", str(film), "-vf", f"crop={box},scale={w}:{h},format=gray", "-f", "rawvideo", "-"], check=True, capture_output=True).stdout
        a = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
        return a.mean((1, 2)), np.abs(np.diff(a, axis=0)).mean((1, 2))

    def film(self, label, seconds, do=None, at=2.0):
        run = self.g.record(label, seconds)
        if do:
            time.sleep(at)
            do()
        run.wait(seconds + 40)
        assert run.returncode == 0
        return self.g.run / (label + ".mp4")


def clouds(c):
    c.sky(CLEAR, 12)
    c.camera(*BRIDGE)
    time.sleep(25)
    for i, key in enumerate((1, 0, 0, 1)):
        said = c.keys(CloudEmptyLayerFix=key)
        scene.send("whour", "12")
        time.sleep(8)
        mean, change = c.light(c.film(f"clouds_{i}_{key}", 26), "iw*7/16:ih*0.143:iw*0.28:ih*0.013")
        step = np.abs(np.diff(mean))
        c.note(key=key, frames=len(mean), largest_step=round(float(step.max()), 3), p99_pixel_change=round(float(np.percentile(change, 99)), 3),
               steps_over_half=int((step > .5).sum()), log=said[-1][24:200] if said else "")


def to_lake(c):
    x, y, z, yaw, pitch = LAKE
    c.g.say("at", c.ask(MOVE, f"{x} {y} {z - 160} {yaw} {pitch}"))
    time.sleep(12)


def bow(c, label):
    """The bow is raised and held, the same view for both states. Straight behind the change a still each, twice."""
    c.sky(CLEAR, 8)
    to_lake(c)
    hold = """local pc=controller() local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_Attack.IA_Game_Combat_Attack")
 pc:SetIgnoreLookInput(true) local start,long=os.clock(),tonumber(arg)
 local function frame() if os.clock()-start>long or not valid(pc) then return end input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{}) ExecuteInGameThreadAfterFrames(1,frame) end
 frame() return "drawn" """
    c.note(rays=c.ask(VALUES, RAYS))
    c.ask(hold, "60")
    time.sleep(3)
    for i, key in enumerate((1, 0, 0, 1)):
        c.keys(WaterReflectionFogFix=key)
        time.sleep(3)
        c.g.still(f"bow_{label}_{i}_{key}", 3840)
        c.note(key=key, still=f"bow_{label}_{i}_{key}.webp")


def shade(c, label):
    c.sky(OVERCAST, 17)
    c.camera(*LAKE)
    time.sleep(25)
    c.note(rays=c.ask(VALUES, RAYS))
    for i, key in enumerate((1, 0, 0, 1)):
        c.keys(RayHitCloudShade=key)
        time.sleep(4)
        r = c.g.measure(f"shade_{label}_{i}_{key}", 10)
        c.g.still(f"shade_{label}_{i}_{key}", 3840)
        c.note(key=key, gpu_ms=r["MsGPUBusy"][1], frame_ms=r["MsBetweenPresents"][1])


def night(c):
    """The frame before the menu against the first seconds behind it."""
    from texts import MENU
    from run import CLOSE
    c.sky(CLEAR, 23)
    time.sleep(12)
    for i, key in enumerate((1, 0, 0, 1)):
        c.keys(MenuCloseExposureFix=key)
        scene.send("whour", "23")
        time.sleep(3)
        before, _ = c.light(c.film(f"night_{i}_{key}_before", 1))
        c.ask(MENU, "Inventory")
        time.sleep(6)
        said = []
        film = c.film(f"night_{i}_{key}", 7, lambda: said.append(c.ask(CLOSE)), 1.5)
        assert "no menu" not in said[0], said
        mean, change = c.light(film)
        cut = int(np.argmax(change[30:])) + 31          # the frame the world comes back
        assert change[cut - 1] > 5 * np.median(change[30:]), "no cut from the menu to the world in the film"
        level = float(before.mean())
        c.note(key=key, before=round(level, 2), cut_frame=cut,
               percent_off={f"{s:.1f}": round((float(mean[min(cut + int(s * 60), len(mean) - 1)]) / level - 1) * 100, 1) for s in (.1, .2, .4, .8, 1.5, 3)})


def loading(c):
    """The same two journeys with either value. A picture that equals the one before it stood still."""
    for i, key in enumerate((1, 0, 0, 1)):
        c.keys(LoadingScreenKeepsMoving=key)
        for name, place in (("bruma", "coc Bruma"), ("anvil", "coc AnvilMainGate")):
            film = c.film(f"loading_{i}_{key}_{name}", 26, lambda p=place: scene.send("kcscmd", p), 1.0)
            mean, change = c.light(film, size=(480, 270))
            still, longest, now = 0, 0, 0
            for d in change[60:]:
                now = now + 1 if d < .02 else 0
                still, longest = still + (d < .02), max(longest, now)
            c.note(key=key, place=name, stood_ms=round(still * 1000 / 60), longest_ms=round(longest * 1000 / 60), film=film.name)
            time.sleep(40)          # REMOTE.md: no command within 45 s of a travel


def price(c, label):
    c.sky(CLEAR, 17)
    c.camera(*LAKE)
    time.sleep(30)
    c.note(rays=c.ask(VALUES, RAYS))
    for i in range(2):
        r = c.g.measure(f"price_{label}_{i}", 20)
        c.note(gpu_ms=r["MsGPUBusy"], frame_ms=r["MsBetweenPresents"], fps=r["fps"], card_mb=int(sp.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                                                                                                      capture_output=True, text=True).stdout))
    c.g.still(f"price_{label}", 3840)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    sys.path[:0] = [str(HERE / "komp-mods045"), str(HERE / "komp-texts"), str(HERE / "komp-combat")]
    where, what, *more = sys.argv[1:]
    if what == "keys":
        case = Case(where, "keys")
        if more:
            case.keys(**dict(x.split("=") for x in more))
        else:
            CUSTOM.write_text("; no setting of our own\n", "utf8")
    else:
        with Case(where, "_".join([what, *more])) as case:
            {"clouds": clouds, "bow": bow, "shade": shade, "night": night, "loading": loading, "price": price}[what](case, *more)
