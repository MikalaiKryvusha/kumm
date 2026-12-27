"""Tests of the stage of film 4 without the game: the geometry, the limits of the dry run with planted faults, the captions, and the Lua of a take played against stand-ins of the engine.

  python -B -X utf8 test_stage.py
"""
import ast
import copy
import math
from pathlib import Path
import subprocess as sp
import tempfile
import unittest
from unittest import mock

import stage

_, ROWS = stage.shots()
FAKE = """
local log=io.open("LOG","w")
local L={X=1000,Y=2000,Z=590}
local function thing(t) return setmetatable(t or {},{__index=function() return function() end end}) end
local lens local cam=thing{CameraComponent=thing{PostProcessSettings={},SetFieldOfView=function(_,v) lens=v end}}
local dilation=1 local eye,look
cam.K2_SetActorLocationAndRotation=function(_,a,b) eye,look=a,b end
local gs=thing{SetGlobalTimeDilation=function(_,_,v) dilation=v end,BeginDeferredActorSpawnFromClass=function() return cam end}
local hero=thing{K2_GetActorLocation=function() return L end}
local R={Pitch=0,Yaw=YAW,Roll=0}
local pc=thing{K2_GetPawn=function() return hero end,GetControlRotation=function() return R end,SetControlRotation=function(_,r) R=r end}
function controller() return pc end
function valid(x) return x~=nil and x~=false and not rawget(x,"dead") end
local forward,cast={}, {}
function StaticFindObject(n) if n:find("GameplayStatics") then return gs elseif n:find("MovementForward") then return forward elseif n:find("Combat_Cast") then return cast else return thing{} end end
function FindAllOf() return {} end
local walked,casts,keyed=false,0,nil
function FindFirstOf() return thing{InjectInputVectorForAction=function(_,a) if a==forward then walked=true elseif a==cast then casts=casts+1 end end} end
"""
LOOP = """
for n=1,FRAMES do walked=false each(n) if casts>0 and not keyed then keyed=n end
 if walked then local a=math.rad(R.Yaw) L.X=L.X+math.cos(a)*6*dilation L.Y=L.Y+math.sin(a)*6*dilation end
 log:write(("%d %.4f %.4f %.4f %.4f %.4f %.4f %.4f %.4f %.4f %d %d\\n"):format(n,eye.X,eye.Y,eye.Z,look.Pitch,look.Yaw,lens,dilation,L.X,L.Y,casts,keyed or 0)) end log:close()
"""
# A hand that lights up at frame 40, a projectile from frame 84 on that flies 50 units a frame and dies after 90 of them. STUCK: it answers one place for ever.
FLIGHT = """
local n0,shown=0,{} local hand=thing{GetFullName=function() return "BP_Spell_Casting_C x" end}
local bolt=thing{GetFullName=function() return "BP_Spell_Projectile_C y" end} local way=0
bolt.K2_GetActorLocation=function() return {X=STUCK and 5 or way,Y=0,Z=0} end
function FindAllOf() return shown end
"""


def lua(text):
    run = sp.run(["lua", "-"], input=text, capture_output=True, text=True, encoding="utf-8")
    assert run.returncode == 0, run.stderr


def folder():
    return tempfile.TemporaryDirectory(dir=stage.KUMM / ".work/tmp")


def play(shot, yaw=0.0):
    """The Lua of the take, frame by frame, with a hero that walks when the key is pressed."""
    with folder() as where:
        way, log = Path(where) / "track.txt", Path(where) / "log.txt"
        stage.write(shot, way)
        lua(FAKE.replace("LOG", log.as_posix()).replace("YAW", str(yaw)) + stage.lua(shot, way) + LOOP.replace("FRAMES", str(len(stage.track(shot)))))
        return [list(map(float, line.split())) for line in log.read_text().splitlines()]


def fly(stuck="false", obeys="dilation"):
    """The probe of the slow world. obeys: what the projectile multiplies its step with."""
    with folder() as where:
        log = Path(where) / "probe.txt"
        lua(FAKE.replace("LOG", (Path(where) / "unused.txt").as_posix()).replace("YAW", "0") + FLIGHT.replace("STUCK", stuck) + stage.PROBE.replace("LOG", log.as_posix()).replace("FRAMES", "200")
            + f"for n=1,200 do if n==40 then shown={{hand}} end if n==84 then shown={{hand,bolt}} end each(n) if n>=84 then way=way+50*{obeys} end if way>4500 then bolt.dead=true end end")
        return stage.verdict(log.read_text("utf-8"))


