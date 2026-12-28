"""KrinikOblivionManager and KrinikOblivionCharacterSaver without a second thread, KUMM bug 281, cases of testcases/TC_komp_lua281.md.
[TESTED: 24 December 2026, testcases/reports/2026-12-24_komp046_lua281.md. `editor` too. S2 prints one FAIL for the movement, it is held until the editor is left, S9 is the answer]

  komp_lua281.py turn <pack he plays>     everything: lock, trial pack Full RU with the menu and the editor, Full EN with the menu, his pack back, lock free
  komp_lua281.py guest <lock name>        only the two runs, inside the turn of another seat that holds the lock of that name and has kept his build. The trial
                                          pack stays installed, the seat brings his build back with its own tool. The launcher does not put an older pack over a
                                          newer one: the trial pack to Russian by komp_switch.ps1, then komp_restore.py, 24 December 2026
  komp_lua281.py editor <lock name>       the character editor alone in the Full RU that is installed, the two mods of the branch swapped in and taken out again,
                                          komp_swap.py. One start, about three minutes
  komp_lua281.py take <pack he plays> · install <ru|en> · cases <ru|en> <run name> · back <pack he plays> · give      the same steps one by one
  komp_lua281.py stop <run name>          the end by hand after a run that broke

<pack he plays>: the folder with catalog.json and payload of the installed build, its catalogue has to be the installed recipe, else nothing is touched.
The trial pack comes from tools/pack050/build.py of the branch, PACK below. The game stands on a hidden desktop, komp_hidden.py, nothing appears on his screen.
Every case prints PASS, FAIL or SEE, the last one means a still for the eye. A case that breaks does not stop the others, the game stays guarded by komp_run.ps1.
The files the editor writes are called L281_*, only these are deleted again.
"""
import base64
import ctypes as ct
import ctypes.wintypes as wt
import json
import os
from pathlib import Path
import re
import runpy
import struct
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045"), str(HERE / "komp-voices"), str(HERE / "komp-combat")]
import komp_session as session  # noqa: E402
import turn  # noqa: E402
from komp_swap import swapped  # noqa: E402

WORK, WHO = KUMM / ".work/lua281", os.environ.get("KOMP_LUA281_WHO", "kumm-lua281")  # a guest hands the name on to the process on the hidden desktop
PACK = Path(os.environ.get("KOMP_LUA281_PACK", KUMM / ".work/gold/t3"))
turn.WHO, turn.WORK, turn.KEEP, turn.COMPASS = WHO, WORK, WORK / "his", []  # since 0.4.5 the compass belongs to the pack
GAME, WIN = turn.GAME, turn.GAME / "OblivionRemastered/Binaries/Win64"
LOG, PRESETS = WIN / "ue4ss/UE4SS.log", WIN / "ue4ss/Mods/KrinikOblivionCharacterSaver/Presets"
HELPER = "KrinikOblivionFeedback.exe"
WORDS = {"ru": ("Отзыв", "Продолжить", "Начать новую игру"), "en": ("Feedback", "Continue", "")}

