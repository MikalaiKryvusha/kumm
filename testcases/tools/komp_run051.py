"""The run of pack 0.5.1 beside an open game of the seat, what has no runner of its own. Plan 189, a save nobody plays:

  stand.py do <run> testcases/tools/komp_run051.py rays            both numbers of the water by rays, 1 1 wanted before any picture
  stand.py do <run> testcases/tools/komp_run051.py shadow          bug 312: bow and quiver in first and third person, before a talk, in the menu of the coachman, after a refusal and after a paid ride
  stand.py do <run> testcases/tools/komp_run051.py gems            TC_komp_souls101 E2: an empty, a part filled and a full gem in the bag, each says its charge in its row
  stand.py do <run> testcases/tools/komp_run051.py models          two notes and an axe of 0.5.0 without a model, on the ground before the hero
  stand.py do <run> testcases/tools/komp_run051.py modlist         the list of mods of the game, our libraries with their category
  stand.py do <run> testcases/tools/komp_run051.py bones           the skeletons of the cave and the lake, komp_common047.py

The rest of the run: komp_quick_weapon.py q8 q9, komp_magic_delete.py d1 d2 d3 d4. [NOT-TESTED]
"""
from pathlib import Path
import re
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045"), str(HERE / "komp-souls"), str(HERE / "komp-combat"), str(ROOT / ".work/pack15")]
import cases15 as c  # noqa: E402
import komp_travel047 as travel  # noqa: E402

k = c.common
TOGGLE, POV = "Actions/IA_Game_Actions_TogglePOV", 'return ("%d"):format(controller().POV)'
SWORDLESS = "player.removeallitems"
BOW, ARROWS = "00025231", "00017829"
# Every mesh of the weapon on the back and of the quiver: does it cast, is it seen. The body of the hero stands in the first line.
CAST = """
 local h=controller():K2_GetPawn() local pair=h.WeaponsPairingComponent local cls=StaticFindObject("/Script/Engine.MeshComponent")
 local out={("body visible=%s cast=%s hidden=%s"):format(tostring(h.Mesh:IsVisible()),tostring(h.Mesh.CastShadow),tostring(h.Mesh.bCastHiddenShadow))}
 for slot,o in pairs({bow=pair.WeaponActor,quiver=pair.QuiverActor}) do if valid(o) then
  for _,e in ipairs(o:K2_GetComponentsByClass(cls)) do local m=e:get() if valid(m) then
   out[#out+1]=("%s %s cast=%s visible=%s"):format(slot,m:GetFName():ToString(),tostring(m.CastShadow),tostring(m:IsVisible())) end end end end
 return table.concat(out,"\\n")
"""


class Rider(travel.Travel):
    """The coach helpers on the stand of the seat: same run folder, windows and checks of komp_common047."""