class Geometry(unittest.TestCase):
    def test_every_shot_is_sound(self):
        self.assertEqual(24, sum("camera" in s for s in ROWS.values()))
        for shot in ROWS.values():
            for key in ("discover", "first", "last", "reason", "reject", "place", "bars", "launch"):
                self.assertTrue(key in shot, (shot["id"], key))
            for camera in [shot[k] for k in ("camera",) if k in shot] + shot.get("scout", []):
                one = dict(shot, camera=camera)
                self.assertEqual([], stage.judge(one, stage.track(one))[0], shot["id"])

    def test_bars_follow_each_other(self):
        at = 1
        for shot in ROWS.values():
            self.assertEqual(at, shot["bars"][0], shot["id"])
            at += shot["bars"][1]
        self.assertEqual(34, at)

    def test_spare_shots_are_sound_and_stay_out_of_the_cut(self):
        every = stage.choice()[1]
        spare = [s for key, s in every.items() if key not in ROWS]
        self.assertEqual(len(ROWS) + len(spare), len(every))
        self.assertTrue(spare)
        for shot in spare:
            for camera in [shot["camera"], *shot.get("scout", [])]:
                one = dict(shot, camera=camera)
                self.assertEqual([], stage.judge(one, stage.track(one))[0], shot["id"])

    def test_street_looks_along_the_lamps(self):
        a, b = (21242, 61875, 3772), (23964, 64686, 4200)
        shot = dict(stage.choice()[1]["t04"], camera=dict(stage.choice()[1]["t04"]["camera"], a=a, b=b, side=[0, 0], look_high=13))
        row = stage.track(shot)[stage.front(shot)]
        self.assertAlmostEqual(math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) - 90, row[5], delta=.5)
        self.assertGreater(row[4], 0)

    def test_orbit_stands_where_it_says(self):
        eye, _ = stage.pose({"kind": "orbit", "around": [0, 0, 0], "far": [10, 10], "turn": [90, 90], "high": [0, 0], "look_up": 0}, 0)
        self.assertAlmostEqual(699.9, eye[0], delta=.1)         # 90 degrees is east, the positive x of the game
        self.assertAlmostEqual(0, eye[1], delta=.1)

    def test_the_three_march(self):
        """glide: at the first cut on the first point, at the last on the second. walk: pushed on every frame towards its yaw. The land of the game turns y round."""
        with folder() as where:
            way, log = Path(where) / "track.txt", Path(where) / "log.txt"
            shot = dict(ROWS["s13"], mages=["ff0000aa", "ff0000bb", "ff0000cc"], march=[[1, "glide", [100, 200, 300], [170, 340, 300]], [2, "walk", 90, .5]])
            stage.write(shot, way)
            frames = len(stage.track(shot))
            lua(FAKE.replace("LOG", (Path(where) / "unused.txt").as_posix()).replace("YAW", "0") + """
local pushed,where={},{} local function pawn(id) return thing{ActorValuesPairingComponent=thing{ObjectRefComponent=thing{FormIDInstance=id}},
 AddMovementInput=function(_,v,k) pushed[#pushed+1]={v.X,v.Y,k} end,K2_SetActorLocation=function(_,v) where[#where+1]=v end} end
function FindAllOf(k) return k=="VPairedPawn" and {pawn(0xff0000aa),pawn(0xff0000bb)} or {} end
""" + stage.lua(shot, way) + f"for n=1,{frames} do each(n) end local f=io.open('{log.as_posix()}','w') f:write(#pushed,' ',pushed[1][1],' ',pushed[1][2],' ',pushed[1][3],' ',#where) "
                + f"for _,n in ipairs({{{stage.front(shot) + 1},{stage.front(shot) + 1 + stage.length(shot)}}}) do f:write(' ',where[n].X,' ',where[n].Y) end f:close()")
            got = list(map(float, log.read_text().split()))
        self.assertEqual([frames, frames], [got[0], got[4]])
        for a, b in zip([1, 0, .5, 100 * stage.UNREAL, -200 * stage.UNREAL, 170 * stage.UNREAL, -340 * stage.UNREAL], got[1:4] + got[5:]):
            self.assertAlmostEqual(a, b, delta=.01)

    def test_a_man_walks_his_path(self):
        """path: he is on his way before the first cut, turns two degrees a frame at most, comes to his last point and stands. Red when he glides, jumps or walks on."""
        with folder() as where:
            way = Path(where) / "track.txt"
            shot = dict(ROWS["s13"], seconds=[0, 8], mages=["ff0000aa"], march=[[1, "path", 1, [[600, 0], [600, 500]]]])
            stage.write(shot, way)
            frames = len(stage.track(shot))
            lua(FAKE.replace("LOG", (Path(where) / "unused.txt").as_posix()).replace("YAW", "0") + """
local here,yaw={X=0,Y=0,Z=0},0
local man=thing{ActorValuesPairingComponent=thing{ObjectRefComponent=thing{FormIDInstance=0xff0000aa}},K2_GetActorLocation=function() return here end,K2_GetActorRotation=function() return {Yaw=yaw} end,
 AddMovementInput=function(_,v,k) here={X=here.X+v.X*k*8,Y=here.Y+v.Y*k*8,Z=0} end,K2_SetActorRotation=function(_,r) yaw=r.Yaw end}
function FindAllOf(k) return k=="VPairedPawn" and {man} or {} end
""" + stage.lua(shot, way) + f"for n=1,{frames} do each(n) end")
            rows = [line.split() for line in (Path(where) / "track_people.txt").read_text().splitlines()]
        spots = [tuple(map(float, r[2:4])) for r in rows]
        yaws = [float(r[5]) for r in rows]
        self.assertEqual("ff0000aa", rows[0][1])
        self.assertLess(math.dist(spots[-1], (600, 500)), 70)
        self.assertEqual(spots[-1], spots[-2])
        self.assertTrue(all(math.dist(a, b) <= 57 for a, b in zip(spots, spots[1:])))
        self.assertTrue(all(abs(b - a) <= 20.5 for a, b in zip(yaws, yaws[1:])))

    def test_a_jerk_and_a_pop_are_named(self):
        """A picture that slides 2 pixels a frame: calm it names nothing, with a leap of 9 pixels at frame 40 and a light at frame 70 it names those two."""
        import subprocess
        import numpy as np
        import motion
        rng = np.random.default_rng(4)
        land = np.kron(rng.integers(30, 220, (34, 120)), np.ones((8, 8))).astype(np.uint8)
        with folder() as where:
            for bad in (False, True):
                at, rows = 0, []
                for n in range(100):
                    at += 11 if bad and n == 40 else 2
                    one = land[:270, at:at + 480].copy()
                    if bad and n == 70:
                        one[60:180, 100:300] = 255
                    rows.append(one.tobytes())
                clip = Path(where) / f"clip{bad}.mp4"
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "480x270", "-r", "60", "-i", "-", "-c:v", "libx264", "-crf", "8", "-pix_fmt", "yuv420p", str(clip)],
                               input=b"".join(rows), check=True)
                jerks, pops, said = motion.measure(clip)
                if bad:
                    self.assertIn(40, jerks)
                    self.assertIn(70, pops)
                else:
                    self.assertEqual(([], []), (jerks, pops))
                    self.assertAlmostEqual(2 / 480 * 100 * 60, said["per cent of the width a second"], delta=2)

    def test_the_twelfth_is_not_the_first(self):
        """The gate lets fourteen daedra go one by one: @12 has to become the twelfth number, not the first one with a 2 behind it. Every line of the shot finds its own."""
        import json
        shot = stage.choice()[1]["pG"]
        with folder() as where:
            refs = [f"ff0009{n:02x}" for n in range(1, len(shot["people"]) + 1)]
            (Path(where) / "mages.json").write_text(json.dumps(refs))
            said = stage.named(shot, where)["say"]
        self.assertEqual(len(shot["say"]), len(said))
        for (_, before), (_, after) in zip(shot["say"], said):
            number, order = before[1:].split(".", 1)
            self.assertEqual(f'"{refs[int(number) - 1]}".{order}', after)
        held = [n for n, person in enumerate(shot["people"], 1) if person["yaw"] == 180]
        self.assertEqual(held, sorted({int(line[1:].split(".")[0]) for _, line in shot["say"]}))

    def test_everybody_goes_back_to_his_mark(self):
        """Behind a take one of three is dead, one was held, one not. The dead one stands up first, the held one is held again before he is moved, the third is not held."""
        import people
        marks = [{"at": [1, 2, 3], "yaw": 180, "held": True}, {"at": [4, 5, 6], "yaw": 90, "held": True}, {"at": [7, 8, 9], "yaw": 0}]
        where = "ff000001 at 9 9 9 looks 3, alive, BP_Scamp_C; ff000002 at 9 9 9 looks 3, dead, BP_Clannfear_C; ff000003 at 9 9 9 looks 3, alive, BP_Courier_C"
        lines = people.back(["ff000001", "ff000002", "ff000003"], marks, where)
        self.assertEqual(['"ff000002".resurrect 1'], [line for line in lines if "resurrect" in line])
        second = [line.split(".")[1] for line in lines if "ff000002" in line]
        self.assertEqual(["resurrect 1", "stopcombat", "setrestrained 1", "setpos x 4", "setpos y 5", "setpos z 6", "setangle z 90", "setalert 1"], second)
        self.assertEqual(["stopcombat", "setpos x 7", "setpos y 8", "setpos z 9", "setangle z 0"], [line.split(".")[1] for line in lines if "ff000003" in line])

    def test_a_take_nobody_has_watched_move_does_not_count(self):
        """Two words out of two files, both yes and both long enough. A REJECTED of the stand stays a no whatever they say."""
        import json
        import animatic
        import master
        kept, place = animatic.chosen, master.SEEN
        good = "yes " + "w" * 60
        try:
            for verdict, claude, codex, holes in (("", None, None, 24), ("", good, None, 24), ("", good, "no " + "w" * 60, 24), ("", "yes fine", "yes fine", 24), ("REJECTED, a window", good, good, 24), ("", good, good, 0)):
                with folder() as where:
                    take, master.SEEN = Path(where) / "s99_01.mp4", Path(where)
                    take.with_suffix(".json").write_text(json.dumps({"verdict": verdict}), "utf-8")
                    for who, word in (("claude", claude), ("codex", codex)):
                        if word:
                            (Path(where) / f"s99_01_{who}.txt").write_text(word, "utf-8")
                    animatic.chosen = lambda key: (take, 0)
                    self.assertEqual(holes, len(master.missing()), (verdict, claude, codex))
        finally:
            animatic.chosen, master.SEEN = kept, place

    def test_the_sounds_are_there_and_belong_to_shots(self):
        """Every name of the mix stands in the archives of the game, and each starts inside its shot in both recordings."""
        import mix
        counters = {}
        for music in ("theme", "live"):
            for shot, at, name, level, more in mix.SOUNDS:
                self.assertIn(mix.named(counters, name), mix.archive(), name)
                long = stage.seconds(ROWS[shot], music)[1]
                self.assertTrue(0 <= (float(at) * stage.length(ROWS[shot]) / 60 if isinstance(at, str) else at) < long, (music, shot, name))
                self.assertLessEqual(level, 2, name)
                self.assertFalse(set(more) - {"long", "fade", "fx", "pan", "over", "to"}, name)
        self.assertEqual(set(), set(mix.TRIM) - set(ROWS))

    def test_points_are_reached_at_the_cuts(self):
        shot = ROWS["s07"]
        rows, lead = stage.track(shot), stage.front(shot)
        for k, point in ((lead, shot["camera"]["points"][0]), (lead + stage.length(shot) - 1, shot["camera"]["points"][-1])):
            for a, b in zip(rows[k][1:4], stage.unreal(point)):
                self.assertAlmostEqual(a, b, delta=.01)

    def test_nothing_is_proved(self):
        """[OWNER] 27 December 2026 12:40 Minsk, of the pairs with the original game: they are an excuse and not epic. No pair, no words in the corner, no journey into the game without the pack."""
        for shot in ROWS.values():
            self.assertFalse({"pair", "same_as", "tag", "tag_en"} & set(shot), shot["id"])
            self.assertNotEqual("L0", shot["launch"], shot["id"])

    def test_faults_are_found(self):
        def broken(**change):
            shot = copy.deepcopy(stage.choice()[1]["t18"])
            shot["camera"].update({k: v for k, v in change.items() if k != "pace"})
            if "pace" in change:
                shot["pace"] = change["pace"]
            return " ".join(stage.judge(shot, stage.track(shot))[0])
        self.assertIn("flies", broken(far=[300, 20]))
        self.assertIn("turns", broken(turn=[0, 300]))
        self.assertIn("lens", broken(fov=[80, 130]))
        self.assertIn("speed of the world", broken(pace=[[0, 1], [1, .01]]))
        rows = stage.track(stage.choice()[1]["t18"])
        rows[60][1] += 40
        self.assertIn("jerk", " ".join(stage.judge(stage.choice()[1]["t18"], rows)[0]))
        self.assertIn("frames instead of", " ".join(stage.judge(stage.choice()[1]["t18"], rows[:-1])[0]))


