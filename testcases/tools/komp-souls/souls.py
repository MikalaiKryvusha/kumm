"""Live cases of KrinikOblivionSmartSoulGems in the installed game. Plan 101, TC_komp_souls101. [NOT-TESTED]

  souls.py go <run> <folder with the DLL>     everything below in one go: lock, plugin, first game, second game, clean up
  souls.py start <run> <folder with the DLL> [saves]   the plugin in, the game through Play, 32 s in the world
  souls.py trap <run> <creature form>         place it, trap its soul with a spell, kill it with a second one
  souls.py line <run>                         lines of the plugin's log since the last call
  souls.py stop <run>                         quit, wait until the saves are back, the plugin and its log out

A soul is caught the way a player does it: Soul Trap, then a killing spell, both through the game's own input. The hero is
the owner's, komp_run.ps1 returns every save and setting after the exit. Take nothing for proven before the log says it. When a step fails, the
script ends and the game stays open for a look: go on with trap, line and stop, then release the lock.
"""
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import time

TOOLS = Path(__file__).resolve().parents[1]
ROOT = TOOLS.parents[1]
sys.path[:0] = [str(TOOLS), str(TOOLS / "komp-combat")]
NAME, WHO = "KrinikOblivionSmartSoulGems", "kumm-souls"
PLUGINS = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/OBSE/Plugins")
DLL, LOG = PLUGINS / (NAME + ".dll"), PLUGINS / (NAME + ".log")
RUNS = ROOT / ".work/ft_soul_gems/_work/runs"
LOCK = ["node", "D:/work/ai_sandbox/_tools/machine-lock.mjs"]
TRAP, SHOCK = "000AA050", "000C48A7"  # Soul Trap for 30 s at a distance · 200 points of shock
# Souls of size 1, 3 and 4. [OWNER] 22 December 2026 21:05 «Спамь себе смертных крых и на них тестуруй»: sheep only faint.
RAT, SCAMP, ATRONACH = "00025314", "00002366", "0001FF22"
GRAND, BLACK, STAR = "00015B8E", "00000192", "00000193"
GEMS = ["00023D67", "00023D69", "00015B8B", "00015B8C", GRAND, BLACK, STAR, *(f"{x:08X}" for x in range(0x382d1, 0x382e1))]
# An error inside the remote blocks it until the game exits, so every script answers with text instead.
SAFE = "local ok,answer=pcall(function()\n%s\nend) return ok and tostring(answer) or 'LUA '..tostring(answer)"
FIND = """local h=controller():K2_GetPawn() local best,d
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then local o=p.ActorValuesPairingComponent.ObjectRefComponent
   if valid(o) and ("%08x"):format(o.FormIDInstance)==arg then best=p end end end
 if not best then return "gone" end
 local a,b=h:K2_GetActorLocation(),best:K2_GetActorLocation()
 local dx,dy=a.X-b.X,a.Y-b.Y d=math.sqrt(dx*dx+dy*dy)
"""
STAND = FIND + """return ("distance=%.0f health=%d dead=%s"):format(d,best.ActorValuesPairingComponent:GetIntModifiedActorValue(8),tostring(best:IsDead()))"""
# Animals have no bone in common with people, so aim at the middle of the body. A flying spell needs a short way.
NEAR = FIND + """if d>320 then h:K2_TeleportTo({X=b.X+dx/d*260,Y=b.Y+dy/d*260,Z=b.Z+30},h:K2_GetActorRotation()) end return ("from %.0f"):format(d)"""
# The target walks and the camera swings around the hero, so the aim is taken anew on every frame until the spell has left.
CAST = FIND + """local pc=controller() local n=0
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_Cast.IA_Game_Combat_Cast")
 if not valid(input) or not valid(ia) then return "no input" end
 local function frame()
  n=n+1
  if n>75 or not valid(best) or not valid(pc) then return end
  local c,t=pc.PlayerCameraManager:GetCameraLocation(),best:K2_GetActorLocation()
  local x,y,z=t.X-c.X,t.Y-c.Y,t.Z-c.Z
  pc:SetControlRotation({Pitch=math.deg(math.atan(z,math.sqrt(x*x+y*y))),Yaw=math.deg(math.atan(y,x)),Roll=0})
  if n>20 and n<25 then input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{}) end
  ExecuteInGameThreadAfterFrames(1,frame)
 end
 frame() return "casting" """


