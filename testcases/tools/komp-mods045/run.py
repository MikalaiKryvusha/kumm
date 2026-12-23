"""The small mods and the map of 0.4.5 in the game: run.py go <run name> [held [all|again|photos]], cases of testcases/TC_komp_mods045.md. Start it through komp_hidden.py. [TESTED in part: 2026-12-24 · all() up to the dungeon · testcases/reports/2026-12-24_komp045_r1.md · button, gas, wear, again and photos NOT-TESTED]

The candidate has to be installed already. One start of the game, about ten travels. Every case prints PASS, FAIL or SEE, the last one means a still for the eye.
A case that breaks does not stop the others. run.py stop <run name> finishes a run by hand. run.py logs <run name> reads the logs of the libraries again.
"""
from contextlib import nullcontext
from pathlib import Path
import math
import re
import shutil
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[2]
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "komp-combat"), str(HERE.parent / "komp-texts")]
import komp_find_placed as placed  # noqa: E402
import komp_session as session  # noqa: E402

WORK, WHO = KUMM / ".work/mods045", "kumm-mods045"
SAVES = KUMM / ".work/save276/overlay_clean"
WIN = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
LOG = WIN / "ue4ss/UE4SS.log"
LOGS = [WIN / "OBSE/Plugins", Path.home() / "Documents/My Games/Oblivion Remastered/OBSE/Logs"]
UNREAL = 1.42875                # game units to Unreal units, the sign of y turns
INVENTORY, MAP, QUEST = 1, 3, 4
# What a library writes when it has found its places, TC_komp_mods045.md.
LINES = {"ShieldArmor": ["OK - armor wear now ignores Shield"], "ActiveEffects": [], "InventoryMenu": [], "CrashFixes": [],
         "UnvoicedDialogue": ["duration now read", "line timer (exe+67618A0) now waits"],
         "QuestMarkers": ["map hooks installed", "hover titles installed", "local map hover titles installed", "compass quest names installed"]}
