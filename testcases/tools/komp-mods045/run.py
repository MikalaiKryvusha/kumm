"""The small mods and the map of 0.4.5 in the game: run.py go <run name>, cases of testcases/TC_komp_mods045.md. Start it through komp_hidden.py. [NOT-TESTED]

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
        except Exception as e:      # the next case may still be told apart, a dead game may not
            self.say("FAIL", name, "stopped:", repr(e)[:300])
            if not session.running():
                raise SystemExit("the game is gone")

    def fresh(self, pattern):
        """New lines of UE4SS.log since the last call."""
        with LOG.open("rb") as f:
            f.seek(self.since)
            new = f.read().decode("utf8", "replace")
        self.since += len(new.encode("utf8", "replace"))
        return [x.split("] ", 1)[-1].strip() for x in new.splitlines() if re.search(pattern, x)]

    # places
    def travel(self, line, seconds=50):
        self.g.console(line)
        time.sleep(seconds)         # REMOTE.md: no command within 45 s of a travel
        session.say("at", self.g.ask(WHERE), "after", line)

    def around(self, case, spot, distance, height, turns=(0, 120, 240)):
        """Stills of a thing from the free camera. spot: its place in game units."""
        x, y, z = spot[0] * UNREAL, -spot[1] * UNREAL, spot[2] * UNREAL
        for turn in turns:
            a = math.radians(turn)
            cx, cy, cz = x + math.cos(a) * distance, y + math.sin(a) * distance, z + height
            pitch = math.degrees(math.atan2(z + height * .25 - cz, distance))
            self.scene.send("wcam", f"{cx:.0f} {cy:.0f} {cz:.0f} {turn + 180:.0f} {pitch:.0f}")
            time.sleep(2)
            self.g.still(f"{case}_{turn}", 3840)
        self.scene.send("wcam", "stop")
        self.say("SEE", case, len(turns), "stills")

    @staticmethod
    def where(base, cell):
        _, found = placed.places(base, cell)
        return [row[1:4] for rows in found.values() for row in rows]

    # the menu
    def state(self):
        text = self.g.ask(STATE)
        return dict(x.split("=") for x in text.split())

    def open(self, name):
        self.g.ask(self.open_action, name)
        time.sleep(2.5)
        return self.state()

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
            self.check(f"map in {place}, from the quests", at.get("page") == "1", at, self.fresh(r"AutoLocalMap"))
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

    def quests(self):
        self.open("Map")
        text = self.g.ask(ICONS, "1")
        session.say(text)
        count = int(text.split()[0])
        for i in range(1, min(count, 4) + 1):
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
        for n, spell in enumerate(("000A97A7", "000A97A8")):
            self.g.console(f"player.cast {spell} player")
            time.sleep(3)
            self.g.still(f"M4994_{n}", 3840)
        self.say("SEE", "M4994 icons of both spells")

    def chorrol(self):
        alembic, case = (self.where(base, "^ChorrolMagesGuild$")[0] for base in ("ApparatusAlembicNovice", "DisplayCaseRed02Door"))
        self.around("M5577_alembic", alembic, 75, 45)
        self.around("M5532_case", case, 170, 90)

    def cabin(self, name):
        self.g.console("set gamehour to 12")
        time.sleep(4)
        self.g.still(f"M5732_{name}", 3840)
        self.say("SEE", f"M5732 {name} at noon")

    def street(self):
        self.g.ask('controller():SetControlRotation({Pitch=-25,Yaw=controller():K2_GetPawn():K2_GetActorRotation().Yaw,Roll=0}) return "down"')
        self.g.walk(90)
        self.g.still("M5262_street", 3840)
        self.say("SEE", "M5262 a street of Leyawiin")

    def nirnroot(self):
        x, y, z = -51528, 25602, 6597
        self.g.console("set gamehour to 0")
        time.sleep(5)
        self.around("M5229_nirnroot", (x, y, z), 260, 90)

    def pack(self):
        """The pack itself, asked for by main045: the staff by its Russian name, the compass with the hour and the counter of frames. The number stands on the title still."""
        self.g.still("P_compass_and_counter", 3840)
        self.g.console("player.additem " + self.form(("KrinikOblivionStaves.esp", 0x800)) + " 1")
        self.open("Inventory")
        names = [x for x in self.g.ask(self.rows).splitlines() if "осох" in x or "taff" in x]
        self.close()
        self.check("P the blank staff has a Russian name", any("осох" in x for x in names), names)
        self.say("SEE", "P compass, hour, counter, number under the logo")

    def libraries(self):
        libraries(self.g.run)
        problems = [x for x in LOG.read_text("utf8", "replace").splitlines() if re.search(r"AutoLocalMap\] Error|MToCloseMap.*rror|\[Lua\].*rror", x)]
        self.check("no error of a script", not problems, problems[:5])

    def all(self):
        g = self.g
        for line in ("tgm", "set timescale to 0"):
            g.console(line)
        self.case("P", self.pack)
        self.map_cases("the open world", 1)
        self.case("M5886", self.quests)
        self.travel("positionworld -51250 25450 6650 0 Tamriel")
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
        self.travel("coc FortAsh01")
        self.case("M5213", lambda: self.around("M5213_brazier", self.where("^Brazier02$", "^FortAsh01$")[0], 330, 120))
        self.travel("coc Wendelbek")
        self.map_cases("a dungeon", 0)
        self.case("K4 K5 K6", self.button)
        g.console("tgm")            # mortal for the gas
        self.case("M5891", self.gas)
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


def go(name, held=""):
    """held: turn.py has the lock and keeps it."""
    folder = WORK / "runs" / name
    assert not folder.exists(), "the run name is taken"
    with nullcontext() if held else session.with_lock(WHO, "the small mods and the map of 0.4.5, one start", 25):
        try:
            session.start(folder, WHO, SAVES)
            Run(folder).all()
        finally:
            if folder.exists():
                session.stop(folder)


if __name__ == "__main__":
    if sys.argv[1] == "go":
        go(*sys.argv[2:4])
    elif sys.argv[1] == "logs":
        libraries(WORK / "runs" / sys.argv[2])
    else:
        session.stop(WORK / "runs" / sys.argv[2])