def say(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def running():
    out = subprocess.run(["tasklist", "/NH", "/FO", "CSV", "/FI", "IMAGENAME eq OblivionRemastered-Win64-Shipping.exe"], capture_output=True).stdout
    return b"Shipping.exe" in out


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def start(run, dll, saves=None):
    source, folder = Path(dll) / (NAME + ".dll"), RUNS / run
    if running() or DLL.exists() or LOG.exists() or folder.exists():
        raise SystemExit("the game runs, a plugin of that name is there or the run name is taken")
    RUNS.mkdir(parents=True, exist_ok=True)
    shutil.copy(source, DLL)
    say("plugin in", digest(DLL)[:12])
    command = ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(TOOLS / "komp_run.ps1"), "-Name", run, "-Who", WHO,
               "-Out", RUNS.as_posix()]
    if saves:
        command += ["-Overlay", str(saves)]
    output = RUNS / (run + ".out.txt")
    with output.open("wb") as f:
        # Its own process group: the restore of the saves has to outlive this script.
        guard = subprocess.Popen(command, stdout=f, stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NEW_PROCESS_GROUP)
    for _ in range(120):
        if (folder / "game.txt").exists() and (folder / "game.txt").read_text().strip():
            break
        if guard.poll() is not None:
            raise SystemExit("no start: " + output.read_text("utf8", "replace"))
        time.sleep(1)
    subprocess.run([sys.executable, "-X", "utf8", str(TOOLS / "komp_enter.py"), str(folder), "ru"], check=True)
    Souls(run).line()


def stop(run):
    folder = RUNS / run
    if running():
        from komp_live import scene
        say("quit", scene.send("quit"))
    for _ in range(150):
        if (folder / "verified.txt").exists() and not running():
            break
        time.sleep(1)
    else:
        raise SystemExit("the saves are not verified, look at " + str(folder))
    say(*((folder / n).read_text("utf-8-sig").strip() for n in ("exit.txt", "verified.txt")))
    if LOG.exists():
        shutil.copy(LOG, folder / "logs" / LOG.name)
    for path in (DLL, LOG):
        path.unlink(missing_ok=True)
    say("plugin out")