MENU = """
 local menu for _,m in ipairs(FindAllOf("WBP_ModernMenu_Player_C") or {}) do if valid(m) and m:IsActivated() then menu=m end end
"""
STATE = MENU + """
 local v=FindFirstOf("VMapMenuViewModel")
 local out=("tab=%s page=%s"):format(menu and tostring(menu:GetViewModelRef():GetCurrentPage()) or "-",valid(v) and tostring(v:GetCurrentPage()) or "-")
 local q=menu and menu.MapQuestMenu
 if valid(q) then local w=q.WorldMapPage.MapWidget out=out..(" zoom=%.3f least=%.3f"):format(w:GetCurrentZoomValue(),w:GetSmallestPossibleZoomValue()) end
 return out
"""
TURN = MENU + """
 if not menu then return "no menu" end
 menu:SendPageChanged(tonumber(arg)) return "turned"
"""
CLOSE = MENU + """
 if not menu then return "no menu" end
 menu:GetViewModelRef():RegisterCloseMenuHandler() return "closed"
"""
# The button of the map in the corner, as the hand presses it.
BUTTON = MENU + """
 if not menu then return "no menu" end
 local q=menu.MapQuestMenu local page=FindFirstOf("VMapMenuViewModel"):GetCurrentPage()==0 and q.LocalMapPage or q.WorldMapPage
 page.MapWidget.ZoomSliderSmooth:BndEvt__WBP_Modern_MapSmoothZoomSlider_LocalMapButton_K2Node_ComponentBoundEvent_4_OnButtonClickedEvent__DelegateSignature()
 return "pressed"
"""
# The window of a new quest stands still with the world until somebody presses its button.
POPUP = """
 for _,p in ipairs(FindAllOf("WBP_ModernMenu_QuestAdded_C") or {}) do
  if valid(p) and p:IsVisible() and valid(p.qadd_button_quit) then
   p.BndEvt__WBP_ModernMenu_QuestAdded_qadd_button_quit_K2Node_ComponentBoundEvent_2_CommonButtonBaseClicked__DelegateSignature(p,p.qadd_button_quit) return "closed"
  end
 end
 return "no window"
"""
# The whole province on the screen, else an icon under the pointer may lie outside of it.
WHOLE = MENU + """
 if not menu then return "no menu" end
 local w=menu.MapQuestMenu.WorldMapPage.MapWidget local z=w:GetSmallestPossibleZoomValue() w.ZoomSliderSmooth:SetValue(z) w:SetMapZoom(z,true) return "zoom "..z
"""
WORN = """
 local out={}
 for _,e in ipairs(inventory():GetInventory()) do local r=e:get()
  if r.bIsEquiped and r.ArmorRating>0 then out[#out+1]=("%s=%.3f"):format(r.Name:ToString(),r.Health) end end
 return table.concat(out,";")
"""
# Quests far from each other with a target from their first stage, read from Oblivion.esm.
QUESTS = ("MS93 10", "SQ05 10", "MS06 10", "SQ02 10", "MS91 5")
# What the button ends in: the menu of the map asks for the other page itself. The press on the button of the slider by its event changed nothing in r2.
SWITCH = MENU + """
 if not menu then return "no menu" end
 menu.MapQuestMenu:RequestSwitchPage(tonumber(arg)) return "asked for page "..arg
"""
# Quest icons of the open map. The pointer on one of them is the widget's own call.
ICONS = MENU + """
 if not menu then return "no menu" end
 local w=menu.MapQuestMenu.WorldMapPage.MapWidget local n,out,wanted=0,{},tonumber(arg)
 for _,i in ipairs(FindAllOf("WBP_Modern_MapIcon_C") or {}) do
  if valid(i) and i.Properties.Type==13 and i:GetOuter():GetFullName()==w.MapContainer:GetOuter():GetFullName() then
   n=n+1 out[n]=i.Properties.Name:ToString() if n==wanted then w:OnCursorHoverIcon(i) end
  end
 end
 return n.." quest icons: "..table.concat(out,"; ")
"""
WHERE = 'local h=controller():K2_GetPawn() local p=h:K2_GetActorLocation() return ("%.0f %.0f %.0f %d"):format(p.X,p.Y,p.Z,h.ActorValuesPairingComponent:GetIntModifiedActorValue(8))'
MOVE = """
 local x,y,z,yaw=arg:match("^(%S+) (%S+) (%S+) (%S+)$") local pc=controller()
 local ok=pc:K2_GetPawn():K2_TeleportTo({X=tonumber(x),Y=tonumber(y),Z=tonumber(z)},{Pitch=0,Yaw=tonumber(yaw),Roll=0})
 pc:SetControlRotation({Pitch=-10,Yaw=tonumber(yaw),Roll=0}) return tostring(ok)
"""


