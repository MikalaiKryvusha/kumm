"""A tour through what the archives and the lights of Full show, for the open rows of ideas/oblivion/VERDICTS.md. [TESTED in part: 2026-12-24 · screen, numbers, markers,
wear and three places · testcases/reports/2026-12-24_komp180_tour.md · towns by night, inns and quests NOT-TESTED]

  komp_tour.py guest <lock name> [screen|numbers|markers|wear|faces|places|quests]    inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed: one start
                                                        on the hidden desktop, about twenty minutes for all seven parts, nothing of the game is changed
                                                        A place may stand there by its own name, `cheydinhal_night,bruma_night,quests`. No more than four journeys in one start:
                                                        after four the game held 21.5 GB and left 3 GB to the machine, run tour_0948
  komp_tour.py sheets <run folder>                      the stills four by four once more, without the game

Nobody fights and nobody walks from the first second to the last: in run tour_0948 a mage came to the lake two minutes after the load, the people fought him and
left the picture, eleven of twelve stills of armour and nine of ten faces were lost.

Every case is one for the eye: does the thing look whole, are its surfaces those of the mod, is nothing white, pink, stretched or missing. A sheet is named by
its part. A person is placed and held, since the free camera shows no hero.
"""
import json
import math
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
from run import Run  # noqa: E402

WORK, WHO = KUMM / ".work/tour", os.environ.get("KOMP_TOUR_WHO", "kumm-tour")
turn.WHO = WHO
IMPERIAL = "0003628D"       # Velwyn Benirus. Baurus stood here first, he is a Redguard, and row 1614 is about Imperials
# label: (the rows of the table it answers, the things)
WEAR = {
    "iron": ("3233", "0001C6D1 0001C6D0 0001C6CF 0001C6D2 000352C1"), "leather": ("4567", "0002319A 00023198 0002319B 00023199 00025058"),
    "ebony": ("3395", "0002AD85 00036354 00036353 00036352 00036356"), "blackwood": ("609", "00038510 00038512 00038514 00038511 0003647D"),
    "robe_gloves": ("836 5862", "000748AB 00023199"), "plain": ("1433 1614", ""),     # nothing on him but the cloth the game leaves
}
FACES = {"khajiit": ("3904 108", "00030148"), "dunmer_lady": ("673 108", "0003571D"), "bosmer": ("445 108", "0003C15F"), "breton": ("445 1284 108", "00023999"), "imperial_man": ("445 1614", IMPERIAL)}
# label: (rows, the travel, the hour, the views as yaw:pitch)
PLACES = {
    "prison_chains": ("5850", "coc ImperialDungeon01", 12, "0:0 90:0 180:0 270:0"), "vilverin": ("white-ayleid-ruins-8k-variant enhanced-tree-bark", "coc VilverinExterior", 12, "0:-4 90:-4 180:-4 270:-4"),
    "sutch": ("855", "coc FortSutchExterior", 12, "0:-4 90:-4 180:-4 270:-4"), "cheydinhal_night": ("4197 2821", "coc CheydinhalExterior01", 22, "0:2 90:2 180:2 270:2"),
    "bruma_night": ("4460 2821", "coc BrumaExterior", 22, "0:2 90:2 180:2 270:2"), "skingrad_night": ("rabbit-s-real-lights-skingrad", "coc SkingradExterior", 22, "0:2 90:2 180:2 270:2"),
    "west_weald_inn": ("rabbit-s-real-lights-west-weald-inn", "coc SkingradWestWealdInn", 20, "0:0 90:0 180:0 270:0"), "wawnet_inn": ("rabbit-s-real-lights-wawnet-inn", "coc WawnetInnTavern", 20, "0:0 90:0 180:0 270:0"),
}
PLACES |= {
    "arena_night": ("2852", "coc ICArena06", 22, "0:2 90:2 180:2 270:2"), "talos_night": ("2852", "coc ICTalosPlazaDistrict03", 22, "0:2 90:2 180:2 270:2"),
    "wawnet_road_night": ("3100", "coc WawnetInnExterior", 22, "0:0 90:0 180:0 270:0"),
    # three people the mod has placed stand here, so the ground is one to walk on
    "little_camp": ("2225", "player.positionworld -104500 36330 14300 0 Tamriel", 12, "0:-4 90:-4 180:-4 270:-4"),
}
# The head and the middle of a placed person, and where his face looks.
POINTS = """
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then local o=p.ActorValuesPairingComponent.ObjectRefComponent
   if valid(o) and ("%08x"):format(o.FormIDInstance)==arg then
    local name=p.Mesh:DoesSocketExist(FName("head")) and "head" or "Head_M" local h=p.Mesh:GetSocketLocation(FName(name)) local l=p:K2_GetActorLocation() local f=p:GetActorForwardVector()
    return ("%f %f %f %f %f %f %f %f"):format(h.X,h.Y,h.Z,l.X,l.Y,l.Z,f.X,f.Y)
   end
  end
 end
 return "gone"
"""


