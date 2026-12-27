"""stand.py do <run> people.py put <shot> | back <shot> | where | gone      the people of a shot, for `march` with `path`

put: places everybody named in `people` of the shot, [{"base": "000BE330", "at": [x, y, z], "yaw": 90, "give": ["0002CF9F"]}, ...], at his mark. The hero has to be in that place already,
     `look` or `take` of the same shot brings him there. Their numbers go into <run>/mages.json, where `take` finds them as 1, 2, 3 of `march`.
     `held`: true keeps a person on his mark until a line of `say` lets him go, the way of the gate of Kvatch in film 3, sources/pace/kvatch.lua.
back: everybody of the last `put` on his mark again for the next take, the dead stand up. Fifteen of them in one call and not fifteen new ones beside the old.
where: where everybody of mages.json stands, alive or dead. gone: hides them for the rest of the start, `disable` of a person blocked the channel in run f4f.
[NOT-TESTED in the game]
"""
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stage  # noqa: E402

WHERE = """
 local out={} for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do if valid(p) and valid(p.ActorValuesPairingComponent) then
  local o=p.ActorValuesPairingComponent.ObjectRefComponent
  if valid(o) and arg:find(("%08x"):format(o.FormIDInstance)) then local l=p:K2_GetActorLocation()
   out[#out+1]=("%08x at %.0f %.0f %.0f looks %.0f, %s, %s"):format(o.FormIDInstance,l.X/1.42875,-l.Y/1.42875,l.Z/1.42875,p:K2_GetActorRotation().Yaw+90,p:IsDead() and "dead" or "alive",p:GetClass():GetFName():ToString()) end end end
 return table.concat(out,"; ")
"""
# Every reference made in this game, living or not, and the place of one of them.
MADE = """
 local out={} for _,o in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do if valid(o) and o.FormIDInstance>=0xff000000 then out[#out+1]=("%08x"):format(o.FormIDInstance) end end
 return table.concat(out," ")
"""
STANDS = """
 for _,o in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do if valid(o) and ("%08x"):format(o.FormIDInstance)==arg and valid(o:GetOwner()) then
  local l=o:GetOwner():K2_GetActorLocation() return ("%.0f %.0f %.0f %s"):format(l.X/1.42875,-l.Y/1.42875,l.Z/1.42875,o:GetOwner():GetFullName():match("^%S+")) end end
 return "nowhere"
"""
HIDE = """
 local n=0 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do if valid(p) and valid(p.ActorValuesPairingComponent) then local o=p.ActorValuesPairingComponent.ObjectRefComponent
  if valid(o) and arg:find(("%08x"):format(o.FormIDInstance)) then p:SetActorHiddenInGame(true) n=n+1 end end end return n.." hidden"
"""


def back(refs, people, where):
    """The console lines that bring everybody to his mark again: the dead stand up, nobody fights, the held are held. where: what WHERE has answered."""
    out = []
    for ref, person in zip(refs, people):
        x, y, z = person["at"]
        if f"{ref} at" in where and ", dead," in where.split(f"{ref} at")[1].split(";")[0]:
            out.append(f'"{ref}".resurrect 1')
        out += [f'"{ref}".stopcombat', *([f'"{ref}".setrestrained 1'] if person.get("held") else []), f'"{ref}".setpos x {x}', f'"{ref}".setpos y {y}', f'"{ref}".setpos z {z}',
                f'"{ref}".setangle z {person["yaw"]}', *([f'"{ref}".setalert 1'] if person.get("held") else [])]
    return out


def main(name, what, *rest):
    r, _ = stage.stand(name)
    import komp_rings  # noqa: F401  the way to komp-combat
    import cases
    note = r.g.run / "mages.json"
    refs = json.loads(note.read_text()) if note.exists() else []
    if what == "put":
        refs = []
        r.calm(True)
        for n, person in enumerate(stage.choice()[1][rest[0]]["people"]):
            before = set(r.g.ask(cases.NEW).split())
            base = person["base"] if isinstance(person["base"], str) else r.form(tuple(person["base"]))        # ["plugin.esp", number inside it]
            r.con(f"player.placeatme {base.lower()} 1 300 {n % 4}")
            for _ in range(20):
                time.sleep(.5)
                fresh = set(r.g.ask(cases.NEW).split()) - before
                if fresh:
                    break
            assert len(fresh) == 1, fresh
            ref = fresh.pop()
            refs.append(ref)
            x, y, z = person["at"]
            r.con(f'"{ref}".setpos x {x}', f'"{ref}".setpos y {y}', f'"{ref}".setpos z {z}', f'"{ref}".setangle z {person["yaw"]}')
            for form in person.get("give", []):
                r.con(f'"{ref}".additem {form} 1', f'"{ref}".equipitem {form} 1')
            if person.get("held"):              # he stands ready with his mind on, `say` of the shot lets him go: "@3.setrestrained 0", "@3.startcombat player". So the daedra of film 3 came out of the gate
                r.con(f'"{ref}".setrestrained 1', f'"{ref}".setalert 1')
        note.write_text(json.dumps(refs))
        for thing in stage.choice()[1][rest[0]].get("things", []):      # a fire on a wall: [{"base": "0002CF89", "at": [x, y, z]}]. Not in mages.json, `take` counts living people there
            before = set(r.g.ask(MADE).split())
            r.con(f"player.placeatme {thing['base'].lower()} 1 300 2")
            for _ in range(20):
                time.sleep(.5)
                fresh = set(r.g.ask(MADE).split()) - before
                if fresh:
                    break
            assert len(fresh) == 1, fresh
            ref = fresh.pop()
            r.con(*(f'"{ref}".setpos {axis} {v}' for axis, v in zip("xyz", thing["at"])))
            time.sleep(1)
            print("THING", thing["base"], ref, r.g.ask(STANDS, ref))
        time.sleep(2)
    if what == "back":
        people = stage.choice()[1][rest[0]]["people"]
        assert len(refs) == len(people), "the people of another shot stand here"
        r.calm(True)
        r.con(*back(refs, people, r.g.ask(WHERE, " ".join(refs))))
        time.sleep(2)
    if what == "gone":
        print(r.g.ask(HIDE, " ".join(refs)))
    print("PEOPLE", r.g.ask(WHERE, " ".join(refs)))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