class Souls:
    def __init__(self, run):
        from cases import NEW, Combat
        self.fresh = SAFE % NEW
        self.game = Combat(RUNS / run)

    def lua(self, body, arg=""):
        answer = self.game.lua(body, arg)
        if not answer.startswith("OK ") or answer.startswith("OK LUA"):
            raise RuntimeError(answer)
        return answer[3:]

    def line(self):
        text = LOG.read_text("ascii", "replace") if LOG.exists() else ""
        at = self.game.state.get("souls", 0)
        self.game.keep(souls=len(text))
        for row in text[at:].splitlines():
            say("LOG", row)
        return text[at:].strip().splitlines()

    def console(self, *lines):
        for line in lines:
            self.game.console(line)

    def dress(self):
        """A hero who can cast both spells, owns no gem and is left alone by everybody."""
        self.game.ready()
        self.console("player.setav strength 200", "player.setav mysticism 100", "player.setav destruction 100", "player.setav magicka 9000",
                     "player.setav health 5000", "player.addspell " + TRAP, "player.addspell " + SHOCK, *(f"player.removeitem {g} 999" for g in GEMS))
        # The view turned by itself on 22 December, about 20 degrees a second, and every spell missed.
        self.lua(SAFE % "controller():SetIgnoreLookInput(true) return 'look input off'")
        self.calm()
        say("dressed")

    def calm(self, on=True):
        if bool(self.game.state.get("calm")) != on:  # both commands are toggles
            self.console("tcai", "tai")
            self.game.keep(calm=on)

    def film(self):
        """60 s of recording. It has to end by itself: a stopped recorder leaves an empty file, 180 s are 2 GB."""
        self.game.keep(films=self.game.state.get("films", 0) + 1)
        return self.game.record(f"film{self.game.state['films']}", 60)

    def cast(self, spell, ref):
        self.console("SelectPlayerSpell " + spell)
        self.lua(SAFE % NEAR, ref)
        time.sleep(.6)
        self.lua(SAFE % CAST, ref)
        time.sleep(2.8)
        return self.lua(SAFE % STAND, ref)

    def place(self, base):
        before, new = set(self.lua(self.fresh).split()), set()
        self.console(f"player.placeatme {base} 1 250 0")
        for _ in range(12):
            time.sleep(.5)
            new = set(self.lua(self.fresh).split()) - before
            if new:
                break
        if len(new) != 1:
            raise RuntimeError(f"new actors: {new}")
        ref = new.pop()
        time.sleep(1.5)
        say("target", ref, self.lua(SAFE % STAND, ref))
        return ref

    def trap(self, base):
        ref = self.place(base)
        say("soul trap", self.cast(TRAP, ref))
        for _ in range(3):
            state = self.cast(SHOCK, ref)
            say("shock", state)
            if "dead=true" in state or state == "gone":
                break
        time.sleep(1.5)
        return self.line()

    def expect(self, base, *parts):
        rows = self.trap(base)
        if not rows or not all(p in rows[-1] for p in parts):
            raise RuntimeError(f"expected {parts}, the log says {rows}")
        say("PASS", *parts)

    def save(self):
        """A quicksave, awaited until the file has stopped changing."""
        folder = Path.home() / "Documents/My Games/Oblivion Remastered/Saved/SaveGames"
        began = time.time()
        from komp_live import scene
        scene.send("quicksave")
        for _ in range(40):
            time.sleep(.5)
            new = [p for p in folder.glob("*.sav") if p.stat().st_mtime > began and p.name.startswith("quicksave")]
            if new and time.time() - new[0].stat().st_mtime > 2:
                say("saved", new[0].name, new[0].stat().st_size)
                return
        raise RuntimeError("no quicksave")


def first(run):
    """A1, A2 and a gem that was sold with a soul in it."""
    s = Souls(run)
    s.dress()
    film = s.film()
    s.console(f"player.additem {GRAND} 1")
    s.expect(RAT, "soul 1:", "015B8E 0>150")
    s.expect(SCAMP, "soul 3:", "015B8E 150>950")
    s.console("player.additem 000382DB 2")
    s.expect(RAT, "015B8E 950>1100")
    film.wait(70)
    s.save()


def second(run):
    """A3: the charge after a restart, read by pouring once more. Then a rest that runs over into the next gems."""
    s = Souls(run)
    s.console("player.setav magicka 9000")
    s.lua(SAFE % "controller():SetIgnoreLookInput(true) return 'look input off'")
    s.calm()
    s.expect(RAT, "015B8E 1100>1250")
    s.expect(ATRONACH, "soul 4:", "015B8E 1250>1600", "0382DB 150>1000")
    s.expect(RAT, "0382DB 1000>1150")


def go(run, dll):
    lock = subprocess.run([*LOCK, "take", "--who", WHO, "--what", "souls in gems, two short runs", "--minutes", "25"], capture_output=True, text=True)
    say(lock.stdout.strip())
    if lock.returncode:
        raise SystemExit("the lock is taken")
    start(run + "a", dll)
    first(run + "a")
    stop(run + "a")
    # Everything the first game wrote, its list of saves too, so that Continue finds the quicksave.
    start(run + "b", dll, RUNS / (run + "a") / "after/SaveGames")
    second(run + "b")
    stop(run + "b")
    subprocess.run([*LOCK, "release", "--who", WHO], check=True)
    say("DONE")


if __name__ == "__main__":
    action, *rest = sys.argv[1:] or ["help"]
    if action in ("go", "start", "stop", "first", "second"):
        dict(go=go, start=start, stop=stop, first=first, second=second)[action](*rest)
    elif action in ("trap", "line") and rest:
        getattr(Souls(rest[0]), action)(*rest[1:])
    else:
        raise SystemExit(__doc__)