class Run:
    def __init__(self, folder):
        from texts import MENU as OPEN, ROWS, Texts, form, scene
        self.g, self.open_action, self.scene, self.bad, self.see = Texts(folder), OPEN, scene, [], []
        self.rows, self.form = ROWS, form
        self.g.no_idle_camera()
        self.since = LOG.stat().st_size

    def say(self, word, case, *facts):
        session.say(word, case, *facts)
        {"FAIL": self.bad, "SEE": self.see}.get(word, []).append(case)

    def check(self, case, ok, *facts):
        self.say("PASS" if ok else "FAIL", case, *facts)

    def case(self, name, body):
        try:
            body()
        except (Exception, SystemExit) as e:    # the errors of the remote are SystemExit, a refused command (ActionError) has sent nothing
            self.say("FAIL", name, "stopped:", repr(e)[:300])
            if not session.running():
                raise SystemExit("the game is gone")
            if isinstance(e, SystemExit) and type(e).__name__ != "ActionError":
                raise
            self.scene.send("wcam", "stop")
            if self.g.ask('return FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing()') == "true":
                self.close()

    def fresh(self, pattern):
        """New lines of UE4SS.log since the last call."""
        with LOG.open("rb") as f:
            f.seek(self.since)
            new = f.read().decode("utf8", "replace")
            self.since = f.tell()
        return [x.split("] ", 1)[-1].strip() for x in new.splitlines() if re.search(pattern, x)]

    # places
    def travel(self, line, to=None, seconds=50):
        """to: where the hero has to be afterwards. `positionworld` without `player.` moved nobody in run r1 and the remote said OK."""
        self.g.console(line)
        time.sleep(seconds)         # REMOTE.md: no command within 45 s of a travel
        at = self.g.ask(WHERE)
        session.say("at", at, "after", line)
        if to:
            self.check("the hero has moved", math.dist(to, list(map(float, at.split()[:2]))) < 3000, at)

    def around(self, case, spot, distance, height, turns=(0, 120, 240)):
        """Stills of a thing from the free camera. spot: its place in game units."""
        x, y, z = spot[0] * UNREAL, -spot[1] * UNREAL, spot[2] * UNREAL
        for turn in turns:
            a = math.radians(turn)
            cx, cy, cz = x + math.cos(a) * distance, y + math.sin(a) * distance, z + height
            pitch = math.degrees(math.atan2(z + height * .25 - cz, distance))
            self.look_from(f"{case}_{turn}", cx, cy, cz, turn + 180, pitch)
        self.scene.send("wcam", "stop")
        self.say("SEE", case, len(turns), "stills")

    def look_from(self, label, x, y, z, yaw, pitch, wait=2):
        """One still of the free camera, no hero, no interface. Unreal units."""
        answer = self.scene.send("wcam", f"{x:.0f} {y:.0f} {z:.0f} {yaw:.0f} {pitch:.0f}")
        assert "moved" in answer, answer
        time.sleep(wait)
        self.g.still(label, 3840)

    def panorama(self, case, spot=None, turns=(0, 90, 180, 270), pitch=-6, up=90):
        """Stills all around from one point: spot in game units, or above the hero."""
        if spot:
            x, y, z = spot[0] * UNREAL, -spot[1] * UNREAL, spot[2] * UNREAL
        else:
            x, y, z = (float(v) for v in self.g.ask(WHERE).split()[:3])
            z += up
        for turn in turns:
            self.look_from(f"{case}_{turn}", x, y, z, turn, pitch)
        self.scene.send("wcam", "stop")
        self.say("SEE", case, len(turns), "stills around one point")

    @staticmethod
    def where(base, cell):
        _, found = placed.places(base, cell)
        return [row[1:4] for rows in found.values() for row in rows]

    # the menu
    def state(self):
        text = self.g.ask(STATE)
        return dict(x.split("=") for x in text.split())

    def open(self, name):
        for _ in range(4):          # a hero who is being bitten does not always open it at the first press, run r2
            self.g.ask(self.open_action, name)
            time.sleep(2.5)
            at = self.state()
            if at["tab"] != "-":
                break
        return at

    def turn(self, tab):
        self.g.ask(TURN, str(tab))
        time.sleep(2)
        return self.state()

    def close(self):
        self.g.ask(CLOSE)
        time.sleep(2)

    def map_cases(self, place, page):
        """S2, S3, K1 to K3 in one place."""
        def body():
            self.open("Inventory")
            at = self.turn(MAP)
            self.g.still(f"map_{place}", 3840)
            self.check(f"map in {place}, by the tab", at.get("tab") == "3" and at.get("page") == str(page), at, self.fresh(r"AutoLocalMap"))
            self.turn(QUEST)
            at = self.turn(MAP)
            lines = self.fresh(r"AutoLocalMap")
            self.check(f"map in {place}, from the quests", at.get("tab") == "3" and not any("map in " in x for x in lines), at, lines)
            self.close()
            at = self.open("Map")
            self.check(f"map in {place}, opened on it", at.get("tab") == "3" and at.get("page") == str(page), at, self.fresh(r"AutoLocalMap"))
            self.close()
        self.case(f"map in {place}", body)

    def button(self):
        at = self.open("Map")
        assert at["page"] == "0", at
        self.g.ask(BUTTON)
        time.sleep(.6)
        self.g.still("K4_dark", 1920)
        time.sleep(2.4)
        at = self.state()
        self.g.still("K4_world", 3840)
        self.check("K4 to the world by the button", at["page"] == "1" and float(at["zoom"]) - float(at["least"]) < .02, at, self.fresh(r"AutoLocalMap"))
        self.g.ask(BUTTON)
        time.sleep(3)
        self.check("K4 back to the local map", self.state()["page"] == "0", self.state())
        for tab in (0, 1, 2, 4, 5, 6, 3):
            seen = self.turn(tab)
            self.check(f"K5 tab {tab}", seen["tab"] == str(tab), seen)
        self.close()
        self.say("SEE", "K6 cost", self.fresh(r"cost so far"))

    def more_quests(self):
        for row in QUESTS:
            self.g.console("startquest " + row.split()[0])
            self.g.console("setstage " + row)
            for _ in range(4):
                time.sleep(1.2)
                if self.g.ask(POPUP) == "no window":
                    break
        self.g.ready()

    def quests(self):
        self.open("Map")
        self.g.ask(WHOLE)
        time.sleep(1)
        text = self.g.ask(ICONS, "1")
        session.say(text)
        count = int(text.split()[0])
        for i in range(1, min(count, 6) + 1):
            self.g.ask(ICONS, str(i))
            time.sleep(1)
            self.g.still(f"M5886_{i}", 3840)
        self.check("M5886 quest icons on the world map", count > 0, count)
        self.close()

    def gas(self):
        traps = [(x * UNREAL, -y * UNREAL, z * UNREAL) for x, y, z in self.where("GasEmitterRANDOM01", "^Wendelbek$")]
        self.g.console("tcai")
        self.g.console("player.setav health 400")
        x, y, z, before = map(float, self.g.ask(WHERE).split())
        near = min(math.dist((x, y, z), t) for t in traps) / UNREAL
        time.sleep(40)
        after = float(self.g.ask(WHERE).split()[3])
        self.check("M5891 far from the gas", near > 640 and after >= before, f"{near:.0f} units away, health {before:.0f} then {after:.0f}")
        t = min(traps, key=lambda t: math.dist((x, y, z), t))
        self.g.ask(MOVE, f"{t[0] + 60:.0f} {t[1]:.0f} {t[2] + 120:.0f} 180")
        lowest = after
        for _ in range(15):
            time.sleep(3)
            lowest = min(lowest, float(self.g.ask(WHERE).split()[3]))
            if lowest < after:
                break
        self.g.still("M5891_near", 1920)
        self.check("M5891 beside the gas", lowest < after, f"health {after:.0f} then {lowest:.0f}")
        self.g.console("tcai")

    def icons(self):
        for spell in ("000A97A7", "000A97A8"):     # Protect, Defend
            self.g.console("player.addspell " + spell)
        begin = time.time()
        for second, label, spell in ((0, "protect", "000A97A7"), (18, "both", "000A97A8"), (36, "defend_alone", ""), (54, "none", "")):
            time.sleep(max(0, begin + second - time.time()))
            if spell:
                self.g.console(f"player.cast {spell} player")
                time.sleep(2)
            self.g.still(f"M4994_{label}", 3840)
        self.say("SEE", "M4994 the icon stays while Defend works alone, 36 s, and is gone at 54 s")

    def chorrol(self):
        alembic, case = (self.where(base, "^ChorrolMagesGuild$")[0] for base in ("ApparatusAlembicNovice", "DisplayCaseRed02Door"))
        self.around("M5577_alembic", alembic, 75, 45)
        self.around("M5532_case", case, 170, 90)

    def cabin(self, name, spot=(-110, 10, -30), pitch=-6):
        for hour, turns in ((12, (0, 90, 180, 270)), (0, (0, 180))):
            self.g.console(f"set gamehour to {hour}")
            time.sleep(4)
            self.panorama(f"M5732_{name}_{hour}h", spot, turns, pitch)
        self.g.console("set gamehour to 12")

    def street(self):
        from cases import VIEW
        self.g.console("set gamehour to 12")
        self.g.console("player.setav strength 200")     # an overloaded hero does not run
        self.panorama("M5262_town")
        for _ in range(3):
            if "pov 0" not in self.g.ask(VIEW):
                break
            self.g.press("Actions/IA_Game_Actions_TogglePOV", 1)
            time.sleep(1.5)
        self.g.ask('controller():SetControlRotation({Pitch=-20,Yaw=controller():K2_GetPawn():K2_GetActorRotation().Yaw,Roll=0}) return "down"')
        self.g.press("Movement/IA_Game_Movement_MovementForward", 400)
        for n in range(3):
            time.sleep(.8)
            self.g.still(f"M5262_run{n}", 3840)
        self.say("SEE", "M5262 the hero runs in Leyawiin", self.g.ask(WHERE))

    def nirnroot(self):
        spot = (-51529, 25566, 6530)
        self.g.console("set gamehour to 0")
        time.sleep(5)
        self.around("M5229_nirnroot", spot, 260, 90)
        self.around("M5229_far", spot, 1100, 260, (60, 240))

    def pack(self):
        """The pack itself, asked for by main045: the staff by its Russian name, the compass with the hour and the counter of frames. The number stands on the title still."""
        self.g.still("P_compass_and_counter", 3840)
        self.g.console("player.additem " + self.form(("KrinikOblivionStaves.esp", 0x800)) + " 1")
        self.open("Inventory")
        names = [x for x in self.g.ask(self.rows).splitlines() if "осох" in x or "taff" in x]
        self.close()
        self.check("P the blank staff has a Russian name", any("осох" in x for x in names), names)
        self.say("SEE", "P compass, hour, counter, number under the logo")
        from komp_staves_look import FACE       # the last of the 13 staves, the hero of the run look1 was dead by then
        staff = self.form(("KrinikOblivionStaves.esp", 0x80C))
        self.g.console(f"player.additem {staff} 1")
        self.scene.send("draw")
        self.g.console(f"player.equipitem {staff}")
        time.sleep(1.5)
        for turn in (200, 160):
            self.g.ask(FACE, str(turn))
            time.sleep(.9)
            self.g.still(f"ReplicaStaffofSheogorath_{turn}", 3840)
        self.g.ask("controller():SetIgnoreLookInput(false) return 'look input on'")

    def wear(self):
        """5759: the same wolves, first without a Shield effect, then with 60 points of it. The game takes far more from the armour the second time, ours the same."""
        def round_of(seconds):
            self.open("Inventory")
            before = dict(x.rsplit("=", 1) for x in self.g.ask(WORN).split(";"))
            self.close()
            time.sleep(seconds)
            self.open("Inventory")
            after = dict(x.rsplit("=", 1) for x in self.g.ask(WORN).split(";"))
            self.close()
            return sum(float(before[k]) - float(after[k]) for k in before if k in after), self.g.ask(WHERE).split()[3]
        self.g.console("player.setav health 9000")
        for _ in range(3):
            self.g.console("player.placeatme 0006E912 1 200 0")
        time.sleep(4)
        health = self.g.ask(WHERE).split()[3]
        plain, first = round_of(40)
        self.g.console("player.modav defendbonus 60")
        shield, second = round_of(40)
        self.g.console("player.modav defendbonus -60")
        lost = int(health) - int(first), int(first) - int(second)
        session.say("M5759 wear without and with the shield", f"{plain:.3f} {shield:.3f}", "health lost", *lost)
        self.check("M5759 the shield wears nothing out", plain > 0 and lost[1] > 0 and shield <= 2 * plain, f"{plain:.3f} then {shield:.3f}")

    def third(self):
        """What was red in r2, on the repaired map script: the tab in a town, the change to the world in a dungeon, the wear under a shield."""
        self.g.console("tgm")
        self.travel("coc LeyawiinExterior14")
        self.map_cases("a town", 0)
        self.travel("coc Wendelbek")
        self.map_cases("a dungeon", 0)

        def change():
            at = self.open("Map")
            assert at["page"] == "0", at
            self.g.ask(SWITCH, "1")
            time.sleep(3)
            at = self.state()
            self.g.still("K4_world", 3840)
            self.check("K4 from the local map to the world", at["page"] == "1" and float(at["zoom"]) - float(at["least"]) < .02, at, self.fresh(r"AutoLocalMap"))
            self.g.ask(SWITCH, "0")
            time.sleep(3)
            self.check("K4 back to the local map", self.state()["page"] == "0", self.state())
            self.close()
        self.case("K4", change)
        self.g.console("tgm")       # an immortal hero is not wounded, the armour has to wear
        self.case("M5759", self.wear)
        self.libraries()
        session.say("RESULT", "FAILED: " + "; ".join(self.bad) if self.bad else "nothing failed")

    def libraries(self):
        libraries(self.g.run)
        for file, wanted in LINES.items():
            text = "\n".join(p.read_text("utf8", "replace") for p in Path(self.g.run).glob(f"*{file}*.log"))
            missing = [w for w in wanted if w not in text]
            self.check(f"S1 {file}", text and not missing, "not there: " + "; ".join(missing) if missing else f"{len(text.splitlines())} lines")
        problems = [x for x in LOG.read_text("utf8", "replace").splitlines() if re.search(r"AutoLocalMap\] Error|MToCloseMap.*rror|\[Lua\].*rror", x)]
        self.check("no error of a script", not problems, problems[:5])

    def all(self):
        g = self.g
        for line in ("tgm", "set timescale to 0"):
            g.console(line)
        self.case("P", self.pack)
        self.map_cases("the open world", 1)
        self.case("M5886", self.quests)
        self.travel("player.positionworld -51250 25450 6650 0 Tamriel", (-73223, -36362))
        self.case("M5229", self.nirnroot)
        self.travel("coc LeyawiinExterior14")
        self.map_cases("a town", 0)
        self.case("M5262", self.street)
        self.travel("coc ChorrolMagesGuild")
        self.case("M5577 M5532", self.chorrol)
        self.case("M4994", self.icons)
        self.travel("coc AnvilTheSerpentsWake")
        self.case("M5732", lambda: self.cabin("SerpentsWake"))
        self.travel("coc ICWaterfrontMarieElenaCaptainsCabin")
        self.case("M5732", lambda: self.cabin("MarieElena"))
        self.case("M5577", lambda: self.around("M5577_hourglass", (-430, -92, -75), 80, 35))
        self.case("M5229", lambda: self.around("M5229_small", (61, 33, -41), 110, 50))
        self.travel("coc FortAsh01")
        self.case("M5213", lambda: self.around("M5213_brazier", self.where("^Brazier02$", "^FortAsh01$")[0], 330, 120))
        self.travel("coc Wendelbek")
        self.map_cases("a dungeon", 0)
        self.case("K4 K5 K6", self.button)
        g.console("tgm")            # mortal for the gas
        self.case("M5891", self.gas)
        self.case("logs", self.libraries)
        session.say("RESULT", "nothing failed" if not self.bad else "FAILED: " + "; ".join(self.bad), "· for the eye:", "; ".join(self.see))

    def photos(self):
        """For the notes of the release: one point, one hour, one weather, no interface. Run it on the candidate and on the build before it, the names of the stills are the same."""
        g = self.g
        for line in ("tgm", "set timescale to 0"):
            g.console(line)
        self.case("map", self.more_quests)
        self.case("map", self.quests)
        self.travel("player.positionworld -51250 25450 6650 0 Tamriel", (-73223, -36362))
        self.case("nirnroot", self.nirnroot)
        self.travel("coc LeyawiinExterior14")
        self.case("street", self.street)
        self.travel("coc ChorrolMagesGuild")
        for label, base, distance, height in (("alembic", "ApparatusAlembicNovice", 75, 45), ("case", "DisplayCaseRed02Door", 170, 90)):
            self.case(label, lambda: self.around("photo_" + label, self.where(base, "^ChorrolMagesGuild$")[0], distance, height, (0,)))
        self.travel("coc AnvilTheSerpentsWake")
        self.case("cabin", lambda: self.cabin("SerpentsWake"))
        self.travel("coc ICWaterfrontMarieElenaCaptainsCabin")
        self.case("cabin", lambda: self.cabin("MarieElena", (-105, 20, 2), -13))    # over the back of the chair
        self.case("hourglass", lambda: self.around("M5577_hourglass", (-430, -92, -75), 80, 35))
        self.case("small nirnroot", lambda: self.around("M5229_small", (61, 33, -41), 110, 50))
        self.travel("coc FortAsh01")
        self.case("brazier", lambda: self.around("M5213_brazier", self.where("^Brazier02$", "^FortAsh01$")[0], 330, 120))
        session.say("RESULT", "nothing failed" if not self.bad else "FAILED: " + "; ".join(self.bad), "·", len(self.see), "sets of pictures")

    def again(self):
        """Run r2: what r1 could not show or what was repaired after it."""
        for line in ("tgm", "set timescale to 0"):
            self.g.console(line)
        self.case("clock", lambda: self.g.still("P_clock", 3840))
        self.case("M5886", self.more_quests)
        self.case("M5886", self.quests)
        self.map_cases("the open world", 1)
        self.travel("player.positionworld -51250 25450 6650 0 Tamriel", (-73223, -36362))
        self.case("M5229", self.nirnroot)
        self.travel("coc LeyawiinExterior14")
        self.map_cases("a town", 0)
        self.travel("coc Wendelbek")
        self.map_cases("a dungeon", 0)
        self.case("K4 K5 K6", self.button)
        self.g.console("tgm")
        self.case("M5759", self.wear)
        self.case("logs", self.libraries)
        session.say("RESULT", "nothing failed" if not self.bad else "FAILED: " + "; ".join(self.bad), "· for the eye:", "; ".join(self.see))