class Ready(unittest.TestCase):
    """What `ready` says to the console for the weather, without a game."""

    def said(self, *views, **more):
        """The lines of the last of several views in one run, or of one view with `more` in it."""
        lines, place = [], [0, 0, 0]

        class G:
            def __init__(self, where):
                self.run, self.drawn = Path(where), False

            def press(self, action, frames):
                self.drawn = not self.drawn
                lines.append("the key of the weapon")

            def ask(self, code, arg=""):
                if code == stage.SKY:
                    return "17.9 storm:1.00"
                if code == stage.DRAWN:
                    return str(self.drawn).lower()
                if code == "MOVE":
                    place[:] = [float(v) for v in arg.split()[:3]]
                    return "true"
                return " ".join(map(str, place)) if code == stage.WHERE else "no window"

        class R:
            def __init__(self, where):
                self.g = G(where)

            def con(self, *words):
                lines.extend(words)
            calm = travel = quiet = lambda self, *a: None

        class F:
            MOVE = "MOVE"
        shot = {"id": "x", "world": "Tamriel", "hero": {"at": [1, 2, 3], "yaw": 0}, "hour": 17.813, "weather": "gate", **more}
        with tempfile.TemporaryDirectory() as where, mock.patch.object(stage.time, "sleep"), mock.patch.object(stage, "solid"), mock.patch("builtins.print"):
            world = R(where)
            for view in views or [{}]:
                lines.clear()
                view = dict(view)
                outer = {k: view.pop(k) for k in ("hour", "weather", "world") if k in view}
                stage.ready(world, F, shot | outer | {"hero": shot["hero"] | view}, stage.shots()[0], None)
        return lines

    def test_a_storm_gets_hours_and_the_hour_comes_back(self):
        lines = self.said(settle=600)
        at = lines.index("fw 000836D5 1")
        self.assertEqual("set gamehour to 16.313", lines[at - 1])
        self.assertEqual(["set timescale to 600", "set timescale to 0"], lines[at + 1:at + 3])
        self.assertFalse([line for line in lines[at:] if "gamehour" in line])           # set back behind the storm it goes out

    def test_the_hood_comes_off_for_one_view_and_goes_on_again(self):
        hood = {"off": ["00064FE3"]}
        clothes = lambda *views: [line for line in self.said(*views) if "00064FE3" in line]
        self.assertEqual(["player.unequipitem 00064FE3"], clothes(hood))
        self.assertEqual([], clothes(hood, hood))
        self.assertEqual(["player.equipitem 00064FE3"], clothes(hood, {}))
        self.assertEqual([], clothes(hood, {}, {}))

    def test_the_blade_of_a_fight_is_put_away_for_the_next_view(self):
        """He draws once, a second fight does not press the key again, the view behind it presses it once and takes the blade out of his hands, the one behind that says nothing of it."""
        fight, word = {"arm": ["00035E70"]}, "the key of the weapon"
        said = lambda *views: [line for line in self.said(*views) if line == word or "00035E70" in line]
        draw = ["player.additem 00035E70 1", "player.equipitem 00035E70"]
        self.assertEqual([*draw, word], said(fight))
        self.assertEqual(draw, said(fight, fight))
        self.assertEqual([word, "player.unequipitem 00035E70"], said(fight, {}))
        self.assertEqual([], said(fight, {}, {}))

    def test_the_same_sky_is_not_waited_for_twice(self):
        """Same place, hour and weather: no word about the weather. Another hour, another weather, a journey of 100 m or into another world: it is called again."""
        calls = lambda *views: [line for line in self.said(*views) if line.startswith("fw")]
        self.assertFalse([line for line in self.said({}, {}) if "gamehour" in line])           # the hour said anew would put the storm out
        self.assertEqual(1, len(calls({})))
        self.assertEqual([], calls({}, {}))
        self.assertEqual([], calls({}, {"at": [1 + 20 * stage.METRE, 2, 3]}))
        for other in ({"hour": 9}, {"weather": "clear"}, {"at": [1 + 100 * stage.METRE, 2, 3]}, {"world": "ChorrolWorld"}):
            self.assertEqual(1, len(calls({}, other)), other)

    def test_without_settle_the_weather_comes_as_before(self):
        lines = self.said()
        at = lines.index("set timescale to 10")
        self.assertEqual(lines[at + 1:at + 3], ["fw 000836D5", "set timescale to 0"])


