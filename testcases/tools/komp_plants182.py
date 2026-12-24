"""Case F2 of TC_komp_sliders8.md: the slider «Дальность кустов» of KrinikOblivionGraphics in the open game: does it reach every group of plants, new ones too, and does a frame stay whole?
[NOT-TESTED in the game: it waits for the wiring of plants.lua in main.lua, OblivionRemastered plans/166, last chapter]

  komp_plants182.py <run of sliders8>          behind komp_hidden.py --join, the game open by komp_sliders8.py open, Full with the module of 0.4.7. About five minutes

The number is given as a player gives it, in the row of the page. A group that has got its distance ends with 1 to 8, the numbers of the game end with 0, see plants.lua. Counted by the kind of the
holder. Then a journey: what has come with the new place has to have its distance too. At the end 1, every group has to have the number of the game again.
The frames are those of a hidden desktop: they show a held frame, they say nothing about the video card.
"""
from pathlib import Path
import sys
import time

KUMM = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(KUMM / "testcases/tools"), str(KUMM / "testcases/tools/komp-mods045")]
import komp_sliders8 as s  # noqa: E402
from komp_menu166 import FIND, Menu  # noqa: E402

NAME = "KrinikOblivionGraphics.ShrubDistance"
# arg: the number. The row of the page takes it, then the lengths of the frames of four seconds are kept for SAID
GIVE = FIND + r"""
 local x=tonumber(arg)
 for _,w in ipairs(rows) do if cvar(w)=="NAME" then
  w:ApplyNewValue(x,false,false)
  KompFrames=nil local frames,last={},os.clock() local stop=last+4 local loop
  loop=LoopInGameThreadAfterFrames(1,function() local now=os.clock() frames[#frames+1]=(now-last)*1000 last=now
   if now>stop then CancelDelayedAction(loop) table.sort(frames,function(a,b) return a>b end)
    local top={} for i=1,math.min(6,#frames) do top[i]=("%.0f"):format(frames[i]) end
    KompFrames=("frames %d middle %.1f longest %s"):format(#frames,frames[math.max(1,#frames//2)],table.concat(top," ")) end end)
  return "given "..arg end end
 return "NO ROW" """.replace("NAME", NAME)
SAID = 'return KompFrames or "still at work"'
# Every group with a distance, by the class of its holder: with the mark of the module, with a number of the game, and one of each to be read
COUNT = r"""
 local known={[7500]=1,[10000]=1,[15000]=1,[20000]=1,[6000]=1,[8000]=1,[12000]=1,[16000]=1}
 local by={} local x=tonumber(arg)
 local own={7500,10000,15000,20000,6000,8000,12000,16000}
 for _,c in ipairs(FindAllOf("FoliageInstancedStaticMeshComponent") or {}) do if valid(c) then
  local e=c.InstanceEndCullDistance
  if e>0 then local o=c:GetOwner() local kind=valid(o) and o:GetClass():GetFName():ToString() or "nobody"
   local r=by[kind] or {marked=0,right=0,own=0,other=0} by[kind]=r
   local m=e%10
   if m>0 and own[m] then r.marked=r.marked+1 if math.abs(e-own[m]*x)<=13 then r.right=r.right+1 end
   elseif known[e] then r.own=r.own+1 else r.other=r.other+1 end end end end
 local out={} for k,r in pairs(by) do out[#out+1]=("%s:%d:%d:%d:%d"):format(k,r.marked,r.right,r.own,r.other) end
 return table.concat(out," ")
"""


def main(name):
    folder = KUMM / ".work/sliders8/runs" / name
    run, page = s.Sliders(folder), Menu(folder)
    bad = 0

    def note(case, ok, *facts):
        nonlocal bad
        bad += not ok
        print("PASS" if ok else "FAIL", case, *facts, flush=True)

    def count(case, x):
        """On 1 every number is one of the game, else every group has the mark and the right distance."""
        text = run.g.ask(COUNT, str(x))
        rows = {k: tuple(map(int, v)) for k, *v in (r.split(":") for r in text.split())}
        fine = bool(rows) and all((marked == 0) if x == 1 else (own == 0 and marked == right) for marked, right, own, _ in rows.values())
        note(case, fine and {"InstancedFoliageActor", "BP_DressingSwitcher_C"} <= set(rows), "holder:(marked, right, own, foreign)", rows)

    def give(case, x):
        said = page.lua(GIVE, str(x))
        frames = "still at work"
        for _ in range(12):
            time.sleep(1)
            frames = page.lua(SAID)
            if "still at work" not in frames:
                break
        note(case, "given" in said and "longest" in frames, said, frames)

    page.page()
    count("F2 the world of the game", 1)
    page.press()                                        # the menu, the world lives behind it
    for x in (2, 0.4):
        give(f"F2 the slider on {x}, the menu open", x)
        count(f"F2 every group on {x}", x)
    page.leave()
    run.go("player.positionworld -65805 20130 6200 0 Tamriel", 12, "clear")
    time.sleep(8)
    count("F2 after a journey, 0.4 in the new place", 0.4)
    page.page()
    give("F2 back on 1, the page", 1)
    count("F2 the numbers of the game again", 1)
    page.leave()
    print("F2 failed:", bad)


if __name__ == "__main__":
    main(sys.argv[1])