def shadow(r):
    g = r.g
    r.con(SWORDLESS, f"player.additem {BOW} 1", f"player.additem {ARROWS} 30", f"player.equipitem {BOW}", f"player.equipitem {ARROWS}")
    time.sleep(2)
    rider = Rider(r.g.run)

    trace = Path(g.run) / "shadow_steps.log"

    def mark(step):
        with trace.open("a", encoding="utf8") as log:
            print(time.time(), step, file=log)

    def look(tag, first):
        """first: the view wanted. The gear casts nothing in first person, everything in third."""
        mark(tag + " begin")
        pov = g.ask(POV)
        if (pov == "0") != first:
            g.press(TOGGLE, 1)
            time.sleep(3)
            pov = g.ask(POV)
        mark(f"{tag} POV {pov}")
        raw = g.ask(CAST)
        (Path(g.run) / f"shadow_{tag}.txt").write_text(raw, "utf8")
        mark(tag + " saved")
        rows = raw.splitlines()
        if not pov.isdecimal() or (pov == "0") != first:
            raise RuntimeError(f"{tag} unexpected POV {pov}")
        gear = [x for x in rows if x.startswith(("bow", "quiver"))]
        casting = [x for x in gear if "cast=true" in x]
        wanted = 0 if first else len(gear)
        r.check(f"312 {tag}: {'no shadow of the gear in first person' if first else 'the gear casts in third person'}", len(gear) >= 3 and len(casting) == wanted,
                f"{len(casting)} of {len(gear)} cast · {rows[0]}", f"{wanted} of {len(gear)}")

    # p15c_ridez_001207.out: hero 10547, coach stop 10541. The requested
    # travel Z is above the floor. Check the pawn after travel settles.
    floor = """
 local h=controller():K2_GetPawn() local p=h:K2_GetActorLocation()
 return ("%.0f %.0f %.0f %d %d"):format(p.X,p.Y,p.Z,h.CharacterMovement.MovementMode,
  h.ActorValuesPairingComponent:GetIntModifiedActorValue(8))
"""
    for attempt in range(2):
        mark(f"Kvatch go {attempt+1}")
        rider.go((-146938, -27082, 7500 if not attempt else 7508))
        previous = None
        for sample in range(5):
            if sample:
                time.sleep(1)
            raw = g.ask(floor)
            mark("landing " + raw)
            x, y, z, mode, hp = map(int, raw.split())
            if hp <= 0 or abs(x + 209938) > 500 or abs(y - 38693) > 500:
                raise RuntimeError(f"Unexpected Kvatch arrival {raw}")
            grounded = mode in (1, 2) and abs(z - 10541) <= 300
            if grounded and previous is not None and abs(z - previous) <= 5:
                break
            previous = z if grounded else None
        else:
            continue
        break
    else:
        raise RuntimeError("No stable ground at Kvatch after two arrivals")
    mark("Kvatch grounded")
    r.con("set timescale to 0", "set gamehour to 13.5", "fw 00038EF0")
    rider.purse(500)
    time.sleep(30)
    look("loaded_first", True)
    look("loaded_third", False)
    look("back_first", True)
    rider.hail(travel.COACHMAN, rider.words["name"])
    box = rider.box()
    (Path(g.run) / "shadow_in_menu.txt").write_text(g.ask(CAST), "utf8")
    rider.press(box, rider.words["cancel"])
    time.sleep(4)
    g.ready()
    look("after_refusal_first", True)
    g.still("312_after_refusal", 3840)
    look("after_refusal_third", False)
    g.still("312_third", 3840)
    look("again_first", True)
    rider.ride("312", "Kvatch", "Anvil")
    time.sleep(30)
    look("after_ride_first", True)
    g.ask(k.LOOK, "-35 90")
    time.sleep(2)
    g.still("312_after_ride", 3840)
    look("after_ride_third", False)
    r.bad += rider.bad


def gems(r):
    """A grand gem with three rats, one that was never used, one full from the start. Then one of them is emptied by a sword and stands beside a new empty one."""
    import souls as s
    s.RUNS = c.RUNS
    r.con(SWORDLESS)
    rats = s.Souls(str(r.g.run))
    rats.dress()
    rats.console(f"player.additem {s.GRAND} 1")
    for _ in range(3):
        rats.trap(s.RAT)
    r.windows()
    r.con(f"player.additem {s.GRAND} 2", "player.additem 000382E0 1")
    time.sleep(1)
    rows = [x for x in r.bag() if re.search(r"/\d{2,}", x["name"]) or "душ" in x["name"].lower() or "soul" in x["name"].lower()]
    for row in rows:
        print("row:", row)
    r.g.still("E2_bag", 3840)
    names = [x["name"] for x in rows]
    r.check("E2 the gem of three rats says 450/1600", any("450/1600" in n for n in names), names, "450/1600")
    r.check("E2 the unused ones stand apart from it", any("0/1600" in n or "/" not in n for n in names) and len(names) >= 2, names, "a row of their own")
    r.check("E2 no raw key and no empty row", not any("LOC_" in n or not n.strip() for n in names), names, "words a player reads")
    r.close()