class Played(unittest.TestCase):
    def test_camera_and_clock_go_by_the_track(self):
        shot = dict(ROWS["s27"], pace=ROWS["s28"]["pace"])
        rows, log = stage.track(shot), play(shot)
        self.assertEqual(len(rows), len(log))
        for row, seen in zip(rows, log):
            for a, b in zip(row[1:6] + row[-2:], seen[1:8]):
                self.assertAlmostEqual(a, b, delta=.001)
        self.assertAlmostEqual(.1, min(r[7] for r in log), delta=.0006)

    def test_spell_leaves_the_hand_at_its_part_of_the_shot(self):
        for name in ("s10", "s24", "s28"):
            shot = ROWS[name]
            log = play(shot)
            self.assertEqual(4, log[-1][10])                    # the key is held for four frames, once
            flies = log[-1][11] + shot["hero"].get("lead", stage.CAST) - stage.front(shot) - 1
            self.assertAlmostEqual(shot["hero"]["cast"] * stage.length(shot), flies, delta=.51)
            self.assertGreater(log[-1][11], stage.HANDLE)

    def test_the_blow_falls_at_its_part_and_he_faces_his_foe(self):
        """Two blows, each key held for four frames. The foe stands at 90 degrees of the engine: he turns to him and stays."""
        shot = copy.deepcopy(ROWS["s27"])
        shot.pop("say")
        shot["hero"].update(strike=[.2, .7], face=2)
        shot["mages"] = ["ff000001", "ff000002"]
        world = """
local function pawn(id,x,y) return thing{ActorValuesPairingComponent=thing{ObjectRefComponent=thing{FormIDInstance=id}},K2_GetActorLocation=function() return {X=x,Y=y,Z=590} end} end
local PAWNS={pawn(0xff000001,9000,2000),pawn(0xff000002,1000,9000)} function FindAllOf(k) return k=="VPairedPawn" and PAWNS or {} end
local KEY={} local find=StaticFindObject function StaticFindObject(n) if n:find("Combat_Attack") then return KEY end return find(n) end
local down=false function FindFirstOf() return thing{InjectInputVectorForAction=function(_,a) if a==KEY then down=true end end} end
"""
        with folder() as where:
            way, log = Path(where) / "track.txt", Path(where) / "log.txt"
            stage.write(shot, way)
            frames = len(stage.track(shot))
            lua(FAKE.replace("LOG", (Path(where) / "unused.txt").as_posix()).replace("YAW", "0") + world + stage.lua(shot, way)
                + f"local out=io.open('{log.as_posix()}','w') for n=1,{frames} do down=false each(n) out:write(('%d %d %.1f\\n'):format(n,down and 1 or 0,R.Yaw)) end out:close()")
            seen = [list(map(float, line.split())) for line in log.read_text().splitlines()]
        first = [stage.front(shot) + 1 + round(part * stage.length(shot)) for part in (.2, .7)]
        self.assertEqual([n + i for n in first for i in range(4)], [int(r[0]) for r in seen if r[1]])
        self.assertEqual(90, seen[-1][2])
        self.assertTrue(all(abs(b[2] - a[2]) <= 6.01 for a, b in zip(seen, seen[1:])))

    def test_his_look_rises_at_its_frames(self):
        """Down until frame 78 of the shot, up by frame 102, never back: the word of the Emperor falls between them."""
        shot = copy.deepcopy(stage.choice()[1]["pVb"])
        long = stage.length(shot)
        shot["hero"]["gaze"] = [[0, -18, -10], [78 / long, -18, -10], [102 / long, 0, 32]]
        with folder() as where:
            way, log = Path(where) / "track.txt", Path(where) / "log.txt"
            stage.write(shot, way)
            frames = len(stage.track(shot))
            lua(FAKE.replace("LOG", (Path(where) / "unused.txt").as_posix()).replace("YAW", "5") + stage.lua(shot, way)
                + f"local out=io.open('{log.as_posix()}','w') for n=1,{frames} do each(n) out:write(('%.2f %.2f\\n'):format(R.Pitch,R.Yaw)) end out:close()")
            seen = [tuple(map(float, line.split())) for line in log.read_text().splitlines()][stage.front(shot):]
        self.assertEqual({(-18, -5)}, set(seen[:79]))
        self.assertEqual({(0, 37)}, set(seen[102:]))
        self.assertTrue(all(b[0] >= a[0] for a, b in zip(seen, seen[1:])))

    def test_no_blow_at_a_dead_foe_and_his_death_is_written_down(self):
        """The foe dies at frame 100, before the second blow: the key goes down once, the file names the frame and the man, the other one lives on."""
        shot = copy.deepcopy(ROWS["s27"])
        shot.pop("say")
        shot["hero"].update(strike=[.2, .7], face=2)
        shot.update(mages=["ff000001", "ff000002"], people=[{}, {}])
        world = """
local now=0
local function pawn(id,dies) return thing{ActorValuesPairingComponent=thing{ObjectRefComponent=thing{FormIDInstance=id}},K2_GetActorLocation=function() return {X=1000,Y=9000,Z=590} end,IsDead=function() return now>=dies end} end
local PAWNS={pawn(0xff000001,99999),pawn(0xff000002,100)} function FindAllOf(k) return k=="VPairedPawn" and PAWNS or {} end
local KEY={} local find=StaticFindObject function StaticFindObject(n) if n:find("Combat_Attack") then return KEY end return find(n) end
local down=false function FindFirstOf() return thing{InjectInputVectorForAction=function(_,a) if a==KEY then down=true end end} end
"""
        with folder() as where:
            way, log = Path(where) / "track.txt", Path(where) / "log.txt"
            stage.write(shot, way)
            frames = len(stage.track(shot))
            lua(FAKE.replace("LOG", (Path(where) / "unused.txt").as_posix()).replace("YAW", "0") + world + stage.lua(shot, way)
                + f"local out=io.open('{log.as_posix()}','w') for n=1,{frames} do now=n down=false each(n) if down then out:write(n..'\\n') end end out:close()")
            pressed = [int(line) for line in log.read_text().split()]
            deaths = (Path(where) / "track_deaths.txt").read_text().split()
        first = stage.front(shot) + 1 + round(.2 * stage.length(shot))
        self.assertEqual([first + i for i in range(4)], pressed)
        self.assertEqual(["100", "ff000002"], deaths)

    def test_follow_stays_behind_the_walking_hero(self):
        shot = copy.deepcopy(ROWS["s14"])
        shot["hero"]["walk"] = [[4000 / stage.UNREAL, -2000 / stage.UNREAL]]           # straight on from the stand-in's mark, yaw 0
        log = play(shot)
        self.assertGreater(log[-1][8], log[0][8] + 500)
        for seen in log[60:]:
            self.assertLess(seen[1], seen[8] - 300)             # the camera is behind him on his way
            self.assertGreater(seen[2], seen[9])                # and at his right shoulder

    def test_lamps_are_lit_by_their_distance(self):
        """A lamp at the hero, one 10 m and one 90 m away, one out of reach. Dark first, then one after the other, at the end the power they had, and OFF gives it back at any time."""
        shot = dict(copy.deepcopy(ROWS["s16"]), wave={"from": .25, "speed": 50, "reach": 100})
        world = """
local LIT={} local ALL={}
for i,x in ipairs({0,1000,9000,20000}) do
 local own=thing{GetFullName=function() return "lamp"..i end}
 local bulb=thing{Intensity=100*i,GetOwner=function() return own end,IsVisible=function() return true end,K2_GetComponentLocation=function() return {X=1000+x,Y=2000,Z=590} end}
 bulb.SetIntensity=function(_,v) LIT[i]=v end LIT[i]=100*i ALL[#ALL+1]=bulb
end
function FindAllOf(k) return k=="PointLightComponent" and ALL or {} end
"""
        with folder() as where:
            way, log = Path(where) / "track.txt", Path(where) / "log.txt"
            stage.write(shot, way)
            frames = len(stage.track(shot))
            lua(FAKE.replace("LOG", (Path(where) / "unused.txt").as_posix()).replace("YAW", "0") + "function GameCamera() return nil end\n" + world + stage.lua(shot, way)
                + f"local out=io.open('{log.as_posix()}','w') for n=1,{frames} do each(n) out:write(('%d %.1f %.1f %.1f %.1f\\n'):format(n,LIT[1],LIT[2],LIT[3],LIT[4])) end each(1)"
                + " local function off() " + stage.OFF + " end off() out:write(('0 %.1f %.1f %.1f %.1f\\n'):format(LIT[1],LIT[2],LIT[3],LIT[4])) out:close()")
            seen = [list(map(float, line.split())) for line in log.read_text().splitlines()]
        self.assertEqual([0, 0, 0, 400], seen[0][1:])
        start = [next(r[0] for r in seen if r[i] > 0) for i in (1, 2, 3)]
        first = stage.front(shot) + 1 + round(.25 * stage.length(shot))
        for at, metres in zip(start, (0, 10, 90)):
            self.assertAlmostEqual(first + metres / 50 * stage.FPS, at, delta=1.01)
        self.assertGreater(max(r[1] for r in seen), 200)            # it flares up
        self.assertEqual([100, 200], seen[-2][1:3])
        self.assertEqual([0, 100, 200, 300, 400], seen[-1])

    def test_lines_are_said_at_their_frames(self):
        """Two lines at one part and one later, each once, with the numbers of the mages in the place of @1 and @2."""
        with folder() as where:
            (Path(where) / "mages.json").write_text('["ff01", "ff02"]')
            shot = stage.named(dict(copy.deepcopy(ROWS["s16"]), say=[[.5, "@2.cast 1 @1"], [0, "@1.cast 1 player"], [0, "tai"]]), where)
            way, log = Path(where) / "track.txt", Path(where) / "log.txt"
            stage.write(shot, way)
            lua(FAKE.replace("LOG", (Path(where) / "unused.txt").as_posix()).replace("YAW", "0") + f"local out=io.open('{log.as_posix()}','w') local now=0 gs.ExecuteConsoleCommand=function(_,_,line) out:write(now..' '..line..string.char(10)) end\n"
                + "local find=StaticFindObject function StaticFindObject(n) return n:find('KismetSystem') and gs or find(n) end\n" + stage.lua(shot, way) + f" for n=1,{len(stage.track(shot))} do now=n each(n) end out:close()")
            said = log.read_text().splitlines()
        first = stage.front(shot) + 1
        self.assertEqual([f'{first} "ff01".cast 1 player', f"{first} tai", f'{first + round(.5 * stage.length(shot))} "ff02".cast 1 "ff01"'], said)

    def test_standing_hero_does_not_walk(self):
        log = play(stage.choice()[1]["t18"])
        self.assertEqual(log[0][8:10], log[-1][8:10])
        self.assertEqual(0, log[-1][10])

    def test_probe_tells_a_slow_world_from_one_that_is_not(self):
        good, words = fly()
        self.assertTrue(good, words)
        self.assertIn("ratio 0.100", words)
        self.assertFalse(fly(obeys="1")[0])                     # the projectile does not care for the speed of the world
        self.assertFalse(fly(obeys="math.max(dilation,.3)")[0])
        self.assertIn("does not move", fly(stuck="true")[1])
        self.assertIn("too short", stage.verdict("0 1 1 1 1\n1 2 2 2 1\n")[1])

    def test_whole_lua_of_a_take_parses(self):
        tree = ast.parse((stage.TOOLS / "komp-foliage/film.py").read_text("utf-8"))
        steps = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "STEPS")
        steps = steps.replace("  n=n+1\n", "  n=n+1 each(n)\n")
        self.assertIn("each(n)", steps)
        bodies = {s["id"]: stage.lua(s, "C:/x.txt") for s in ROWS.values() if "camera" in s} | {"probe": stage.PROBE.replace("FRAMES", "200")}
        for name, body in bodies.items():
            run = sp.run(["luac", "-p", "-"], input="return function(arg)\n" + body + steps.replace("COUNTER", "C:/c.txt") + "\nend", capture_output=True, text=True)
            self.assertEqual("", run.stderr, name)


