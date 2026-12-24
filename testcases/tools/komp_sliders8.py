"""Eight more numbers of the engine for the page of graphics, plan 166, last chapter, step 2: does the running game take the number, does one see it, what does a frame cost?
[NOT-TESTED in the game, walked against a pretended one on 24 December 2026]

  komp_sliders8.py open <lock name> <run>                      inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed
  komp_sliders8.py step <lock name> <run> <row>[,<row>...]     one or more rows of ROWS below, about a minute each
  komp_sliders8.py close <lock name> <run>
  komp_sliders8.py sheet <run> <row>                           the stills of a row side by side with the names of the ends, without the game

A row goes to its place, reads the number the game has, then takes own, low, high, own, low, high from one camera while the time of day stands still. A still and four seconds of
frames for each. The two stills of `own` differ by the wind alone, so their difference is the measure: an end that differs by no more shows nothing.
"""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
import komp_session as session  # noqa: E402
import turn  # noqa: E402
from komp_tour import Tour  # noqa: E402

WORK, WHO = KUMM / ".work/sliders8", os.environ.get("KOMP_SLIDERS_WHO", "kumm-sliders")
turn.WHO = WHO
# FOG is no number of the engine: the script of Dynamic Fog Control sets the start of the fog once in a minute of the game. The clock stands still here, so what is written stays.
FOG = "Fog.Distance"
READ = """
 local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary") local out={}
 for n in arg:gmatch("%S+") do out[#out+1]=n.."="..("%.6g"):format(n=="Fog.Distance" and (KompFog and KompFog.x or 1) or k:GetConsoleVariableFloatValue(n)) end
 return table.concat(out," ")
"""
WRITE = """
 local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
 local function fog(x)
  if not KompFog then
   KompFog={}
   for _,f in ipairs(FindAllOf("ExponentialHeightFogComponent") or {}) do if valid(f) then KompFog[#KompFog+1]={f,f.StartDistance,f.VolumetricFogStartDistance} end end
  end
  for _,e in ipairs(KompFog) do if valid(e[1]) then e[1].VolumetricFogStartDistance=e[3]*x e[1]:SetStartDistance(e[2]*x) end end
  KompFog.x=x if x==1 then KompFog=nil end
 end
 for n,v in arg:gmatch("(%S+)=(%S+)") do
  if n=="Fog.Distance" then fog(tonumber(v)) else k:ExecuteConsoleCommand(FindFirstOf("Engine"),n.." "..v,nil,true) end
 end
 return "written"
"""
# The eyes of the hero go round for four seconds, arg degrees a second. A still in between shows what the engine blurs.
TURN = """
 local pc=controller() local own=pc:GetControlRotation() local from=os.clock() local loop
 loop=LoopInGameThreadAfterFrames(1,function() local t=os.clock()-from
  if t>4 then CancelDelayedAction(loop) pc:SetControlRotation({Pitch=own.Pitch,Yaw=own.Yaw,Roll=0}) return end
  pc:SetControlRotation({Pitch=0,Yaw=own.Yaw+t*tonumber(arg),Roll=0}) end) return "turning"
"""
CLOUD = "r.VolumetricCloud."
# row: (the numbers with their low and high end, travel or None for the lake of the start, hour, weather, yaw and pitch of the camera, lift over the hero, the camera turns)
ROWS = {
    # One number a row, also where plan 166 names a pair: when one of the two does the work, no new kind of row is needed.
    "shrubs": ([("Foliage.CullDistanceScale", 0.4, 2)], None, 12, "clear", (0, -4), 120, 0),
    "particles": ([("r.EmitterSpawnRateScale", 0.125, 1)], "coc ICTalosPlazaDistrict03", 22, "clear", (0, 0), 120, 0),
    "niagara": ([("fx.Niagara.QualityLevel", 0, 4)], "coc ICTalosPlazaDistrict03", 22, "clear", (0, 0), 120, 0),
    "lamp_rays": ([("r.Shadow.Virtual.SMRT.RayCountLocal", 0, 16)], "coc WawnetInnTavern", 20, "clear", (0, -10), 120, 0),
    "lamp_samples": ([("r.Shadow.Virtual.SMRT.SamplesPerRayLocal", 1, 8)], "coc WawnetInnTavern", 20, "clear", (0, -10), 120, 0),
    "fog_pixels": ([("r.VolumetricFog.GridPixelSize", 16, 4)], None, 6, "fog", (0, 0), 120, 0),
    "fog_depth": ([("r.VolumetricFog.GridSizeZ", 64, 256)], None, 6, "fog", (0, 0), 120, 0),
    "fog_noon": ([(FOG, 0.25, 3)], None, 12, "clear", (0, 0), 200, 0),
    "fog_dawn": ([(FOG, 0.25, 3)], None, 6, "clear", (0, 0), 200, 0),
    "angle": ([("r.MaxAnisotropy", 0, 16)], "coc ICTalosPlazaDistrict03", 12, "clear", (0, -8), 60, 0),
    "angle_virtual": ([("r.VT.MaxAnisotropy", 1, 16)], "coc ICTalosPlazaDistrict03", 12, "clear", (0, -8), 60, 0),
    "blur": ([("r.MotionBlur.Scale", 0, 1)], None, 12, "clear", (0, -4), 120, 90),
    "clouds": ([(CLOUD + "ViewRaySampleMaxCount", 128, 1024)], None, 17, "cloudy", (0, 25), 200, 0),
    "cloud_shadows": ([(CLOUD + "Shadow.ViewRaySampleMaxCount", 20, 160)], None, 17, "cloudy", (0, 25), 200, 0),
}
WEATHER = {"clear": "00038EEE", "cloudy": "00038EF0", "fog": "00038EEF"}      # the names of the records in Oblivion.esm