GROUP = """
 local panel=FindFirstOf("WBP_LegacyMenu_Main_C").ButtonPanel
 for i=0,panel:GetChildrenCount()-1 do local g=panel:GetChildAt(i)
  if g:GetFName():ToString()=="KrinikManagerPanel" then
   local out={"group="..tostring(g:GetVisibility())}
   for j=0,g:GetChildrenCount()-1 do out[#out+1]=("%.2f"):format(g:GetChildAt(j):GetRenderOpacity()) end
   return table.concat(out," ")
  end
 end
 return "no group"
"""
# The page of the mod by the names of its own widgets, komp_blink107.lua went the same way.
PAGE = """
 local menu=FindFirstOf("WBP_Modern_CharacterCreationMenu_C") assert(valid(menu) and menu:IsVisible(),"the editor is not open")
 local function child(w,name)
  for i=0,w:GetChildrenCount()-1 do local c=w:GetChildAt(i) if c:GetFName():ToString():find("^"..name) then return c end end
  error("no "..name)
 end
 local content=child(menu.PageSwitcher:GetSwitcher():GetChildAt(5),"KCSContent")
 local dialog=child(child(menu.PageSwitcher:GetParent():GetParent():GetParent(),"KCSShade"),"KCSDialog")
 local function buttons(w)
  local out={}
  for i=0,w:GetChildrenCount()-1 do local c=w:GetChildAt(i) if c:GetClass():GetFName():ToString():find("IDButtonText") then out[#out+1]=c end end
  return out
 end
 local function head()
  for _,item in ipairs(menu:GetOwningPlayer():K2_GetPawn():K2_GetComponentsByClass(StaticFindObject("/Script/Engine.SkeletalMeshComponent"))) do
   local m=item:get() if valid(m) and m:GetClass():GetFName():ToString()=="VHumanoidHeadComponent" then return m end
  end
  error("no head")
 end
"""
STATE = PAGE + """
 local pc=menu:GetOwningPlayer()
 return ("target=%s opacity=%.2f enabled=%s yaw=%.2f look=%s move=%s"):format(tostring(pc:GetViewTarget():GetAddress()),menu:GetRenderOpacity(),
  tostring(menu:GetIsEnabled()),pc:K2_GetPawn().Mesh.RelativeRotation.Yaw,tostring(pc:IsLookInputIgnored()),tostring(pc:IsMoveInputIgnored()))
"""
TAB = PAGE + """
 local b=menu.Header.ButtonsBox:GetChildAt(tonumber(arg))
 b["BndEvt__WBP_Modern_CharacterCreation_HeaderButton_Button_K2Node_ComponentBoundEvent_0_OnButtonPressedEvent__DelegateSignature"](b)
 return "index "..menu.Header.CurrentIndex
"""
PRESS = PAGE + """
 local home,n=arg:match("(%a+) (%d)") local b=buttons(home=="page" and content or home=="card" and child(content,"KCSCard") or dialog)[tonumber(n)]
 assert(valid(b) and b:GetIsEnabled(),"no such button") b:BP_OnClicked() return "pressed "..arg
"""
ROW = PAGE + """
 local rows=child(content,"KCSScroll")
 for i=0,rows:GetChildrenCount()-1 do local b=rows:GetChildAt(i):GetChildAt(0)
  local ok,text=pcall(function() return b.Label:GetText():ToString() end) if not ok then text=b.Label.text_block:GetText():ToString() end
  if text==arg then b:BP_OnClicked() return "row "..i end
 end
 return "no row of "..rows:GetChildrenCount()
"""
NAME = PAGE + ' child(dialog,"KCSFileName"):SetText(FText(arg)) return child(dialog,"KCSFileName"):GetText():ToString()'
SHOWN = PAGE + ' return "dialog="..tostring(dialog:IsVisible()).." card="..tostring(child(content,"KCSCard"):IsVisible()).." index="..menu.Header.CurrentIndex'
# «Save», and the lids held closed for the given time from that frame on, a remote call is slower than an eye. The game writes the same morph target itself.
# «cancel» presses «Cancel» so many milliseconds behind «Save», 0 is the same frame.
SAVE = PAGE + """
 local held,cancel=arg:match("(%-?%d+) (%-?%d+)") held,cancel=tonumber(held),tonumber(cancel)
 local yes,no=table.unpack(buttons(dialog)) local mesh,began=head(),os.clock()
 local function lids()
  if not valid(mesh) then return end
  local on=(os.clock()-began)*1000<held
  mesh:SetMorphTarget(FName("Blink"),on and 1 or 0,false)
  if on then ExecuteInGameThreadAfterFrames(1,lids) end
 end
 if held>0 then lids() end
 yes:BP_OnClicked()
 if cancel==0 then no:BP_OnClicked() elseif cancel>0 then ExecuteInGameThreadWithDelay(cancel,function() if valid(no) then no:BP_OnClicked() end end) end
 return "saved, lids "..held..", cancel "..cancel
"""

user = ct.WinDLL("user32")


def helpers():
    out = subprocess.run(["tasklist", "/NH", "/FO", "CSV", "/FI", "IMAGENAME eq " + HELPER], capture_output=True).stdout
    return {int(x) for x in re.findall(rb'^"[^"]+","(\d+)"', out, re.M)}