class Captions(unittest.TestCase):
    def spans(self, key):
        out = []
        for shot in ROWS.values():
            text, long = shot.get(key, ""), min(stage.seconds(shot, m)[1] for m in ("theme", "live")) * shot.get("caption_until", 1)
            if out and out[-1][0] == text:
                out[-1][1] += long
            else:
                out.append([text, long])
        return out

    def test_every_caption_can_be_read(self):
        for key in ("caption", "tag", "caption_en", "tag_en"):
            known = set()
            for text, long in self.spans(key):              # words that were read before are recognised, they need less time
                self.assertLessEqual(len(text) / long, 20 if text in known else 15, (text, round(long, 2)))
                known.add(text)

    def test_no_caption_lies_on_the_fire(self):
        for name in ("s12", "s24", "s25", "s26", "s27", "s28", "s29"):
            self.assertFalse(ROWS[name].get("caption"), name)

    def test_a_take_begins_at_its_cut(self):
        """60 frames a second in the take, 30 in the rough cut: on 27 December every take began a second late."""
        import animatic
        with folder() as where:
            (Path(where) / "film4/takes").mkdir(parents=True)
            for name, said in (("s24_01", "ACCEPTED"), ("s24_02", "REJECTED, too far")):
                (Path(where) / f"film4/takes/{name}.mp4").write_bytes(b"")
                (Path(where) / f"film4/takes/{name}.json").write_text(stage.json.dumps({"shot": ROWS["s24"], "verdict": said, "from": 15}), "utf-8")
            kept, animatic.F = animatic.F, Path(where)
            try:
                file, at = animatic.chosen("s24")
            finally:
                animatic.F = kept
        self.assertEqual("s24_01.mp4", file.name)               # the refused one stays out although it is newer
        self.assertAlmostEqual((stage.HANDLE + 45 + 15) / 60, at)

    def test_a_new_take_never_meets_an_old_one(self):
        """The first take was refused and deleted, the second one stands: on 27 December the third was called the second and the stand refused to film."""
        with folder() as where:
            kept, stage.TAKES = stage.TAKES, Path(where)
            try:
                self.assertEqual("01", stage.following("s01"))
                for name in ("s01_02.mp4", "s01_probe.mp4", "s010_07.mp4"):
                    (Path(where) / name).write_bytes(b"")
                self.assertEqual("03", stage.following("s01"))
            finally:
                stage.TAKES = kept

    def test_lines_are_even(self):
        import animatic
        font = animatic.ImageFont.truetype(animatic.SERIF, animatic.LETTER)
        for text in {s[k] for s in ROWS.values() for k in ("caption", "caption_en") if s.get(k)}:
            rows = animatic.lines(text, font, animatic.W * .84)
            rows = [r if isinstance(r, str) else r[0] for r in rows]
            self.assertEqual(text.replace("||", " ").replace("|", " "), " ".join(rows))
            self.assertLessEqual(max(map(font.getlength, rows)), animatic.W * .94, text)


if __name__ == "__main__":
    unittest.main()