class Sliders(Tour):
    def go(self, travel, hour, weather):
        if travel and getattr(self, "at", None) != travel:
            self.con(travel)
            time.sleep(25)
            self.g.ready()
            self.at = travel
        self.con(f"set gamehour to {hour}", f"fw {WEATHER[weather]}")
        time.sleep(6)

    def numbers_of(self, names):
        return dict(x.split("=") for x in self.g.ask(READ, " ".join(names)).split())

    def frames(self, label, seconds=4):
        """Frames of the window by PresentMon, no focus is asked for: the desktop of the game is a hidden one."""
        from komp_live import PRESENTMON
        import csv
        import statistics
        target = self.g.run / (label + ".csv")
        target.unlink(missing_ok=True)
        subprocess.run([str(PRESENTMON), "--process_id", str(self.g.pid), "--output_file", str(target), "--no_console_stats", "--session_name", "KOMP_SLIDERS", "--stop_existing_session",
                        "--timed", str(seconds), "--terminate_after_timed"], creationflags=subprocess.CREATE_NO_WINDOW, capture_output=True)
        rows = list(csv.DictReader(target.open(encoding="utf-8-sig"))) if target.exists() else []
        out = {}
        for key in ("MsBetweenPresents", "MsGPUBusy", "MsCPUBusy"):
            values = [float(r[key]) for r in rows if r.get(key) not in (None, "", "NA")]
            out[key] = round(statistics.median(values), 2) if values else None
        return out

    def sweep(self, name):
        numbers, travel, hour, weather, (yaw, pitch), up, turning = ROWS[name]
        self.go(travel, hour, weather)
        names = [n for n, _, _ in numbers]
        own = self.numbers_of(names)
        self.say("NOTE", name, "the game has", own)
        ends = {"own": own, "low": {n: a for n, a, _ in numbers}, "high": {n: b for n, _, b in numbers}}
        x, y, z = (float(v) for v in self.g.ask("local p=controller():K2_GetPawn():K2_GetActorLocation() return ('%.0f %.0f %.0f'):format(p.X,p.Y,p.Z)").split())
        table = []
        for n, end in enumerate(("own", "low", "high", "own", "low", "high")):
            label = f"{name}_{end}_{n // 3 + 1}"
            self.g.ask(WRITE, " ".join(f"{k}={v}" for k, v in ends[end].items()))
            time.sleep(1.5)
            taken = self.numbers_of(names)
            if not all(abs(float(taken[k]) - float(v)) < 1e-3 for k, v in ends[end].items()):
                self.say("NOTE", label, "the engine has", taken)
            if turning:
                self.g.ask(TURN, str(turning))
                time.sleep(1.5)
                self.g.still(label, 3840)
                time.sleep(3.5)
            else:
                self.look_from(label, x, y, z + up, self.ahead + yaw, pitch, 2)
            table.append({"end": end, "still": label, "has": taken, **self.frames(label)})
            self.say("COST", label, table[-1]["MsBetweenPresents"], "ms a frame, video card", table[-1]["MsGPUBusy"])
        if not turning:
            self.scene.send("wcam", "stop")
        self.g.ask(WRITE, " ".join(f"{k}={v}" for k, v in own.items()))
        back = self.numbers_of(names)
        seen = compare(self.g.run, name)
        (self.g.run / f"{name}.json").write_text(json.dumps({"own": own, "rows": table, "seen": seen}, indent=1), "utf8")
        self.check(f"{name}: the number of the game is back", back == own, back)
        self.say("SEE", name, "difference in the picture, of 255:", seen)