def libraries(folder):
    """Copies the logs of the libraries beside the stills and prints their lines."""
    for place in LOGS:
        for file in place.glob("*.log"):
            if any(w in file.name for w in ("ShieldArmor", "ActiveEffects", "InventoryMenu", "UnvoicedDialogue", "CrashFixes", "QuestMarkers", "StoneUse")):
                shutil.copyfile(file, Path(folder) / file.name)
                session.say("==", file.name, time.strftime("%H:%M", time.localtime(file.stat().st_mtime)))
                print("\n".join(file.read_text("utf8", "replace").splitlines()[-24:]), flush=True)


def go(name, held="", what="all"):
    """held: turn.py has the lock and keeps it. what: all, again for the second set, third for what was red in r2, photos for the pictures of the notes."""
    folder = WORK / "runs" / name
    assert not folder.exists(), "the run name is taken"
    with nullcontext() if held else session.with_lock(WHO, "the small mods and the map of 0.4.5, one start", 25):
        try:
            session.start(folder, WHO, SAVES)
            getattr(Run(folder), what)()
        finally:
            if folder.exists():
                session.stop(folder)


if __name__ == "__main__":
    if sys.argv[1] == "go":
        go(*sys.argv[2:5])
    elif sys.argv[1] == "logs":
        libraries(WORK / "runs" / sys.argv[2])
    else:
        session.stop(WORK / "runs" / sys.argv[2])
