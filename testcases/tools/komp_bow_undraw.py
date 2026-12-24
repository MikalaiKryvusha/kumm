"""Bow Undraw, Nexus 5801, without and with its three files of the animation. Cases of testcases/TC_komp_bow_undraw5801.md. [TESTED in part: 2026-12-24 09:34, B0, B1, B2, B4 ·
testcases/reports/2026-12-24_komp046_bow.md · NOT-TESTED: the number on the screen, B8,
runs with_0943 and with_1000 are void: taking arrows away had taken off the quiver, and `equipitem` puts on one arrow of forty]

  komp_bow_undraw.py guest <lock name> [without,with]   inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed: two starts on the hidden
                                         desktop, `without` as the pack stands today and `with` the three files beside it, then they are taken out again. About eight
                                         minutes. A pack that has the files already is run once, without a control

The hero gets a bow and arrows. One script in the game holds the attack, presses the key for the ready weapon at a set moment and writes down in every frame
whether the game says «Actor.Action.Combat.Bow.Drawing», and how many arrows are left. The input goes through the game's own actions, the keys of the player do
not matter: whatever the key of ReadyItem starts is started, UndrawBow with it when both hang on the same key.
The count of the game is the quiver as it is seen: two leave it while the bow is drawn, and only a shot sets it right by the bag. So a cancel is judged after
the next shot: one arrow less than before the cancel. Run with_0929 had called 366 to 364 a loss, the shot after it said 365.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045"), str(HERE / "komp-combat")]
import komp_session as session  # noqa: E402
import turn  # noqa: E402

WORK, WHO = KUMM / ".work/bow", os.environ.get("KOMP_BOW_WHO", "kumm-bow")
turn.WHO = WHO
BRANCH = Path(os.environ.get("KOMP_BOW_BRANCH", KUMM / ".work/ft_lua_thread"))
PACK = KUMM / ".work/lua281/t2"         # the trial pack holds the three files, any pack of 0.4.6 will do
NAMES = ["MSPR_BowUndraw_997_P" + end for end in (".pak", ".ucas", ".utoc")]
# attack from, attack to, the key at, end, all in seconds. A key below zero is not pressed.
TIMELINE = """
 local from,to,key,total=arg:match("(%S+) (%S+) (%S+) (%S+)") from,to,key,total=tonumber(from),tonumber(to),tonumber(key),tonumber(total)
 local pc=controller() local h=pc:K2_GetPawn() local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local path="/Game/Dev/Input/GamePlay/InputActions/Combat/"
 local attack=StaticFindObject(path.."IA_Game_Combat_Attack.IA_Game_Combat_Attack") local ready=StaticFindObject(path.."IA_Game_Combat_ReadyItem.IA_Game_Combat_ReadyItem")
 local undraw=pc.UndrawBowInputAction
 assert(valid(h) and valid(input) and valid(attack) and valid(ready),"no input")
 local function keys(ia) local out={}
  local ok,why=pcall(function() for _,k in ipairs(input:QueryKeysMappedToAction(ia)) do local plain,n=pcall(function() return k:get() end) out[#out+1]=(plain and n or k).KeyName:ToString() end end)
  return ok and table.concat(out,"+") or "unknown "..tostring(why):sub(1,60) end
 local same,a,b=false,keys(ready),keys(undraw)
 for k in b:gmatch("[^+]+") do if ("+"..a.."+"):find("+"..k.."+",1,true) then same=true end end
 local weapons=h:GetComponentByClass(StaticFindObject("/Script/Altar.VWeaponsPairingComponent"))
 local function arrows() local ok,n=pcall(function() return weapons:GetArrowCount() end) if ok and tonumber(n) then return n end
  ok,n=pcall(function() return weapons:GetEquippedQuiverActor():GetArrowCount() end) return ok and tonumber(n) or -1 end
 local tag={TagName=FName("Actor.Action.Combat.Bow.Drawing")}
 KompBow={("ready=%s undraw=%s same=%s"):format(a,b,tostring(same)),("0.00 arrows %d weapon %s"):format(arrows(),tostring(weapons:IsWeaponDrawn()))}
 KompBowEnds=false h:HasGameplayTag(tag) -- a fault shows here and not in the frames
 local began,was,count=os.clock(),nil,arrows()
 local function put(t,s) KompBow[#KompBow+1]=("%.2f %s"):format(t,s) end
 local function frame()
  local t=os.clock()-began
  if not valid(h) or t>total then put(t,"arrows "..arrows().." weapon "..tostring(valid(weapons) and weapons:IsWeaponDrawn())) KompBowEnds=true return end
  if t>=from and t<=to then input:InjectInputVectorForAction(attack,{X=1,Y=0,Z=0},{},{}) end
  if key>=0 and t>=key and t<=key+.12 then
   if valid(undraw) then input:InjectInputVectorForAction(undraw,{X=1,Y=0,Z=0},{},{}) end
   if same or not valid(undraw) then input:InjectInputVectorForAction(ready,{X=1,Y=0,Z=0},{},{}) end
  end
  local now=h:HasGameplayTag(tag) if now~=was then put(t,"drawing "..tostring(now)) was=now end
  local n=arrows() if n~=count then put(t,"arrows "..n) count=n end
  ExecuteInGameThreadAfterFrames(1,frame)
 end
 frame() return KompBow[1]
"""
SAID = 'return tostring(KompBowEnds).."|"..table.concat(KompBow or {},"|")'
MENU = """
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 input:InjectInputVectorForAction(StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Default/IA_Game_Default_OpenInventoryMenu.IA_Game_Default_OpenInventoryMenu"),{X=1,Y=0,Z=0},{},{})
 return "inventory"
"""
CLOSE = """
 for _,m in ipairs(FindAllOf("WBP_ModernMenu_Player_C") or {}) do if valid(m) and m:IsActivated() then m:GetViewModelRef():RegisterCloseMenuHandler() return "closed" end end
 return "no menu"
"""


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def drawn(rows, at):
    """Was the bow being drawn at this second? The last word of the script before it."""
    said = [m[2] == "true" for m in (re.match(r"([\d.]+) drawing (\w+)", x) for x in rows) if m and float(m[1]) <= at]
    return bool(said and said[-1])


def arrows(rows):
    counts = [int(m[1]) for m in (re.search(r"arrows (-?\d+)", x) for x in rows) if m]
    return counts[0], counts[-1]


def inside(name):
    """On the hidden desktop."""
    from cases import Combat
    folder, language, files = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"], name.startswith("with_")
    bad = []

    def check(what, ok, *facts):
        bad.extend([] if ok else [what])
        session.say("PASS" if ok else "FAIL", name, what, *facts)

    def play(label, start, stop, key, total, stills=()):
        """One draw of the bow. stills: (second, name)."""
        game.ask(TIMELINE, f"{start} {stop} {key} {total}")
        began = time.monotonic()
        for at, picture in stills:
            time.sleep(max(0, at - (time.monotonic() - began)))
            game.still(f"{label}_{picture}", 1920)
        time.sleep(max(0, total + .5 - (time.monotonic() - began)))
        done, *rows = game.ask(SAID).split("|")
        session.say(name, label, " · ".join(rows))
        assert done == "true", "the script in the game did not end"
        return rows

    def quiver(count):
        """So many arrows and no more. `removeitem` takes the quiver off, `equipitem` puts one arrow on, and what is added then joins the worn ones,
        as the 200 of `ready_up` joined the 167 of the save. Seen by the game before anything is judged."""
        for line in ("removeitem 00017829 99999", "additem 00017829 1", "equipitem 00017829"):
            game.console("player." + line)
        time.sleep(2)
        if count > 1:
            game.console(f"player.additem 00017829 {count - 1}")
            time.sleep(1)
        seen = arrows(play("count", 9, 9, -1, .5))[0]
        assert seen == count, f"the quiver holds {seen} arrows, not {count}"

    try:
        session.start(folder, WHO, turn.SAVES["full", language], language)
        game = Combat(folder)
        game.ready_up()
        game.no_idle_camera()
        time.sleep(2)
        if files:                           # first: one arrow is what `equipitem` is known to give
            quiver(1)
            once = play("last", .3, 6, 3, 8, ((2.2, "drawn"), (5, "held")))
            rows = play("last_shot", .3, 2.8, -1, 5)
            check("B8 the last arrow: after the cancel it can still be shot", drawn(once, 2.8) and not drawn(once, 4.2) and drawn(rows, 2) and arrows(rows)[1] <= 0,
                  f"before the key {drawn(once, 2.8)}, after it {drawn(once, 4.2)} ·", " · ".join(rows[-3:]))
            session.say("SEE", name, "the last arrow:", folder / "last_drawn.webp", folder / "last_held.webp")
        quiver(40)                          # the screen says «99+» above 99
        game.still("count_40", 1920)
        rows = play("shot", .3, 2.8, -1, 5)
        first, last = arrows(rows)
        check("B1 an ordinary shot", drawn(rows, 2) and last == first - 1, f"arrows {first} to {last}")
        game.still("count_39", 1920)
        rows = play("cancel", .3, 9, 4, 12, ((2.2, "drawn"), (6.5, "held"), (10.5, "let_go")))
        whole, last = arrows(rows)
        lowered = drawn(rows, 3.8) and not drawn(rows, 5) and not drawn(rows, 8.5)
        if files:
            check("B2 the key lets the bow down and it stays down while the attack is held", lowered, f"drawn before {drawn(rows, 3.8)}, a second later {drawn(rows, 5)}, before the release {drawn(rows, 8.5)}")
        else:
            check("B0 control: without the files the key does not do it", rows[-1].endswith("weapon false"), f"lowered {lowered}, {rows[-1]}")
        session.say("SEE", name, "drawn and after the key:", folder / "cancel_drawn.webp", folder / "cancel_held.webp")
        if files:
            rows = play("again", .3, 2.8, -1, 5)
            first, last = arrows(rows)
            check("B2 B3 the next draw shoots, one arrow is gone since before the cancel", drawn(rows, 2) and last == whole - 1, f"arrows {whole}, after the cancel {first}, after the shot {last}")
            whole = last
            game.still("count_38", 1920)
            session.say("SEE", name, "B9, the number on the screen: count_40, count_39, cancel_let_go, count_38 in", folder)
            rows = play("stow", 20, 20, .5, 3)
            check("B4 the key without a drawn bow puts the weapon away", rows[-1].endswith("weapon false"), rows[-1])
            rows = play("ready", 20, 20, .5, 3)
            check("B4 and takes it again", rows[-1].endswith("weapon true"), rows[-1])
            game.ask(TIMELINE, ".3 2.5 -1 3")
            time.sleep(1.5)
            game.ask(MENU)
            time.sleep(3)
            session.say(name, game.ask(CLOSE))
            time.sleep(3)
            game.ready()
            rows = play("after_menu", .3, 2.8, -1, 5)
            first, last = arrows(rows)
            check("B5 a draw broken off by a menu leaves the bow sound", drawn(rows, 2) and last == whole - 1, f"arrows {whole}, after the menu {first}, after the shot {last}")
    finally:
        if folder.exists():
            session.stop(folder)
    log = (folder / "logs/MSPR.log").read_text("utf8", "replace")
    missing = [x.split("INFO  ")[-1][:160] for x in log.splitlines() if "MSPR_BowUndraw_997_P" in x and "not installed" in x]
    check("B6 the loader misses the files" if not files else "B6 the loader misses nothing", bool(missing) != files, *missing[:1])
    check("B7 no fault of a module", not re.search(r"faulted|ERROR", log))
    session.say("RESULT", name, "all passed" if not bad else "FAILED: " + ", ".join(bad))


def guest(who, parts="without,with"):
    os.environ["KOMP_BOW_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    row = runpy.run_path(str(BRANCH / "tools/pack050/nexus_mods.py"))["MODS"][5801][3]
    there = [n for n in NAMES if (turn.PAKS / n).exists()]
    assert len(there) in (0, 3), f"only a part of the files is there: {there}"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    stamp, put = time.strftime("%H%M"), []
    try:
        for part in ("with",) if there else parts.split(","):
            if part == "with" and not there:
                for name in NAMES:
                    body = (PACK / "payload" / row[name]).read_bytes()
                    assert hashlib.sha256(body).hexdigest() == row[name], name
                    put.append(name)
                    (turn.PAKS / name).write_bytes(body)
            output = WORK / f"{part}_{stamp}.out"
            code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", f"{part}_{stamp}"]).returncode
            print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE|RESULT) |Error|GONE", x)), "\nexit", code)
    finally:
        assert not session.running(), f"the game is still open, take these out of {turn.PAKS} when it is closed: {put}"
        for name in put:
            assert sha(turn.PAKS / name) == row[name], "not my file: " + name
            (turn.PAKS / name).unlink()
        print("PASS the folder of the archives is as before" if [n for n in NAMES if (turn.PAKS / n).exists()] == there else "FAIL files are left", *put)


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"guest": guest, "inside": inside}
    if step not in steps:
        raise SystemExit(__doc__)
    steps[step](*rest)
