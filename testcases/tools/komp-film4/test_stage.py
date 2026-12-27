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

import stage

_, ROWS = stage.shots()
FAKE = """
local log=io.open("LOG","w")
local L={X=1000,Y=2000,Z=590}
local function thing(t) return setmetatable(t or {},{__index=function() return function() end end}) end
local lens local cam=thing{CameraComponent=thing{SetFieldOfView=function(_,v) lens=v end}}
local dilation=1 local eye,look
cam.K2_SetActorLocationAndRotation=function(_,a,b) eye,look=a,b end
local gs=thing{SetGlobalTimeDilation=function(_,_,v) dilation=v end,BeginDeferredActorSpawnFromClass=function() return cam end}
local hero=thing{K2_GetActorLocation=function() return L end}
local R={Pitch=0,Yaw=YAW,Roll=0}
local pc=thing{K2_GetPawn=function() return hero end,GetControlRotation=function() return R end,SetControlRotation=function(_,r) R=r end}
function controller() return pc end
function valid(x) return x~=nil and x~=false and not rawget(x,"dead") end
local forward,cast={}, {}
function StaticFindObject(n) if n:find("GameplayStatics") then return gs elseif n:find("MovementForward") then return forward elseif n:find("Combat_Cast") then return cast else return {} end end
local walked,casts,first=false,0,nil
function FindFirstOf() return thing{InjectInputVectorForAction=function(_,a) if a==forward then walked=true elseif a==cast then casts=casts+1 end end} end
"""
LOOP = """
for n=1,FRAMES do walked=false each(n) if casts>0 and not first then first=n end
 if walked then local a=math.rad(R.Yaw) L.X=L.X+math.cos(a)*6*dilation L.Y=L.Y+math.sin(a)*6*dilation end
 log:write(("%d %.4f %.4f %.4f %.4f %.4f %.4f %.4f %.4f %.4f %d %d\\n"):format(n,eye.X,eye.Y,eye.Z,look.Pitch,look.Yaw,lens,dilation,L.X,L.Y,casts,first or 0)) end log:close()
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
        self.assertEqual(26, sum("camera" in s for s in ROWS.values()))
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
        row = stage.track(ROWS["s01"])[stage.front(ROWS["s01"])]
        self.assertAlmostEqual(math.degrees(math.atan2(23964 - 21242, 64686 - 61875)) - 90, row[5], delta=.5)
        self.assertGreater(row[4], 0)

    def test_orbit_stands_where_it_says(self):
        eye, _ = stage.pose({"kind": "orbit", "around": [0, 0, 0], "far": [10, 10], "turn": [90, 90], "high": [0, 0], "look_up": 0}, 0)
        self.assertAlmostEqual(699.9, eye[0], delta=.1)         # 90 degrees is east, the positive x of the game
        self.assertAlmostEqual(0, eye[1], delta=.1)

    def test_points_are_reached_at_the_cuts(self):
        shot = ROWS["s07"]
        rows, lead = stage.track(shot), stage.front(shot)
        for k, point in ((lead, shot["camera"]["points"][0]), (lead + stage.length(shot) - 1, shot["camera"]["points"][-1])):
            for a, b in zip(rows[k][1:4], stage.unreal(point)):
                self.assertAlmostEqual(a, b, delta=.01)

    def test_pair_is_the_same_take(self):
        for a, b in (("s01", "s02"), ("s07", "s08")):
            one, two = stage.track(ROWS[a]), stage.track(ROWS[b])
            self.assertLess(math.dist(one[stage.HANDLE][1:6], two[stage.HANDLE][1:6]), .01)

    def test_faults_are_found(self):
        def broken(**change):
            shot = copy.deepcopy(ROWS["s16"])
            shot["camera"].update({k: v for k, v in change.items() if k != "pace"})
            if "pace" in change:
                shot["pace"] = change["pace"]
            return " ".join(stage.judge(shot, stage.track(shot))[0])
        self.assertIn("flies", broken(far=[300, 20]))
        self.assertIn("turns", broken(turn=[0, 300]))
        self.assertIn("lens", broken(fov=[80, 130]))
        self.assertIn("speed of the world", broken(pace=[[0, 1], [1, .01]]))
        rows = stage.track(ROWS["s16"])
        rows[60][1] += 40
        self.assertIn("jerk", " ".join(stage.judge(ROWS["s16"], rows)[0]))
        self.assertIn("frames instead of", " ".join(stage.judge(ROWS["s16"], rows[:-1])[0]))


class Played(unittest.TestCase):
    def test_camera_and_clock_go_by_the_track(self):
        shot = ROWS["s28"]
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
            flies = log[-1][11] + stage.CAST - stage.front(shot) - 1
            self.assertAlmostEqual(shot["hero"]["cast"] * stage.length(shot), flies, delta=.51)
            self.assertGreater(log[-1][11], stage.HANDLE)

    def test_follow_stays_behind_the_walking_hero(self):
        shot = copy.deepcopy(ROWS["s14"])
        shot["hero"]["walk"] = [[4000 / stage.UNREAL, -2000 / stage.UNREAL]]           # straight on from the stand-in's mark, yaw 0
        log = play(shot)
        self.assertGreater(log[-1][8], log[0][8] + 500)
        for seen in log[60:]:
            self.assertLess(seen[1], seen[8] - 300)             # the camera is behind him on his way
            self.assertGreater(seen[2], seen[9])                # and at his right shoulder

    def test_standing_hero_does_not_walk(self):
        log = play(ROWS["s01"])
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
            text, long = shot.get(key, ""), min(stage.seconds(shot, m)[1] for m in ("theme", "live"))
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
        for name in ("s12", "s27", "s28", "s29"):
            self.assertFalse(ROWS[name].get("caption"), name)

    def test_lines_are_even(self):
        import animatic
        font = animatic.ImageFont.truetype(animatic.SERIF, animatic.LETTER)
        for text in {s[k] for s in ROWS.values() for k in ("caption", "caption_en") if s.get(k)}:
            rows = animatic.lines(text, font, animatic.W * .84)
            self.assertEqual(text, " ".join(rows))
            self.assertLessEqual(max(map(font.getlength, rows)), animatic.W * .94, text)


if __name__ == "__main__":
    unittest.main()