def children(pid):
    """Commands the game has started and that are still there."""
    command = f"Get-CimInstance Win32_Process -Filter 'ParentProcessId={pid}' | ForEach-Object {{ $_.Name }}"
    return subprocess.run(["powershell.exe", "-NoProfile", "-Command", command], capture_output=True, text=True).stdout.split()


def windows(pid):
    found = []

    @ct.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
    def each(h, _):
        owner = wt.DWORD()
        user.GetWindowThreadProcessId(h, ct.byref(owner))
        if owner.value == pid and user.IsWindowVisible(h):
            found.append(h)
        return True
    user.EnumWindows(each, 0)
    return found


class Run:
    def __init__(self, folder, language):
        from komp_live import Live, scene
        self.folder, self.language, self.scene, self.bad = Path(folder), language, scene, []
        self.pid = scene.channel.wait(95)[0]
        assert self.pid == int((self.folder / "game.txt").read_text()), "another game process"
        self.g, self.since, self.mine = Live(folder), 0, set()

    def check(self, case, ok, *facts):
        session.say("PASS" if ok else "FAIL", case, *facts)
        if not ok:
            self.bad.append(case)

    def case(self, name, body):
        try:
            body()
        except (Exception, SystemExit) as e:    # the errors of the remote are SystemExit
            self.check(name, False, "stopped:", repr(e)[:300])
            if not session.running():
                raise SystemExit("the game is gone")

    def ask(self, body, arg=""):
        answer = self.g.lua(body, arg)
        assert answer.startswith("OK"), answer
        return answer[3:]

    def fresh(self, pattern="KrinikOblivion"):
        """New lines of UE4SS.log since the last call."""
        with LOG.open("rb") as f:
            f.seek(self.since)
            new = f.read()
            self.since = f.tell()
        return [x for x in new.decode("utf8", "replace").splitlines() if re.search(pattern, x)]

    def until(self, test, seconds, step=.25):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            if test():
                return True
            time.sleep(step)
        return False

    def widget(self, text):
        return self.scene.send("widgets", text)[3:].strip()

    # the main menu
    def menu(self):
        self.scene.send("selftest")
        assert self.until(lambda: self.widget("TitleScreen"), 45), "no title screen"
        self.scene.send("titleclick")
        assert self.until(lambda: self.widget(WORDS[self.language][1]), 45), "no main menu"
        time.sleep(3)
        lines, group = self.fresh(), self.ask(GROUP)
        self.check("M1 build 2 of the manager", any("KrinikOblivionManager 1.0.0 build 2 " in x for x in lines))
        self.check("M1 logo, version and button", group.endswith("1.00 1.00 1.00"), group)
        self.check("M1 the button speaks the language of the edition", self.widget(WORDS[self.language][0]) and not self.widget("лаунчере") and not self.widget("launcher feedback"))
        wrong = [x for x in lines if "[KrinikOblivionManager]" in x and "ready" not in x or re.search(r"Krinik\w+.*(attempt to|stack traceback)", x)]
        self.check("M1 no error of the manager", not wrong, wrong[:3])
        self.g.still("menu_" + self.language, 3840)
        session.say("SEE", "M1 the still of the menu")

    def press(self):
        before = helpers()
        self.scene.send("feedback")
        self.until(lambda: helpers() - before, 12)
        self.mine |= helpers() - before
        return helpers() - before

    def feedback(self):
        assert not helpers(), "a feedback window is open already"
        first = self.press()
        self.check("M2 one feedback program", len(first) == 1 and self.until(lambda: windows(min(first)), 15), first)
        self.scene.send("feedback")
        time.sleep(6)
        self.check("M3 the second press brings the same window", helpers() == first, helpers())
        left = [x for x in children(self.pid) if x.lower() == "cmd.exe"]
        self.check("M3 no command waits behind the game", not left, left)
        self.check("M3 the game answers", self.ask(GROUP).endswith("1.00 1.00 1.00"))
        self.shut(first)
        second = self.press()
        self.check("M4 the third press opens it anew", len(second) == 1 and self.until(lambda: windows(min(second)), 15), second)
        lines = [x for x in self.fresh() if "[KrinikOblivionManager]" in x]
        self.check("M4 nothing refused in the log", not lines, lines[:3])
        return second

    def shut(self, pids):
        """The player's X of the window. Only programs this run has started."""
        for pid in pids & self.mine:
            for h in windows(pid):
                user.PostMessageW(h, 0x10, 0, 0)
        self.check("the feedback window closes", self.until(lambda: not (helpers() & pids), 15), helpers())

    # the character editor
    def editor(self):
        self.fresh()
        self.scene.send("newgame")
        time.sleep(3)
        self.scene.send("message", WORDS[self.language][2])
        movie = 'local m=FindFirstOf("WBP_LegacyMenu_Main_C") return tostring(valid(m) and m.IsNewGameLocked and m.BinkMainIntroVideo:IsVisible() and not m.ButtonPanel:IsVisible())'
        assert self.until(lambda: self.ask(movie) == "true", 40, 1), "no opening movie"   # skipintro before it blocks the channel for good
        time.sleep(2)
        self.scene.send("skipintro")
        seen = []
        ready = self.until(lambda: seen.extend(self.fresh("KrinikOblivionCharacterSaver")) or any("Character editor ready" in x for x in seen), 90, 1)
        self.check("S1 the editor is ready", ready, seen[-1:])
        time.sleep(8)
        self.ask(TAB, "5")
        time.sleep(1)
        self.check("S1 the page is open", "index=5" in self.ask(SHOWN))

    def save(self, name, held=0, cancel=-1):
        """Export to the end, as the hand does it. (file, new lines, state before, state after, seconds until the view was back)"""
        file = PRESETS / (name + ".json")
        assert name.startswith("L281_") and not file.exists(), name
        for step in ("page 2", "dialog 1"):
            self.ask(PRESS, step)
            time.sleep(.5)
            session.say("INFO", name, step, self.ask(STATE).split("yaw")[1])
        assert self.ask(NAME, name) == name
        before = self.ask(STATE)        # behind the window for the name: in run ru_0835 the hero was held since that window had opened
        self.fresh()
        lines, began = [], time.monotonic()
        self.ask(SAVE, f"{held} {cancel}")
        self.until(lambda: lines.extend(self.fresh("KrinikOblivionCharacterSaver")) or any("view restored" in x for x in lines), 12)
        seconds = time.monotonic() - began
        time.sleep(1)
        lines += self.fresh("KrinikOblivionCharacterSaver")
        return file, lines, before, self.ask(STATE), seconds

    def picture(self, file):
        """The portrait of an export as a file for the eye. Its width and height."""
        raw = base64.b64decode(json.loads(file.read_text("utf8"))["PortraitPNG"])
        (self.folder / (file.stem + ".png")).write_bytes(raw)
        return struct.unpack(">II", raw[16:24]) if raw[:8] == b"\x89PNG\r\n\x1a\n" else None

    def portrait(self, case, name, held):
        file, lines, before, after, seconds = self.save(name, held)
        self.check(case + " the file is there", file.exists() and any("export completed" in x for x in lines), "%.1f s" % seconds, lines[-3:])
        if not file.exists():
            return
        tries = next((int(x) for line in lines for x in re.findall(r"blink retries=(\d+)", line)), None)
        self.check(case + (" the eye was waited for" if held else " no waiting"), tries is not None and (tries > 0) == (held > 0), "retries", tries)
        self.check(case + " view, control and hero as before", before == after, before, "|", after)
        self.check(case + " the portrait is a picture of 512", self.picture(file) == (512, 512))
        session.say("SEE", case, "open eyes, no menu in the picture:", self.folder / (name + ".png"))

    def refused(self, case, name, held=0, cancel=-1):
        file, lines, before, after, _ = self.save(name, held, cancel)
        self.check(case + " no file", not file.exists() and not any("completed" in x for x in lines), lines[-3:])
        self.check(case + " view, control and hero as before", before == after and any("view restored" in x for x in lines), before, "|", after)
        shown = self.ask(SHOWN)
        self.check(case + (" the window is gone" if cancel >= 0 else " the window stays and says why"), f"dialog={str(cancel < 0).lower()}" in shown, shown)
        if cancel < 0:
            self.g.still(name, 1920)
            session.say("SEE", case, "«Глаза закрыты» in the window")
            self.ask(PRESS, "dialog 2")
            time.sleep(.5)
        time.sleep(2.5)
        left = sorted(p.name for p in PRESETS.glob("capture*"))
        self.check(case + " no picture is left behind", not left, left)

    def holds(self):
        """S8. Who holds the hero in the editor: the window for the name is opened and closed again, no portrait is taken."""
        rows = [("the page", self.ask(STATE))]
        for step in ("page 2", "dialog 1", "dialog 2"):
            self.ask(PRESS, step)
            time.sleep(.7)
            rows.append((step, self.ask(STATE)))
        for label, state in rows:
            session.say("INFO", "S8", label, state.split("yaw")[1])
        self.check("S8 the window for the name leaves the hero as he was", rows[0][1] == rows[-1][1], rows[0][1], "|", rows[-1][1])

    def leave(self):
        """S9. The editor is finished and the hero walks in his cell."""
        from king import DONE, NAME as HERO
        from cases import PRESS as MOVE       # through the input of the game, a real key would go to the screen of the player
        self.ask(HERO, "Проба")
        self.ask(DONE)
        time.sleep(2.5)
        asks = 'local vm=FindFirstOf("VMessageMenuViewModel") return valid(vm) and vm:GetMessage():ToString() or ""'
        question = self.ask(asks)
        session.say("INFO", "S9 the game asks:", question[:120])
        if "Вы уверены, что хотите выбрать" in question:
            self.scene.send("message", "Вы уверены, что хотите выбрать")
        self.until(lambda: self.ask(HERO, "Проба") == "no editor", 30, 1)
        time.sleep(6)
        flags = 'local pc=controller() return "look="..tostring(pc:IsLookInputIgnored()).." move="..tostring(pc:IsMoveInputIgnored())'
        place = 'local p=controller():K2_GetPawn():K2_GetActorLocation() return ("%.0f %.0f"):format(p.X,p.Y)'
        held, start = self.ask(flags), [float(x) for x in self.ask(place).split()]
        self.ask(MOVE, "Movement/IA_Game_Movement_MovementForward 50")
        time.sleep(2)
        end = [float(x) for x in self.ask(place).split()]
        way = ((end[0] - start[0]) ** 2 + (end[1] - start[1]) ** 2) ** .5
        self.g.still("cell", 1920)
        self.check("S9 the hero walks after the editor", held == "look=false move=false" and way > 5, held, "way %.0f" % way)
        session.say("SEE", "S9 the cell", self.folder / "cell.webp")

    def failure(self):
        before = self.ask(STATE)
        self.ask((HERE / "komp_viewport_failure107.lua").read_text("utf8"))
        time.sleep(1.5)
        lines = self.fresh("simulated failure")
        self.check("S6 a picture that fails gives the view back", any("restored target" in x for x in lines) and self.ask(STATE) == before, lines[-1:])

    def neighbours(self):
        """A preset is chosen, loaded and removed, and the pages turn."""
        self.ask(TAB, "4")
        time.sleep(1)
        self.check("S7 another page", "index=4" in self.ask(SHOWN))
        self.ask(TAB, "5")
        time.sleep(1)
        self.check("S7 the file is in the list", self.ask(ROW, "L281_open").startswith("row"))
        time.sleep(1)
        self.check("S7 its card is shown", "card=true" in self.ask(SHOWN))
        self.g.still("card", 1920)
        session.say("SEE", "S7 the card with the portrait")
        self.fresh()
        for step in ("page 1", "dialog 1"):
            self.ask(PRESS, step)
            time.sleep(.5)
        lines = []
        done = self.until(lambda: lines.extend(self.fresh("KrinikOblivionCharacterSaver")) or any("import completed L281_open" in x for x in lines), 15)
        self.check("S7 the import", done, lines[-3:])