def compare(folder, name):
    """Mean difference of two stills and the share of pixels that differ by more than 12. The two `own` give the wind."""
    import numpy as np
    from PIL import Image

    def load(end, n):
        return np.asarray(Image.open(folder / f"{name}_{end}_{n}.webp").convert("L").resize((1920, 1080)), dtype=np.int16)

    def apart(a, b):
        d = np.abs(a - b)
        return round(float(d.mean()), 2), f"{100 * float((d > 12).mean()):.1f} %"
    return {"own and own": apart(load("own", 1), load("own", 2)), "low and low": apart(load("low", 1), load("low", 2)),
            "own and low": apart(load("own", 2), load("low", 2)), "own and high": apart(load("own", 2), load("high", 2)), "low and high": apart(load("low", 1), load("high", 1))}


def sheet(name, row):
    from PIL import Image, ImageDraw, ImageFont
    folder = WORK / "runs" / name
    known = json.loads((folder / f"{row}.json").read_text("utf8"))
    out = Image.new("RGB", (1920 * 3 + 40, 1080))
    for i, end in enumerate(("low", "own", "high")):
        cell = Image.open(folder / f"{row}_{end}_1.webp").convert("RGB").resize((1920, 1080))
        values = next(r["has"] for r in known["rows"] if r["end"] == end)
        ImageDraw.Draw(cell).text((30, 20), end + "  " + "  ".join(values.values()), fill=(255, 230, 120), font=ImageFont.truetype("arial.ttf", 54), stroke_width=4, stroke_fill=(0, 0, 0))
        out.paste(cell, (i * 1940, 0))
    out.save(folder / f"{row}_sheet.webp", quality=90)
    print(folder / f"{row}_sheet.webp")


def begin(name):
    folder, language = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]
    session.start(folder, WHO, turn.SAVES["full", language], language)
    run = Sliders(folder)
    run.g.ready()
    run.god(True)
    run.calm(True)
    run.con("set timescale to 0")
    session.say("RESULT", name, "the game is open")


def inside(name, rows):
    run = Sliders(WORK / "runs" / name)
    run.ahead = float(run.g.ask("return controller():GetControlRotation().Yaw"))
    for row in rows.split(","):
        assert row in ROWS, f"{row} is none of {tuple(ROWS)}"
        run.case(row, lambda row=row: run.sweep(row))
    session.say("RESULT", name, "FAILED: " + "; ".join(run.bad) if run.bad else "nothing failed")


def hidden(who, name, label, *words, join=False):
    os.environ["KOMP_SLIDERS_WHO"] = turn.WHO = who
    turn.mine()
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    output = WORK / f"{name}_{label}.out"
    code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), *(("--join", who) if join else ()), str(output), sys.executable, "-B", "-X", "utf8",
                           __file__, *words]).returncode
    print("\n".join(x[:500] for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE|NOTE|COST|RESULT) |Traceback|Error:|GONE", x)), "\nexit", code, flush=True)


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    if step == "open":
        assert not session.running(), "a game is open"
        assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
        hidden(rest[0], rest[1], "open", "begin", rest[1])
    elif step == "step":
        hidden(rest[0], rest[1], rest[2].split(",")[0], "inside", rest[1], rest[2], join=True)
    elif step == "close":
        hidden(rest[0], rest[1], "close", "end", rest[1], join=True)
    elif step == "sheet":
        sheet(*rest)
    elif step == "begin":
        begin(rest[0])
    elif step == "inside":
        inside(*rest)
    elif step == "end":
        session.stop(WORK / "runs" / rest[0])
    else:
        raise SystemExit(__doc__)
