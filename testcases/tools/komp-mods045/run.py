"""The small mods and the map of 0.4.5 in the game: run.py go <run name> [held [all|again|third|short|photos]], cases of testcases/TC_komp_mods045.md. Start it through komp_hidden.py. [TESTED in part: 2026-12-24 · all() up to the dungeon · testcases/reports/2026-12-24_komp045_r1.md · button, gas, wear, again and photos NOT-TESTED]

The candidate has to be installed already. One start of the game, about ten travels. Every case prints PASS, FAIL or SEE, the last one means a still for the eye.
A case that breaks does not stop the others. run.py stop <run name> finishes a run by hand. run.py logs <run name> reads the logs of the libraries again.
run.py open <run name> [full|fixed] [ru|en] [folder with saves] leaves the game open, run.py step <run name> <method> [arguments] does one thing in it, with the game
in front or behind komp_hidden.py --join.
"""
from contextlib import nullcontext
import json
import os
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
# Before the person of this name, 110 units away, looking at him. Without a name the nearest one. Answers who it is and how far.
BEFORE = """
 local pc=controller() local h=pc:K2_GetPawn() local l=h:K2_GetActorLocation() local best,near
 for _,a in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(a) and a~=h and not a:IsDead() and (arg=="" or a:GetFullName():find(arg)) then
   local b=a:K2_GetActorLocation() local d=(b.X-l.X)^2+(b.Y-l.Y)^2+(b.Z-l.Z)^2
   if not near or d<near then best,near=a,d end
  end
 end
 if not best then return "nobody" end
 local b,way=best:K2_GetActorLocation(),math.rad(best:K2_GetActorRotation().Yaw) local ok
 for _,turn in ipairs({0,30,-30,60,-60}) do
  local a=way+math.rad(turn)
  ok=h:K2_TeleportTo({X=b.X+math.cos(a)*110,Y=b.Y+math.sin(a)*110,Z=b.Z+20},h:K2_GetActorRotation()) if ok then break end
 end
 l=h:K2_GetActorLocation() local c=pc.PlayerCameraManager:GetCameraLocation()
 pc:SetControlRotation({Pitch=math.deg(math.atan(b.Z+60-c.Z,110)),Yaw=math.deg(math.atan(b.Y-l.Y,b.X-l.X)),Roll=0})
 return best:GetFullName():match("[^.]+$").." "..tostring(ok)
"""
WHERE = 'local h=controller():K2_GetPawn() local p=h:K2_GetActorLocation() return ("%.0f %.0f %.0f %d"):format(p.X,p.Y,p.Z,h.ActorValuesPairingComponent:GetIntModifiedActorValue(8))'
MOVE = """
 local x,y,z,yaw=arg:match("^(%S+) (%S+) (%S+) (%S+)$") local pc=controller()
 local ok=pc:K2_GetPawn():K2_TeleportTo({X=tonumber(x),Y=tonumber(y),Z=tonumber(z)},{Pitch=0,Yaw=tonumber(yaw),Roll=0})
 pc:SetControlRotation({Pitch=-10,Yaw=tonumber(yaw),Roll=0}) return tostring(ok)
"""