def clean():
    for file in PRESETS.glob("L281_*.json"):
        file.unlink()
        session.say("removed", file.name)


def inside(language, name):
    """On the hidden desktop."""
    folder = WORK / "runs" / name
    presets = sorted(p.name for p in PRESETS.iterdir()) if PRESETS.exists() else []
    run = None
    try:
        session.start(folder, WHO, turn.SAVES["full", language], language, enter=False)
        run = Run(folder, language)
        run.case("M1", run.menu)
        last = []
        run.case("M2", lambda: last.append(run.feedback()))
        if language == "ru":
            if last:
                run.shut(last[0])
            run.case("S1", run.editor)
            run.case("S2", lambda: run.portrait("S2", "L281_open", 0))
            run.case("S3", lambda: run.portrait("S3", "L281_blink", 450))
            run.case("S4", lambda: run.refused("S4", "L281_closed", held=4000))
            run.case("S5", lambda: run.refused("S5 the same frame", "L281_cancel", cancel=0))
            run.case("S5", lambda: run.refused("S5 while the camera moves", "L281_later", cancel=150))
            run.case("S5", lambda: run.refused("S5 while the library writes", "L281_writes", cancel=380))   # asked for after 230 ms, there after 520, run ru_0835
            run.case("S6", run.failure)
            run.case("S7", run.neighbours)
        # In English the window of the feedback stays open while the game quits: a pipe that waits would hold the game here.
        began = time.monotonic()
        session.stop(folder)
        run.check("M5 the game ends", time.monotonic() - began < 60, "%.0f s" % (time.monotonic() - began))
        if language == "en" and last:
            run.shut(last[0])
    finally:
        if folder.exists() and session.running():
            session.stop(folder)
        clean()
        after = sorted(p.name for p in PRESETS.iterdir()) if PRESETS.exists() else []
        session.say("PASS" if after == presets else "FAIL", "his own presets are as before", len(after))
    session.say("RESULT", language, "all passed" if not run.bad else "FAILED: " + ", ".join(run.bad))


