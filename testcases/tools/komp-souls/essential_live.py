"""Bug 276 in the game: does a crab die, and is the essential mark of the KIND the reason when it does not.

    python -B -X utf8 testcases/tools/komp-souls/essential_live.py <run folder>     a running game started by komp_session

The hero kills with a spell through the game's own input, as a player does. E1 a crab placed now · E2 a crab that already
stood in the save, when one is near · E3 a sheep · E4 control: the mark is put on the kind, the crab has to faint · E5 the
mark is taken off, the next crab has to die · E6 a quicksave of this state carries no mark. The run's saves are thrown
away by komp_run.ps1, so the mark of E4 cannot reach the owner.
"""
import os
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import souls  # noqa: E402

os.environ["KOMP_MARK_KIND"] = "1"  # case E4 needs the mark, the run throws its saves away
CRAB, SHEEP = "00000B7F", "000151DD"
STATE = souls.FIND + """local c=best.ActorValuesPairingComponent
 return ("distance=%.0f health=%d dead=%s fainted=%s"):format(d,c:GetIntModifiedActorValue(8),tostring(best:IsDead()),tostring(best:IsUnconscious()))"""
CRABS = """local h=controller():K2_GetPawn():K2_GetActorLocation() local out={}
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and p:GetFullName():find("Mudcrab") and valid(p.ActorValuesPairingComponent) then
   local o,a=p.ActorValuesPairingComponent.ObjectRefComponent,p:K2_GetActorLocation()
   if valid(o) then out[#out+1]=("%08x:%.0f:%s"):format(o.FormIDInstance,math.sqrt((a.X-h.X)^2+(a.Y-h.Y)^2),tostring(p:IsDead())) end end end
 return table.concat(out," ")"""


def main(folder):
    folder = Path(folder).resolve()
    souls.RUNS = folder.parent
    s = souls.Souls(folder.name)
    failed = []

    def state(ref):
        return s.lua(souls.SAFE % STATE, ref)

    def hit(ref):
        answer = ""
        for _ in range(4):
            s.cast(souls.SHOCK, ref)
            answer = state(ref)
            souls.say("  hit", ref, answer)
            if "dead=true" in answer or "fainted=true" in answer:
                break
        return answer

    def case(name, ref, dies):
        answer = hit(ref)
        time.sleep(2)
        good = ("dead=true" in answer) == dies and ("fainted=true" in answer) != dies
        souls.say("PASS" if good else "FAIL", name, answer)
        if not good:
            failed.append(name)

    s.dress()
    film = s.film()
    wild = [x.split(":") for x in s.lua(souls.SAFE % CRABS).split()]
    souls.say("crabs of the save", wild)
    case("E1 crab placed now dies", s.place(CRAB), True)
    alive = [x for x in wild if x[2] == "false" and float(x[1]) < 6000]
    if alive:
        case("E2 crab of the save dies", min(alive, key=lambda x: float(x[1]))[0], True)
    else:
        souls.say("SKIP E2, no living crab of the save is near")
    case("E3 sheep dies", s.place(SHEEP), True)
    s.console("SetEssential " + CRAB + " 1")
    case("E4 control, the marked kind faints", s.place(CRAB), False)
    s.console("SetEssential " + CRAB + " 0")
    case("E5 mark off, crab dies", s.place(CRAB), True)
    s.save()
    sys.path.insert(0, str(souls.TOOLS))
    import komp_save_changes as k
    made = Path.home() / "Documents/My Games/Oblivion Remastered/Saved/SaveGames/quicksave.sav"
    marks = {f"{form:08X}": d["bits"] for form, kind, flags, data in k.Save(made).changes()
             if form in (0xB7F, 0x151DD) and (d := k.base_data(flags, data))}
    good = not any(bits & 2 for bits in marks.values())
    souls.say("PASS" if good else "FAIL", "E6 the new quicksave", {n: f"{b:x}" for n, b in marks.items()})
    if not good:
        failed.append("E6")
    film.wait(90)
    souls.say("FAILED " + ", ".join(failed) if failed else "ALL PASS")


if __name__ == "__main__":
    main(sys.argv[1])