def gems_still(r):
    """Immediately after gems, before shadow clears inventory. Live verification pending."""
    # komp_trials.ROBE and NEXT_TAB, without importing that stand (it reassigns turn.WHO).
    robe = "000748AB"
    turn = """
 for _,w in ipairs(FindAllOf("WBP_OriginalMenu_Inventory_C") or {}) do
  if valid(w) and w:IsVisible() then w:ChangeTab(true) return "next tab" end
 end return "no page"
"""
    # Use the filtered list index, never InventoryIndex. No click (would recharge).
    select = """
 local hits={}
 for _,v in ipairs(FindAllOf("ListView") or {}) do
  if valid(v) and v:IsVisible() then
   for i,e in ipairs(v:GetListItems()) do
    local item=e:get()
    local ok,name=pcall(function() return item:GetProperties().Name:ToString() end)
    if ok and name==arg then hits[#hits+1]={v,i-1,item} end
   end
  end
 end
 if #hits~=1 then return "matches "..#hits end
 local v,n,item=table.unpack(hits[1])
 if MOVE then
  v:ScrollIndexIntoView(n) v:NavigateToIndex(n) v:SetSelectedIndex(n)
  return "moved"
 end
 local ok,s=pcall(function() return v:BP_GetSelectedItem() end)
 if not ok or not valid(s) then s=v:GetSelectedItem() end
 return valid(s) and s:GetAddress()==item:GetAddress() and "selected" or "wrong selection"
"""
    r.con(f"player.additem {robe} 1", f"player.equipitem {robe}")
    time.sleep(1)
    rows = r.bag()
    target = [x["name"] for x in rows if re.search(r"(?<!\d)450/1600(?!\d)", x["name"])]
    if len(target) != 1 or not any(x["worn"] and re.search("роб|манти|одеян|балахон|ряса|robe", x["name"], re.I) for x in rows):
        raise RuntimeError(f"Need the dressed gems fixture, got {rows}")
    for step in range(5):
        texts = r.texts()
        if any(t.casefold() in ("разное", "misc", "misc.", "miscellaneous") for t in texts):
            break
        if step == 4 or r.g.ask(turn) != "next tab":
            raise RuntimeError("Gem not visible in the five inventory tabs")
        time.sleep(.9)
    if r.g.ask(select.replace("MOVE", "true"), target[0]) != "moved":
        raise RuntimeError("No unique gem in the visible list")
    time.sleep(1)
    if r.g.ask(select.replace("MOVE", "false"), target[0]) != "selected" or not any(target[0] in t for t in r.texts()):
        raise RuntimeError("The charged gem did not stay selected and visible")
    r.g.still("E2_misc_450", 3840)
    # Run.case handles local failures and propagates remote failures without a close.
    r.close()


def models(r):
    """The thing is laid on the ground before the hero. Without a model there is nothing to see and nothing under the crosshair."""
    little, patch = "LittleLocations.esp", "Unofficial Oblivion Remastered Patch.esp"
    r.g.first_person()
    for label, plugin, form in (("note_1", little, 0x00762D), ("note_2", little, 0x0152F1), ("axe", patch, 0x0016B2)):
        number = k.number((plugin, form))
        r.con(f"player.additem {number} 1")
        row = [x["name"] for x in r.bag()]
        r.g.still(f"models_{label}_bag", 3840)
        r.close()
        r.con(f"player.placeatme {number} 1 90 0")
        time.sleep(2)
        r.g.ask(k.LOOK, "-40 0")
        time.sleep(1.5)
        r.g.still(f"models_{label}_ground", 3840)
        print(label, number, row[-3:])


def modlist(r):
    import runpy
    sys.argv = ["modlist.py", Path(r.g.run).name]
    runpy.run_path(str(ROOT / ".work/coord21/modlist.py"), run_name="__main__")


def rays(r):
    said = r.g.ask(c.RAYS)
    r.check("water by rays is on", said.split() in (["1.0", "1.0"], ["1", "1"]), said, "1 1")


def main(name, *words):
    r = c.stand(name)
    for word in words:
        if word == "bones":
            r.bones()
        else:
            r.case(word, lambda step=globals()[word]: step(r))
    return c.end(r)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    sys.exit(main(*sys.argv[1:]))