def alone(name):
    """On the hidden desktop: the editor without the main menu cases."""
    folder = WORK / "runs" / name
    run, presets = None, sorted(p.name for p in PRESETS.iterdir())
    try:
        session.start(folder, WHO, turn.SAVES["full", "ru"], "ru", enter=False)
        run = Run(folder, "ru")
        run.scene.send("selftest")
        assert run.until(lambda: run.widget("TitleScreen"), 45), "no title screen"
        run.scene.send("titleclick")
        assert run.until(lambda: run.widget(WORDS["ru"][1]), 45), "no main menu"
        time.sleep(3)
        run.case("S1", run.editor)
        run.case("S8", run.holds)
        run.case("S2", lambda: run.portrait("S2", "L281_open", 0))
        run.case("S3", lambda: run.portrait("S3", "L281_blink", 450))
        run.case("S5", lambda: run.refused("S5 while the library writes", "L281_writes", cancel=380))
        run.case("S9", run.leave)
    finally:
        if folder.exists() and session.running():
            session.stop(folder)
        clean()
        after = sorted(p.name for p in PRESETS.iterdir())
        session.say("PASS" if after == presets else "FAIL", "his own presets are as before", len(after))
    session.say("RESULT", "editor", "all passed" if not run.bad else "FAILED: " + ", ".join(run.bad))


