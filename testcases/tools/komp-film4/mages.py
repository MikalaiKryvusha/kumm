"""stand.py do <run> mages.py put | stand | fight | calm | where [shot]      three mages of the Arena mod, their numbers stay in <run>/mages.json
put: places them, dark robes on. stand: each to his mark, those of the shot when it has `marks`, else the Arena. fight: the AI on, all against the hero. calm: the AI off. where: how far each is from the hero, alive or dead."""
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stage  # noqa: E402

MARKS = [(2052, 1433, 5760, 0), (2302, 1583, 5760, 340), (1802, 1583, 5760, 20)]       # south of the middle, faces to the north, 0 is north
WHERE = """
 local h=controller():K2_GetPawn():K2_GetActorLocation() local out={}
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do if valid(p) and valid(p.ActorValuesPairingComponent) then
  local o=p.ActorValuesPairingComponent.ObjectRefComponent
  if valid(o) and arg:find(("%08x"):format(o.FormIDInstance)) then local l=p:K2_GetActorLocation()
   out[#out+1]=("%08x at %.0f %.0f %.0f, %.0f m, %s"):format(o.FormIDInstance,l.X/1.42875,-l.Y/1.42875,l.Z/1.42875,math.sqrt((l.X-h.X)^2+(l.Y-h.Y)^2)/100,p:IsDead() and "dead" or "alive") end end end
 return table.concat(out,"; ")
"""


def main(name, what, *rest):
    r, _ = stage.stand(name)
    import komp_rings  # noqa: F401  the way to komp-combat
    import cases
    note = r.g.run / "mages.json"
    mages = json.loads(note.read_text()) if note.exists() else []
    if what == "put":
        mages = []
        for number in (0xEDC, 0xED7, 0xEDC):
            before = set(r.g.ask(cases.NEW).split())
            r.con(f"player.placeatme {r.form(('ArenaInfinitum.esp', number)).lower()} 1 400 {len(mages)}")
            fresh = set()
            for _ in range(14):
                time.sleep(.5)
                fresh = set(r.g.ask(cases.NEW).split()) - before
                if fresh:
                    break
            assert len(fresh) == 1, fresh
            ref = fresh.pop()
            mages.append(ref)
            for form in ("00064FE2", "00064FE3"):               # the black robe and its hood: four of one kind, told apart by their fire
                r.con(f'"{ref}".additem {form} 1', f'"{ref}".equipitem {form} 1')
            r.con(f'"{ref}".setav health 3000', f'"{ref}".setav magicka 9000')
        note.write_text(json.dumps(mages))
    if what in ("put", "stand"):
        for ref, (x, y, z, yaw) in zip(mages, stage.choice()[1][rest[0]]["marks"] if rest else MARKS):
            r.con(f'"{ref}".setpos x {x}', f'"{ref}".setpos y {y}', f'"{ref}".setpos z {z}', f'"{ref}".setangle z {yaw}')
    if what == "fight":
        r.con("player.setav health 9000") if "strong" in rest else None
        r.calm(False)
        for ref in mages:
            r.con(f'"{ref}".startcombat player')
    if what == "calm":
        r.calm(True)
    time.sleep(1)
    print("MAGES", r.g.ask(WHERE, " ".join(mages)))


main(*sys.argv[1:])