class Run:
    asked_at = ""                   # the row of the talk before the last answer, see talk()
    each = None                     # called with every look at an open talk, for what stands on the screen beside it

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
            session.say("point", f"{case}_{turn},{cx:.0f},{cy:.0f},{cz:.0f},{(turn + 180) % 360:.0f},{pitch:.0f}")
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

    def god(self, on):
        """`tgm` is a toggle, a second script would make the hero mortal again (REMOTE.md)."""
        if bool(self.g.state.get("god")) != on:
            self.g.console("tgm")
            self.g.keep(god=on)

    def calm(self, on):
        """Nobody fights and nobody walks. Two toggles, the names of the state are those of komp-souls."""
        if bool(self.g.state.get("calm")) != on:
            self.g.console("tcai")
            self.g.console("tai")
            self.g.keep(calm=on, still=on)

    def value(self, number):
        return int(self.g.ask("return tostring(controller():K2_GetPawn().ActorValuesPairingComponent:GetIntModifiedActorValue(tonumber(arg)))", str(number)))

    def strong(self):
        """`setav health 9000` left 52 points in run r3 and three wolves killed the hero. Tried in r4a: setav and modav change nothing, forceav 5000 gives 329."""
        for _ in range(3):
            if self.value(8) >= 300:
                break
            self.g.console("player.forceav health 5000")
            time.sleep(1)
        assert self.value(8) >= 300, self.value(8)

    def watch(self, seconds, until=0):
        """How often and how much health the hero loses, read as fast as the remote answers. until: stop after so many losses."""
        last, times, lost, ends = self.value(8), 0, 0, time.time() + seconds
        while time.time() < ends and not (until and times >= until) and last > 90:
            time.sleep(.1)
            now = self.value(8)
            if now < last:
                times, lost = times + 1, lost + last - now
            last = now
        return times, lost

    def gas(self):
        """The trap 0004C0B3 stands apart from the others. Far, beside, far again: without the repair the gas goes on hurting in the whole dungeon
        once it has touched the hero, the page of the mod says."""
        traps = [(x * UNREAL, -y * UNREAL, z * UNREAL) for x, y, z in self.where("GasEmitterRANDOM01", "^Wendelbek$")]
        self.strong()
        self.calm(True)
        self.god(False)
        home = self.g.ask(WHERE).split()

        def distance():
            return min(math.dist(tuple(map(float, self.g.ask(WHERE).split()[:3])), t) for t in traps) / UNREAL
        away, seen = distance(), self.watch(15)
        self.check("M5891 far from the gas", away > 640 and seen[0] == 0, f"{away:.0f} units away, losses {seen}")
        t = min(traps, key=lambda t: math.dist(t, (1467 * UNREAL, 2051 * UNREAL, 64 * UNREAL)))
        session.say("moved", self.g.ask(MOVE, f"{t[0] + 60:.0f} {t[1]:.0f} {t[2] + 120:.0f} 180"))
        time.sleep(1)
        near, seen = distance(), self.watch(75, 3)
        self.g.still("M5891_near", 1920)
        self.check("M5891 beside the gas", near < 200 and seen[0] > 0, f"{near:.0f} units away, losses {seen}")
        session.say("moved", self.g.ask(MOVE, f"{home[0]} {home[1]} {float(home[2]) + 60:.0f} 0"))
        time.sleep(3)
        away, seen = distance(), self.watch(25)     # a trap blows every 11 s
        self.check("M5891 far again after it was touched", away > 640 and seen[0] == 0, f"{away:.0f} units away, losses {seen}")
        self.calm(False)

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
        """5759: the same wolves, first without a Shield effect, then under GuardShield04, 80 points for 60 s. The game takes far more from the armour the second time, ours the same.
        `modav defendbonus` gave nothing in r4a and the case was green by nothing, so a bite has to take less health the second time. The stills show the rating of the armour."""
        def worn():
            at = self.open("Inventory")
            assert at["tab"] != "-", f"the inventory does not open, health {self.value(8)}"
            rows = dict(x.rsplit("=", 1) for x in self.g.ask(WORN).split(";"))
            stills.append(f"M5759_{time.strftime('%H%M%S')}")
            self.g.still(stills[-1], 1920)
            self.close()
            return rows
        stills = []

        def round_of(seconds):
            self.g.console("player.forceav health 5000")
            before = worn()
            bites, lost = self.watch(seconds)
            after = worn()
            taken = sum(float(before[k]) - float(after[k]) for k in before if k in after)
            session.say("M5759", stills[-1], "bites", bites, "health lost", lost, "wear", round(taken, 3), "a bite", round(taken / max(bites, 1), 4))
            return taken, bites, lost
        self.strong()
        self.god(False)
        self.calm(False)
        for _ in range(2):
            self.g.console("player.placeatme 0006E912 1 200 0")
        time.sleep(4)
        plain = round_of(30)
        self.g.console("player.addspell 00014F0C")
        self.g.console("player.cast 00014F0C player")
        time.sleep(1.5)
        shield = round_of(30)
        self.g.console("killall")
        self.god(True)
        each, pain = ([row[n] / max(row[1], 1) for row in (plain, shield)] for n in (0, 2))
        self.check("M5759 the shield wears nothing out", min(plain[1], shield[1]) >= 5 and plain[0] > 0 and pain[1] < .7 * pain[0] and each[1] <= 1.5 * each[0],
                   f"wear for a bite {each[0]:.3f} without, {each[1]:.3f} with the shield, health for a bite {pain[0]:.1f} and {pain[1]:.1f}")

    def cost(self):
        """5886 beside the compass, its own counting of every whole minute. The quests of more_quests stand in the journal since the start of the set."""
        rows = [x for p in LOGS for f in p.glob("*QuestMarkers*.log") for x in f.read_text("utf8", "replace").splitlines() if re.search("cost:|QuestNames|compass", x)]
        self.say("SEE", "M5886 cost", *rows[-6:])

    def markers_log(self):
        """New lines of the log of 5886 since the last call."""
        text = next(f for p in LOGS for f in p.glob("*QuestMarkers*.log")).read_text("utf8", "replace").splitlines()
        new = text[self.g.state.get("markers", 0):]
        self.g.keep(markers=len(text))
        return [x.split("[I] ", 1)[-1] for x in new]

    def keys(self):
        """5886: the real keys ] and [ in the world, then in the open inventory. The game has to be in front."""
        self.markers_log()
        tracked = []
        for n, code in enumerate((0xDD, 0xDD, 0xDD, 0xDB)):
            self.g.key(code)
            time.sleep(1)
            self.g.still(f"M5886_key{n}", 3840)
            rows = self.markers_log()
            session.say("key", hex(code), rows)
            tracked += [x.split("active quest is now ")[1].split(",")[0] for x in rows if "active quest is now" in x]
        self.check("M5886 every press tracks another quest", len(tracked) == 4 and tracked[3] == tracked[1] and len(set(tracked[:3])) == 3, tracked)
        self.open("Inventory")
        for code in (0xDD, 0xDB):
            self.g.key(code)
        time.sleep(1)
        rows = self.markers_log()
        self.check("M5886 nothing in the inventory", not any("active quest" in x for x in rows), rows)
        self.close()

    def short(self):
        """Run r4 on c5: what r1 to r3 left open."""
        self.god(True)
        self.g.console("set timescale to 0")
        self.case("M5886", self.more_quests)
        self.travel("coc Wendelbek")
        self.case("M5891", self.gas)
        self.case("M5759", self.wear)
        self.case("M5886 cost", self.cost)
        self.case("logs", self.libraries)
        session.say("RESULT", "nothing failed" if not self.bad else "FAILED: " + "; ".join(self.bad), "· for the eye:", "; ".join(self.see))

    def hero(self):
        """The sheet and the inventory of the hero, looked at. Fixed with a hero named in Russian: the measuring of the letters runs in both (bug 280)."""
        for name in ("Stats", "Inventory"):
            at = self.open(name)
            self.g.still("hero_" + name, 3840)
            self.check("the menu opens: " + name, at["tab"] != "-", at, [x for x in self.g.screen("hero_text_" + name) if "Криник" in x or "Krinik" in x][:4])
            self.close()

    def staves(self, language):
        """The names of the 13 blank staves in the language of the edition, read from the rows of the inventory."""
        from komp_staves_look import NUMBER, STAVES
        for number in NUMBER.values():
            self.g.console(f"player.additem {self.form(('KrinikOblivionStaves.esp', number))} 1")
        self.open("Inventory")
        rows = self.g.ask(self.rows).splitlines()
        self.g.still("staves_" + language, 3840)
        self.close()
        wanted = {names[0 if language == "en" else 1] for names in STAVES.values()}
        self.check(f"the 13 names, {language}", wanted <= set(rows), "not there:", sorted(wanted - set(rows)), "without a text:", [r for r in rows if "MISSING" in r])

    def rindir(self):
        """C4 of TC_komp_staves: what the chest behind the shop holds, read beside the open game."""
        from komp_forms import Forms
        self.travel("coc ICMarketDistrictRindirsStaffs")
        forms = Forms(self.g.pid)
        ours = int(self.form(("KrinikOblivionStaves.esp", 0)), 16)
        for chest in (0xCA17E, 0x37CD8):
            held = dict(forms.holds(forms.form(chest)))
            session.say(f"chest {chest:06X}", {f"{k:08x}": v for k, v in held.items()})
            found = {k & 0xffffff: v for k, v in held.items() if k & 0xff000000 == ours}
            if found:
                self.check("C4 blank staves in the shop", len(found) == 13, len(found), "kinds beside", len(held) - len(found), "other things")
        self.g.still("rindir", 3840)

    def talk(self, who="", *answers):
        """Opens a talk by the player's own Activate, then gives the answers whose text holds these words, one after the other. Prints every line and how long it stood."""
        sys.path.insert(0, str(HERE.parent / "komp-voices"))
        from king import TALK
        self.g.ask("controller():SetIgnoreLookInput(false) return 'look input on'")
        session.say("before", self.g.ask(BEFORE, who))
        time.sleep(1)
        self.g.ask(BEFORE, who)
        time.sleep(.6)
        self.g.press("Actions/IA_Game_Actions_Activate", 3)
        rows = self.heard(TALK, 8)
        for words in answers:
            rows = self.answer(rows, words)
        return rows

    def options(self, rows):
        """{number: words} of the answers the menu offers in its last row."""
        return dict(x.split("=", 1) for x in rows[-1].split("\t")[4].split(" / ") if "=" in x)

    def answer(self, rows, words):
        """The answer that holds these words. Returns what he says to it, up to two seconds of silence."""
        from king import ANSWER, TALK
        options = self.options(rows)
        hit = next((k for k, v in options.items() if words.lower() in v.lower()), None)
        assert hit is not None, f"no answer with «{words}»: {options}"
        self.asked_at = rows[-1]                    # what stood there before the answer: the line of the greeting stays in the model until he speaks again
        told = self.g.ask(ANSWER, hit)
        assert told.startswith("answered"), told
        rows = self.heard(TALK, 45)                 # two long lines take twenty seconds. Whoever is cut short here is closed in the middle of a line later, bug 274
        if all(r == self.asked_at for r in rows):
            session.say("DEAF", f"the answer «{options[hit]}» has changed nothing, he goes on with", rows[-1][:120])
        return rows

    def heard(self, reader, longest):
        """The lines of an open talk until it has been silent for two seconds."""
        rows, since, quiet, ends = [], time.time(), 0, time.time() + longest
        while time.time() < ends and quiet < 8:
            time.sleep(.25)
            now = self.g.ask(reader)
            if self.each:
                self.each()
            part = now.split("\t")
            shown = len(part) > 3 and part[2] == "true" and part[3]
            quiet = 0 if shown else quiet + 1
            if not rows or now != rows[-1]:
                if rows and len(rows[-1].split("\t")) > 3 and rows[-1].split("\t")[2] == "true":
                    line = rows[-1].split("\t")[3]
                    session.say(f"LINE stood {time.time() - since:.1f} s, {len(line)} letters:", line)
                rows.append(now)
                since = time.time()
        session.say("ANSWERS", rows[-1].split("\t")[-1] if rows else "nothing")
        return rows

    # what has to outlive a restart, B9 and B10 of the altars and staves, D4 of the soul gems. The run names end in a and b, their facts lie beside them
    def altars(self):
        """The stand of komp-souls in this open game, with the installed modules and the plugin of the pack."""
        sys.path.insert(0, str(HERE.parent / "komp-souls"))
        import staves_run as S
        from komp_staves_look import STAVES
        self.god(True)
        self.calm(True)
        S.A.RUNS = WORK / "runs"
        S.STAFF = tuple(n.lower() for n in STAVES["UnenchantedStaff01"][:2])
        return S, S.Staves(self.g.run.name)

    def keepsakes(self):
        """A bought spell, an enchanted sword, a staff that was used, a worn gem, a started gem and a blank staff, then a save."""
        S, a = self.altars()
        from souls import GEMS, GRAND, RAT, Souls
        a.dress(100)
        a.guard("B3", a.b3)
        a.guard("B5", a.b5)
        staff, *_ = a.make(S.A.FIRES, "Komp fire staff", 50)
        a.facts["staff"] = staff
        a.note("staff made", bool(staff), staff)
        a.place()
        a.console("player.equipitem " + staff)
        a.drawn()
        shots = [a.shoot(staff, 600) for _ in range(3)]
        a.note("S-B2 on the pack", max(shots) > 0, "taken", shots)
        a.sweep()
        rats = Souls(str(self.g.run))
        for number in GEMS:
            rats.console(f"player.removeitem {number} 999")
        rats.console(f"player.additem {GRAND} 1")
        for _ in range(2):
            rats.trap(RAT)
        self.g.state = json.loads(self.g.state_file.read_text())

    def recharge(self, gem="Великий камень душ"):
        """B10: the window of the gem, R as the hand presses it, what the module wrote. The game has to be in front."""
        from texts import Texts
        sys.path.insert(0, str(HERE.parent / "komp-souls"))
        from wear import CLICK, FIELDS
        g = Texts(self.g.run)
        log = WIN / "OBSE/Plugins/KrinikOblivionSmartSoulGems.log"
        before = len(log.read_text("ascii", "replace").splitlines())
        self.open("Inventory")
        session.say(g.ask(FIELDS), g.ask(CLICK, gem))
        time.sleep(1.5)
        session.say("window", [r for r in g.screen("B10_window") if re.search("/|осох|taff|аряд", r)][:12])
        g.key(0x52)
        time.sleep(1.5)
        session.say("after", [r for r in g.screen("B10_after") if re.search("/|осох|taff|аряд", r)][:12])
        rows = log.read_text("ascii", "replace").splitlines()[before:]
        self.check("B10 the staff is charged by a gem", any("worn" in r for r in rows), rows)
        g.key(0x1B)
        time.sleep(1)
        if g.ask('return FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing()') == "true":
            self.close()

    def save(self):
        from souls import Souls
        Souls.save(self.g)

    def after_restart(self):
        """B9 in the second game: the sword and the staff are his, the spell still burns with 200."""
        S, a = self.altars()
        S.Staves.second(a)

    # pictures of menus for the notes, asked for by the seat docs045: no counter of frames, no messages at the left
    def quiet_screen(self):
        self.g.console("Altar.GraphicsOptions.ShowFPS 0")
        self.scene.send("stow")
        time.sleep(7)

    def altar(self, language, again=""):
        """The altar of enchanting: blank staves by their names, a grand gem, the page of fire damage with its range and a strength of 50."""
        sys.path.insert(0, str(HERE.parent / "komp-souls"))
        import staves_run as S
        from komp_staves_look import NUMBER, STAVES
        self.god(True)
        self.calm(True)
        S.A.RUNS = WORK / "runs"
        S.STAFF = tuple(n.lower() for n in STAVES["UnenchantedStaff01"][:2])
        a = S.Staves(self.g.run.name)
        a.dress(100)
        for key in () if again else ("UnenchantedStaff01", "UnenchantedBonesStaff", "UnenchantedCrystalStaff", "UnenchantedIceStaff"):
            a.console(f"player.additem {self.form(('KrinikOblivionStaves.esp', NUMBER[key]))} 1")
        if not again:
            a.console(f"player.additem {S.A.GEMS[1600]} 1")
            a.purse(1000)
        self.quiet_screen()
        a.lay(S.STAFF, 1600)
        a.choose(S.A.FIRES)
        for _ in range(3):
            if re.search("цел|target|расст", a.range()[1].lower()):
                break
            a.ask('FindFirstOf("VEffectSettingsMenuViewModel"):RegisterSendClickedRange() return "range"')
            time.sleep(.6)
        # the slider under the real pointer, a call of the model changes the number and leaves the slider where it was
        if os.environ.get("KOMP_HIDDEN"):
            a.scroll(0, 27)         # no pointer there, the page of the settings shows 3, the altar behind it the right number
        else:
            self.g.click(2800, 996)
            self.g.hover(2300, 1700)
            time.sleep(.8)
        self.g.still("altar_page_" + language + again, 3840)
        self.say("SEE", "altar page", a.range(), a.ask(S.A.PAGE))
        a.okay()
        self.g.still("altar_done_" + language + again, 3840)
        a.leave()
        self.g.state = json.loads(self.g.state_file.read_text())

    def gem(self, language):
        """A grand gem with the souls of three rats, 450 of 1600, in the list of the altar and in the window of the recharge."""
        sys.path.insert(0, str(HERE.parent / "komp-souls"))
        import staves_run as S
        from souls import GEMS, GRAND, RAT, Souls
        self.god(True)
        self.calm(True)
        S.A.RUNS = WORK / "runs"
        rats = Souls(str(self.g.run))
        rats.dress()
        for number in GEMS:
            rats.console(f"player.removeitem {number} 999")
        rats.console(f"player.additem {GRAND} 1")
        for _ in range(3):
            rats.trap(RAT)
        self.quiet_screen()
        a = S.Staves(self.g.run.name)
        a.keep(still=True)
        a.console(f"player.additem {S.A.SWORD} 1")
        time.sleep(6)
        a.use_altar(S.A.ENCHANTING, "VEnchantmentMenuViewModel")
        rows = a.items()
        a.click(next(r for r in rows if r["list"] == "ItemsList" and any(w in r["name"].lower() for w in S.A.SWORDS)))
        self.scene.send("altarselect", "gem")
        time.sleep(1.5)
        self.g.still("gem_" + language, 3840)
        self.check("a gem of 450", any("450/1600" in r["soul"] for r in a.items()), [r["soul"] for r in a.items() if r["soul"]])
        a.leave()
        self.g.state = json.loads(self.g.state_file.read_text())

    def compass(self, language):
        """The compass with the hour at the lake, the weapon away. A fresh start of the test save, before any travel."""
        self.quiet_screen()
        self.g.still("compass_" + language, 3840)

    # single steps of an open game, run.py step
    def mouse(self, label, x, y, click=""):
        """The real pointer on a point of the 3840 x 2160 screen, a click when asked, a still. The game has to be in front."""
        self.g.focus()
        self.g.hover(int(x) - 40, int(y) - 40)
        time.sleep(.2)
        self.g.hover(int(x), int(y))
        time.sleep(1)
        if click:
            self.g.click(int(x), int(y))
            time.sleep(1)
        self.g.still(label, 3840)

    def type(self, x, y, text):
        """A click into a field and the letters of the keyboard, Russian ones too, as a player gives a name. The old text goes first."""
        import ctypes as ct
        import ctypes.wintypes as wt
        user = ct.windll.user32

        class Key(ct.Structure):
            _fields_ = [("vk", wt.WORD), ("scan", wt.WORD), ("flags", wt.DWORD), ("time", wt.DWORD), ("extra", ct.c_size_t)]

        class Input(ct.Structure):
            _fields_ = [("type", wt.DWORD), ("ki", Key), ("pad", ct.c_ubyte * 8)]
        self.g.click(int(x), int(y))
        self.g.key(0x23)
        for _ in range(30):
            user.keybd_event(8, 14, 0, 0)
            user.keybd_event(8, 14, 2, 0)
            time.sleep(.03)
        for c in text:
            for up in (0, 2):
                e = Input(1, Key(0, ord(c), 4 | up, 0, 0))
                assert user.SendInput(1, ct.byref(e), ct.sizeof(e)) == 1
                time.sleep(.04)
        time.sleep(.8)

    def map(self, label="map"):
        """The world map with the quests of more_quests, the whole province on the screen."""
        self.open("Map")
        self.g.ask(WHOLE)
        time.sleep(1.5)
        self.g.still(label, 3840)

    def con(self, *lines):
        for line in lines:
            self.g.console(line)

    def lua(self, file, arg=""):
        print(self.g.ask(Path(file).read_text("utf8"), arg))

    def ring(self, label, x, y, z, distance, height, *turns):
        """Tries for a point of shots.json: stills all around a thing, its place in game units."""
        self.around(label, (float(x), float(y), float(z)), float(distance), float(height), [int(t) for t in turns])

    def look(self, *rows):
        """Stills of the free camera: label,x,y,z,yaw,pitch in Unreal units."""
        for row in rows:
            label, *numbers = row.split(",")
            self.look_from(label, *map(float, numbers))
        self.scene.send("wcam", "stop")

    def shots(self, only=""):
        """The pairs for the notes: every row of shots.json on the candidate and on the build before it, one point, one hour, one weather. only: names of places."""
        self.god(True)
        self.strong()               # a wounded hero has blood at the edges of the picture
        self.g.console("set timescale to 0")
        for place in json.loads((HERE / "shots.json").read_text("utf8")):
            if only and place["name"] not in only.split(","):
                continue
            self.travel(place["go"])
            for part in place["parts"]:
                self.con(*part.get("console", ()))
                time.sleep(part.get("wait", 4))
                self.case(place["name"], lambda part=part: self.look(*part["stills"]))
            self.say("SEE", place["name"])
        self.g.console("set gamehour to 12")

    def third(self):
        """What was red in r2, on the repaired map script: the tab in a town, the change to the world in a dungeon, the wear under a shield."""
        self.god(True)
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
        self.god(True)
        g.console("set timescale to 0")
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
        self.case("M5891", self.gas)
        self.case("logs", self.libraries)
        session.say("RESULT", "nothing failed" if not self.bad else "FAILED: " + "; ".join(self.bad), "· for the eye:", "; ".join(self.see))

    def photos(self):
        """For the notes of the release: one point, one hour, one weather, no interface. Run it on the candidate and on the build before it, the names of the stills are the same."""
        g = self.g
        self.god(True)
        g.console("set timescale to 0")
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
        self.god(True)
        self.g.console("set timescale to 0")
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


def begin(name, edition="full", language="ru", saves=None):
    """The game of an installed edition stays open, its cases are single steps. turn.py has the lock."""
    from turn import SAVES as EACH, mine
    mine()
    session.start(WORK / "runs" / name, WHO, saves or EACH[edition, language], language)


def step(name, what, *rest):
    case = Run(WORK / "runs" / name)
    case.case(what, lambda: getattr(case, what)(*rest))
    raise SystemExit(1 if case.bad else 0)


if __name__ == "__main__":
    if sys.argv[1] == "go":
        go(*sys.argv[2:5])
    elif sys.argv[1] in ("open", "step"):
        {"open": begin, "step": step}[sys.argv[1]](*sys.argv[2:])
    elif sys.argv[1] == "logs":
        libraries(WORK / "runs" / sys.argv[2])
    else:
        session.stop(WORK / "runs" / sys.argv[2])