def editor(who):
    os.environ["KOMP_LUA281_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    receipt = json.loads(turn.RECEIPT.read_text("utf-8-sig"))
    assert (receipt["profile"], receipt["language"]) == ("full", "ru"), "Full RU has to be installed"
    step = runpy.run_path(str(Path(os.environ.get("KOMP_LUA281_BRANCH", KUMM / ".work/ft_047")) / "tools/pack050/one_thread.py"))
    files = {GAME / path: body for path, body in step["build"]()["ru"].items()}
    files = {path: body for path, body in files.items() if path.read_bytes() != body}
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    name = "editor_" + time.strftime("%H%M")
    with swapped(files, WORK / "kept"):
        output = WORK / f"{name}.out"
        code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "alone", name]).returncode
        print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE|INFO|RESULT) |Error|gone", x)), "\nexit", code)


def fits(pack):
    pack = Path(pack).resolve()
    assert turn.sha(pack / "catalog.json") == turn.recipe(), "this is not the build he plays: " + str(pack)
    turn.HIS = pack


def take(pack):
    fits(pack)
    if not __debug__:
        raise RuntimeError("The guarded turn requires assertions")
    # Pin both catalogues and the untouched receipt before the first switch.
    pins = dict(target=turn.sha(turn.HIS / "catalog.json"), trial=turn.sha(PACK / "catalog.json"),
                receipt=turn.sha(turn.RECEIPT))
    if pins["target"] != turn.recipe():
        raise RuntimeError("Wrong baseline catalogue")
    turn.take()
    if turn.sha(turn.KEEP / "installation.json") != pins["receipt"]:
        raise RuntimeError("The installation changed during capture")
    with (turn.KEEP / "before.json").open("x", encoding="utf8") as file:
        json.dump(pins, file)