# row: (quest, a stage with an entry in the journal). Ten mods that bring quests, one of each
QUESTS = {
    "3371": ("InfiniteArenaMainQuest", 1), "3264": ("aaaFGRadiantQuest", 1), "3170": ("aaInfiniteContracts", 1), "3529": ("InfiniteItemStealingQuest", 1), "3734": ("InfiniteCreatureResearchQuest", 1),
    "3858": ("aaRMMGRadiantNecroQuest", 1), "5470": ("aaaDivineRadiantQuest", 1), "5478": ("aaRMKotNRadiantRelicQuest", 1), "5724": ("CBWarrant1", 10), "2225": ("LLDigChestQuest", 2),
}
NAMES = turn.GAME / "OblivionRemastered/Content/Dev/ObvData/Data/MagicLoader/AdditionalMapMarkers.json"
MARKERS = """
 local out={} local vm=FindFirstOf("VMapMenuViewModel"):GetWorldMapMenuViewModel()
 vm.MapIcons:ForEach(function(_,e) local r=e:get() local n=r.Name n=type(n)=="string" and n or n:ToString() out[#out+1]=n.."|"..tostring(r.Type) end)
 return table.concat(out,"\\n")
"""


class Tour(Run):
    def quests(self):
        """A quest of each mod is begun by the console. Its window has to come with a name and an entry in the language of the pack. Who gives it in the world
        is not asked here. The last part of a tour: the windows hold the world, and the quests stay in this start of the game, nothing is saved."""
        from run import POPUP
        russian = json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"] == "ru"
        for row, (quest, stage) in QUESTS.items():
            self.con(f"startquest {quest}", f"setstage {quest} {stage}")
            time.sleep(1.5)
            shown = [r.split(" | ", 1)[1] for r in self.g.screen(f"quest_{row}") if r.count(" | ")]
            words = [t for t in shown if len(t) > 25 or "LOC_" in t or "MISSING" in t]
            bad = [t for t in words if "LOC_" in t or "MISSING" in t or russian and not re.search("[а-яё]{3}", t)]
            window = self.g.ask(POPUP)
            self.check(f"quest {quest}", window == "closed" and words and not bad, "rows", row, "|", " / ".join(words[:3])[:260], "odd:" if bad else "", bad[:2])
            for _ in range(4):
                time.sleep(1.2)
                if self.g.ask(POPUP) == "no window":
                    break

    def clock(self, seconds=60):
        """Adjusted Timescale: a minute of ours is ten of the game. Read from the clock over the compass, before the tour stops the time."""
        def now():
            text = " ".join(self.g.screen("clock"))
            found = re.search("([0-9]{1,2}):([0-9]{2})", text)
            assert found, "no clock on the screen: " + text[:200]
            return int(found[1]) * 60 + int(found[2]), time.monotonic()
        first, a = now()
        time.sleep(seconds)
        last, b = now()
        speed = (last - first) % 1440 / ((b - a) / 60)
        self.check("the speed of the day", 8.5 < speed < 11.5, f"{first // 60}:{first % 60:02} to {last // 60}:{last % 60:02} in {b - a:.0f} s, {speed:.1f} times, rows 258")

    def numbers(self):
        """The game settings of the plugins, is each what the game counts with. Read from outside, the hero is not needed."""
        import komp_settings_live as live
        lines = subprocess.run([sys.executable, "-B", "-X", "utf8", live.__file__, "mods"], capture_output=True, text=True, encoding="utf8")
        (self.g.run / "settings.txt").write_text(lines.stdout + lines.stderr, "utf8")
        for x in lines.stdout.splitlines():
            session.say("setting", x)
        self.check("the settings of the pack", lines.returncode == 0, (lines.stdout + lines.stderr).strip().splitlines()[-1], "rows 1414 better-enchanting improved-alchemy shade-s 1536 321 2445")

    def markers(self):
        """The marks the mods 479, 3404 and 3915 put on the map: `tmm 1` shows them all, their names are compared with the file of the mod. The gates of
        Oblivion come with the story and the Isles are another map, so a group is judged and not the sum."""
        self.con("tmm 1")
        time.sleep(1)
        self.open("Map")
        rows = [r.split("|") for r in self.g.ask(MARKERS).splitlines()]
        (self.g.run / "markers.txt").write_text("\n".join("|".join(r) for r in rows), "utf-8")
        self.g.still("markers_0", 3840)
        self.close()
        rows = [r for r in rows if r[1] not in ("14", "15")]     # one of each without a name, the hero and his own mark, as in the list of 23 December
        seen = [r[0].strip() for r in rows]
        wanted = json.loads(NAMES.read_text("utf-8-sig"))["NewStrings"]
        groups = {}
        for key, name in wanted.items():
            group = groups.setdefault(re.sub("LOC_FN_|[0-9]+|MapMarker", "", key), [0, 0, []])
            group[0] += 1
            group[1] += name in seen
            if name not in seen:
                group[2].append(name)
        for key, (all_, found, missing) in groups.items():
            session.say("group", key, f"{found} of {all_}", "" if found in (0, all_) else "missing: " + ", ".join(missing[:6]))
        bad = [n for n in seen if not n or "LOC_" in n or "MISSING" in n or (json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"] == "ru" and re.search("[A-Za-z]{2,}", n))]
        self.check("the names of the marks", not bad and groups["ARWell"][1] == groups["ARWell"][0], len(seen), "marks,", sum(g[1] for g in groups.values()), "of", len(wanted), "names of the mod, odd names:", bad[:8])
        self.say("SEE", "markers", "rows 479 3404 3915 2159")

    def person(self, base):
        """Placed before the hero, in the direction he looked at the start, and held. His number."""
        from cases import HOLD, NEW
        self.g.ask("controller():SetControlRotation({Pitch=0,Yaw=tonumber(arg),Roll=0}) return arg", str(self.ahead))
        time.sleep(.5)
        before = set(self.g.ask(NEW).split())
        self.g.console(f"player.placeatme {base} 1 300 0")
        end, fresh = time.monotonic() + 8, set()
        while not fresh and time.monotonic() < end:
            time.sleep(.5)
            fresh = set(self.g.ask(NEW).split()) - before
        assert len(fresh) == 1, fresh
        ref = fresh.pop()
        self.g.ask(HOLD, ref)
        time.sleep(4)               # he fades in, the first still of tour_0948 showed the door through him
        return ref

    def gone(self, ref):
        from cases import AWAY
        self.g.console(f'"{ref}".disable')
        self.g.ask(AWAY, ref)

    def portrait(self, label, ref, away, turns, whole):
        """Stills of a person: the head, or the whole body."""
        hx, hy, hz, x, y, z, fx, fy = (float(v) for v in self.g.ask(POINTS, ref).split())
        face = math.degrees(math.atan2(fy, fx))
        cx, cy, cz = (x, y, z) if whole else (hx, hy, hz + 4)
        for angle in turns:
            a = math.radians(face + angle)
            self.look_from(f"{label}_{angle}", cx + math.cos(a) * away, cy + math.sin(a) * away, cz + (20 if whole else 0), face + angle + 180, -5 if whole else 0, 3)
        self.scene.send("wcam", "stop")

    def view(self, want):
        """0 the eyes of the hero, 1 and 2 the near and the far view from behind, by the player's own key."""
        from cases import VIEW
        for _ in range(4):
            now = self.g.ask(VIEW)
            if int(re.findall(r"[0-9]+", now)[0]) == want:
                return
            self.g.press("Actions/IA_Game_Actions_TogglePOV", 1)
            time.sleep(1.5)
        raise AssertionError("the view did not change: " + now)

    def crouch(self, want):
        for _ in range(4):
            if self.g.ask("return tostring(controller():K2_GetPawn().bIsCrouched)") == str(want).lower():
                return
            self.g.press("Movement/IA_Game_Movement_Crouch", 1)
            time.sleep(1.2)
        raise AssertionError("the posture did not change")

    def screen(self):
        """The interface as the player has it: a hero who sneaks, one who is hurt with all three bars, a thing under the crosshair, both views from behind."""
        self.calm(True)
        self.view(0)
        self.crouch(True)
        self.g.still("sneak_0", 3840)
        self.crouch(False)
        self.say("SEE", "sneak", "rows 177")
        self.god(False)
        self.con("player.forceav health 40", "player.forceav magicka 20", "player.forceav fatigue 20")
        time.sleep(1.5)
        self.g.still("hurt_0", 3840)
        self.con("player.forceav health 5000", "player.forceav magicka 500", "player.forceav fatigue 500")
        self.god(True)
        self.say("SEE", "hurt", "rows 13 164 177")
        self.g.put("0001C6D1")
        self.g.still("prompt_0", 3840)
        self.say("SEE", "prompt", "rows 222 1206")
        for want in (1, 2):
            self.view(want)
            self.g.still(f"behind_{want}", 3840)
        self.view(0)
        self.say("SEE", "behind", "rows 1814 2998")

    def wear(self):
        for label, (rows, things) in WEAR.items():
            ref = self.person(IMPERIAL)
            if not things:
                self.con(f'"{ref}".removeallitems')
            for form in things.split():
                self.con(f'"{ref}".additem {form} 1', f'"{ref}".equipitem {form}')
            time.sleep(3)
            self.portrait(label, ref, 210, (25, 200), True)
            self.gone(ref)
            self.say("SEE", label, "rows", rows)

    def faces(self):
        for label, (rows, base) in FACES.items():
            ref = self.person(base)
            time.sleep(8)           # seven seconds after his coming one still looks through him, run tour_1227
            self.portrait(label, ref, 62, (15, -60), False)
            self.gone(ref)
            self.say("SEE", label, "rows", rows)

    def places(self, only=None):
        for label, (rows, line, hour, views) in PLACES.items():
            if only and label != only:
                continue
            self.con(f"set gamehour to {hour}")
            self.travel(line, seconds=47)
            self.calm(True)
            x, y, z = (float(v) for v in self.g.ask("local p=controller():K2_GetPawn():K2_GetActorLocation() return ('%f %f %f'):format(p.X,p.Y,p.Z)").split())
            for view in views.split():
                yaw, pitch = map(float, view.split(":"))
                self.look_from(f"{label}_{yaw:.0f}", x, y, z + 80, yaw, pitch, 3)
            self.scene.send("wcam", "stop")
            self.say("SEE", label, "rows", rows)


def sheets(folder):
    """Four stills in one picture of 2560, the names are printed beside its own."""
    from PIL import Image
    folder = Path(folder)
    stills = sorted(p for p in folder.glob("*.webp") if re.search(r"_-?\d+$", p.stem))
    for n in range(0, len(stills), 4):
        page = Image.new("RGB", (2560, 1440))
        for i, p in enumerate(stills[n:n + 4]):
            page.paste(Image.open(p).convert("RGB").resize((1280, 720), Image.LANCZOS), (1280 * (i % 2), 720 * (i // 2)))
        name = folder / f"sheet_{n // 4 + 1:02}.webp"
        page.save(name, quality=88)
        print("SEE", name, " ".join(p.stem for p in stills[n:n + 4]), flush=True)


def inside(name, parts):
    folder, language = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]
    try:
        session.start(folder, WHO, turn.SAVES["full", language], language)
        tour = Tour(folder)
        tour.g.ready()
        tour.god(True)
        tour.calm(True)
        tour.ahead = float(tour.g.ask("return tostring(controller():GetControlRotation().Yaw)"))
        tour.case("clock", tour.clock)
        tour.con("set timescale to 0", "set gamehour to 12")
        for part in parts.split(","):
            tour.case(part, (lambda place=part: tour.places(place)) if part in PLACES else getattr(tour, part))
        session.say("RESULT", name, "FAILED: " + "; ".join(tour.bad) if tour.bad else "nothing failed")
    finally:
        if folder.exists():
            session.stop(folder)


def guest(who, parts="screen,numbers,markers,wear,faces,places,quests"):
    os.environ["KOMP_TOUR_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    name = "tour_" + time.strftime("%H%M")
    output = WORK / f"{name}.out"
    code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", name, parts]).returncode
    print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE|RESULT|group|setting) |Error|GONE", x)), "\nexit", code, flush=True)
    sheets(WORK / "runs" / name)


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"guest": guest, "inside": inside, "sheets": sheets}
    if step not in steps:
        raise SystemExit(__doc__)
    steps[step](*rest)