def install(language):
    turn.mine()
    before = turn.KEEP / "before.json"
    if before.exists():
        pins = json.loads(before.read_text("utf8"))
        if turn.sha(PACK / "catalog.json") != pins["trial"]:
            raise RuntimeError("Trial catalogue changed")
    launcher = max(GAME.glob("KrinikOblivionLauncher_*.exe"), key=lambda p: [int(x) for x in re.findall(r"\d+", p.stem)])
    done = subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(HERE / "komp_switch.ps1"), "-Pack", str(PACK), "-Expect", turn.recipe()[:12],
                           "-Edition", "full", "-Lang", language, "-Voice", "SynthVoiceRu" if language == "ru" else "original", "-Launcher", str(launcher),
                           "-Backup", str(WORK / f"back_{language}_{time.strftime('%H%M%S')}"), "-Apply"], capture_output=True, text=True, encoding="utf8", errors="replace")
    print("\n".join(done.stdout.splitlines()[-4:]), done.stderr[-600:])
    if done.returncode or turn.recipe() != turn.sha(PACK / "catalog.json"):
        raise RuntimeError("The trial pack is not installed")
    if before.exists():
        # A guest owns no backup. For our turn pin the receipt only after a verified switch.
        current = turn.sha(turn.RECEIPT)
        if turn.recipe() != pins["trial"] or turn.sha(turn.RECEIPT.with_name("installation.copy.json")) != current:
            raise RuntimeError("Trial receipt or mirror drift")
        temp = turn.KEEP / "installed.new"
        with temp.open("x", encoding="ascii") as file:
            file.write(current)
        temp.replace(turn.KEEP / "installed.sha256")


def cases(language, name):
    turn.mine()
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    output = WORK / f"{name}.out"
    code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", language, name]).returncode
    print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE|RESULT) |Error|gone", x)), "\nexit", code)


def back(pack):
    turn.HIS = Path(pack).resolve()
    pins = json.loads((turn.KEEP / "before.json").read_text("utf8"))
    current = (turn.KEEP / "installed.sha256").read_text("ascii")
    if (turn.sha(turn.HIS / "catalog.json") != pins["target"] or turn.sha(PACK / "catalog.json") != pins["trial"]
            or turn.sha(turn.KEEP / "installation.json") != pins["receipt"] or turn.sha(turn.RECEIPT) != current):
        raise RuntimeError("Restore inputs changed after capture")
    turn.back(str(PACK.resolve()), pins["trial"], pins["target"], current, pins["receipt"])


def runs():
    stamp = time.strftime("%H%M")
    for language in ("ru", "en"):
        install(language)
        cases(language, f"{language}_{stamp}")


def guest(who):
    os.environ["KOMP_LUA281_WHO"] = turn.WHO = who
    turn.mine()
    assert (PACK / "catalog.json").exists(), "the trial pack is not built"
    assert not session.running(), "a game is open"
    print("before", turn.recipe()[:12])
    runs()
    print("after", turn.recipe()[:12], "the trial pack stays installed, bring his build back with your own tool")


def whole(pack):
    take(pack)
    try:
        runs()
    finally:
        back(pack)
        turn.give()


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"turn": whole, "guest": guest, "take": take, "install": install, "cases": cases, "inside": inside, "editor": editor, "alone": alone, "back": back, "give": turn.give, "stop": lambda name: session.stop(WORK / "runs" / name)}
    if step not in steps:
        raise SystemExit(__doc__)
    steps[step](*rest)
