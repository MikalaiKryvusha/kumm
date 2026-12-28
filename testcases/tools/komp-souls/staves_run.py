"""Staves at the altar in the running game, TC_komp_staves B1 to B9, and the open cases of both altars with them. [NOT-TESTED]

  staves_run.py go <run> <folder with KrinikOblivionMagicAltars.dll> <folder with KrinikOblivionSmartSoulGems.dll> <folder with KrinikOblivionStaves.esp and .ini>
                                          lock, first game, a cold start WITHOUT both modules, everything out, saves back. Start it behind komp_hidden.py
                                          With S-,E10,E12 at the end only the cases that begin so, both games. The second game looks at the staves alone then
  staves_run.py on <run> [cases]          the first game stopped in a case and is still open, its lock too: the cases again in this game, then the rest of go.
                                          Behind komp_hidden.py --join kumm-staves
  staves_run.py stop <run a or b>         by hand after a stop with the game open, then: staves_run.py back
  staves_run.py back                      the plugin out, Plugins.txt as it was

The first game repeats B3, B5, E10, E11 and E12 of altars.py, whose corrections had not run, then the staves. The second one proves two things at once: an
enchantment that is there and casts after a cold start without our modules is kept by the game itself.
Without the composed pack the names are not in the text table, the altar then shows «<MISSING STRING TABLE ENTRY>», run t1 of 23 December.
"""
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import altars as A  # noqa: E402
from komp_forms import Forms  # noqa: E402

session, say = A.session, A.say
A.WHO = "kumm-staves"
DATA = A.GAME.parents[1] / "Content/Dev/ObvData/Data"
ORDER, KEEP, NAME = DATA / "Plugins.txt", A.ROOT / ".work/staves/his", "KrinikOblivionStaves"
OURS = {".esp": DATA / (NAME + ".esp"), ".ini": DATA / "SyncMap" / (NAME + ".ini")}
STAFF = ("unenchantedstaff01", "missing string table entry")
LONG = "00091326"  # StaffofFireDamageGreater, 80 points for one second
CONTROL = "00091325"  # StaffofFireDamage of the game, 40 points at the target, nothing else
HEAL = ("восст. здоров", "восстановление здоров", "восстановить здоров", "восстановл. здоров", "restore health")
KNOWS = {"паралич": "paralyze", "очаров": "charm"}
RANGE = 'local m=FindFirstOf("VEffectSettingsMenuViewModel") return tostring(m.bIsRangeVisible).."|"..m.RangeText:ToString()'
STRENGTH = "return tostring(controller():K2_GetPawn().ActorValuesPairingComponent:GetIntModifiedActorValue(0))"
FORTIFY = ("повышение атриб", "повыш. атриб", "fortify attrib")


# What hangs on a body, as in actor272/run.py: the meshes of everything attached to it.
WORN = r"""
 local class=StaticFindObject("/Script/Engine.MeshComponent") local out={}
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then
   local o=p.ActorValuesPairingComponent.ObjectRefComponent
   if valid(o) and ("%08x"):format(o.FormIDInstance)==arg then
    local all,list={p},{} p:GetAttachedActors(list,true,true)
    for _,e in ipairs(list) do all[#all+1]=e:get() end
    for _,a in ipairs(all) do if valid(a) then
     for _,e in ipairs(a:K2_GetComponentsByClass(class)) do local c=e:get()
      local ok,m=pcall(function() return c.StaticMesh end)
      if not (ok and valid(m)) then ok,m=pcall(function() return c:GetSkeletalMeshAsset() end) end
      if ok and valid(m) then out[#out+1]=m:GetFName():ToString()..(c:IsVisible() and "" or " (hidden)") end
     end end end
   end
  end
 end
 return table.concat(out,", ")
"""


def loaded():
    names = [x.strip() for x in ORDER.read_text("utf-8-sig").splitlines() if x.strip() and x[0] != "#"]
    return names.index(NAME + ".esp")


class Staves(A.Altars):
    def __init__(self, run):
        super().__init__(run)
        self.blank = f"{loaded():02X}000800"

    def dress(self, mind=100):
        """In the second game the modules are out, there are no logs to look at."""
        names, A.NAMES = A.NAMES, tuple(n for n in A.NAMES if (A.PLUGINS / (n + ".dll")).exists())
        try:
            super().dress(mind)
        finally:
            A.NAMES = names

    def range(self):
        shown, text = self.ask(RANGE).split("|", 1)
        return shown == "true", text

    def make(self, words, name, magnitude, clicks=0, seconds=1):
        """A staff with one effect. clicks: how often the button of the range is pressed. Answers (the new form, what the page said)."""
        for thing in (self.blank, A.GEMS[1600]):
            self.console(f"player.additem {thing} 1")
        self.purse(1000)
        before = set(self.made(A.WEAPON))
        self.lay(STAFF, 1600)
        effect = self.choose(words)
        seen = [self.range()]
        for _ in range(clicks):
            self.ask('FindFirstOf("VEffectSettingsMenuViewModel"):RegisterSendClickedRange() return "range"')
            time.sleep(.6)
            seen.append(self.range())
        self.scroll(0, magnitude)
        self.scroll(2, seconds)
        self.still("page_" + name.replace(" ", "_"), 1920)
        self.okay()
        table, rows = self.table(), self.screen("altar_" + name.replace(" ", "_"), "сек;sec;цел;target;удар;strike;кас;touch;себя;self")
        self.finish(name)
        self.leave()
        new = sorted(set(self.made(A.WEAPON)) - before)
        assert len(new) == 1, f"new weapons {new}, the page said {table}"
        say("staff", name, new[0], effect, seen, table, rows[:5])
        return new[0], seen, rows

    def clear(self):
        """The altars of the stand out of the line of fire: in t2 the ball of fire struck the altar between the hero and his target. The second
        game finds those of the first one in the save."""
        first = A.RUNS / (self.run.name[:-1] + "a") / "combat.json"
        for known in (self.state.get("altars", {}), json.loads(first.read_text("utf8")).get("altars", {}) if first.exists() else {}):
            for ref in known.values():
                self.console(f'"{ref}".disable')
        self.keep(altars={})
        time.sleep(1)

    def sweep(self):
        """The targets go: in t2 four of them stood in a row and the shots took the wrong one, and the save with them killed the hero after a load."""
        from cases import NEW
        for ref in set(self.ask(NEW).split()) - set(self.state.get("altars", {}).values()):
            self.console(f'"{ref}".disable')
        time.sleep(1)

    def place(self, *arguments, **named):
        self.sweep()
        return super().place(*arguments, **named)

    def cast(self, spell):
        self.clear()
        return super().cast(spell)

    def shoot(self, staff, distance):
        """One cast of the staff at the target from this distance, what the target loses."""
        self.clear()
        self.console("player.equipitem " + staff)
        time.sleep(1)
        self.step(distance)
        before = int(re.findall(r"health=(-?\d+)", self.look())[0])
        self.first_person()
        self.track("body", "Combat/IA_Game_Combat_Attack", 20, 30, 110)
        time.sleep(4)
        return before - int(re.findall(r"health=(-?\d+)", self.look())[0])

    def drawn(self):
        from komp_live import scene
        self.say(scene.send("draw"))
        time.sleep(2)

    def control(self):
        """What the staff of the game with 40 points takes at 600 units. A spell is no measure, armour weakens it and leaves a staff alone, t2."""
        self.console(f"player.additem {CONTROL} 1")
        forty = max(self.shoot(CONTROL, 600) for _ in range(2))
        # A second measure: 80 points for one second, as the altar writes its effects. The game counts such an effect in another way than one without a time.
        self.console(f"player.additem {LONG} 1")
        eighty = max(self.shoot(LONG, 600) for _ in range(2))
        say("the staves of the game take: 40 points at once", forty, "80 points for a second", eighty)
        forty = eighty / 2
        self.facts["forty"] = forty
        return forty

    def near(self, got, want, forty):
        return forty > 0 and abs(got / forty - want / 40) < .15

    # -- the cases of the first game --------------------------------------------------------------------------------------
    def s1(self):
        """B1, B2: fire on the target, as the page opens."""
        staff, seen, rows = self.make(A.FIRES, "Komp fire staff", 50)
        self.facts["staff"] = staff
        first = seen[0]
        words = any(re.search("цел|target|расст", r.lower()) for r in rows)
        self.note("S-B1", first[0] and re.search("цел|target|расст", first[1].lower()) and words, "button and range", first, "rows", rows[:4])
        self.place()
        self.console("player.equipitem " + staff)
        self.drawn()
        forty = self.control()
        far = [self.shoot(staff, 600) for _ in range(2)]
        self.still("staff_in_hand", 3840)
        self.note("S-B2", self.near(max(far), 50, forty), "50 points at 600 units take", far, "the staff of the game with 40 takes", forty)

    def s5(self):
        """B5: touch and self."""
        staff, seen, _ = self.make(A.FIRES, "Komp touch staff", 60, clicks=3)
        ranges = [t for _, t in seen]
        self.note("S-B5 button", len(set(ranges[:3])) >= 2, ranges)
        turns = next((i for i, t in enumerate(ranges) if re.search("кас|touch", t.lower())), None)
        assert turns is not None, f"no touch among {ranges}"
        if turns != 3:
            staff, seen, _ = self.make(A.FIRES, "Komp touch two", 60, clicks=turns)
        self.place()
        self.console("player.equipitem " + staff)
        self.drawn()
        close, far = max(self.shoot(staff, 90) for _ in range(2)), self.shoot(staff, 600)
        self.note("S-B5 touch", self.near(close, 60, self.facts.get("forty", 0)) and far == 0, "60 points at 90 units take", close, "at 600", far, "the staff of the game with 40 takes", self.facts.get("forty"))

    def s6(self):
        """B5, B6: a staff that works on its owner, read from his Strength, and one with an effect the list for weapons does not have."""
        staff, seen, _ = self.make(FORTIFY, "Komp strong staff", 20, clicks=1, seconds=120)
        assert re.search("себ|self", seen[-1][1].lower()), f"the first press is not the hero himself: {seen}"
        self.place()
        self.console("player.equipitem " + staff)
        self.drawn()
        before = int(self.ask(STRENGTH))
        self.press("Combat/IA_Game_Combat_Attack", 8)
        time.sleep(4)
        after = int(self.ask(STRENGTH))
        self.still("staff_on_self", 3840)
        self.note("S-B5 self", after - before == 20, "range", seen[-1], "the Strength of the hero", before, "->", after)
        staff, seen, rows = self.make(HEAL, "Komp healing staff", 40)
        self.note("S-B6", staff, "an effect weapons do not have is on a staff", rows[:2])

    def s8(self):
        """B8, B9: a sword and a ring have no button of the range, the sword strikes."""
        self.console(f"player.additem {A.GEMS[1600]} 1")
        self.lay(A.SWORDS, 1600)
        offered = {r["name"].lower() for r in self.items() if r["list"] == "EffectsList"}
        self.choose(A.FIRES)
        sword = self.range()
        self.okay()
        rows = self.screen("sword_altar", "удар;strike;цел;target")
        self.leave()
        self.console(f"player.additem {A.RING} 1")
        self.lay(("кольц", "ring"), 1600)
        self.choose(("характ", "атриб", "attrib"))
        ring = self.range()
        self.leave()
        strikes = any(re.search("удар|strike", r.lower()) for r in rows)
        self.note("S-B8", not sword[0] and strikes, "sword", sword, rows[:3])
        self.note("S-B9", not ring[0], "ring", ring)
        self.console(f"player.additem {self.blank} 1")
        self.lay(STAFF, 1600)
        more = sorted({r["name"].lower() for r in self.items() if r["list"] == "EffectsList"} - offered)
        self.leave()
        self.note("S-B6 list", any("парал" in m or "paral" in m for m in more), "a staff takes more than a sword:", more[:12])

    def first(self, only=""):
        self.dress()
        for spell in self.lessons():
            self.console("player.addspell " + spell)
        for case, step in (("S-B1", self.s1), ("S-B5", self.s5), ("S-B6", self.s6), ("S-B8", self.s8), ("B3", self.b3), ("E10", self.e10), ("B5", self.b5),
                           ("E12", self.e12), ("E11", self.e11)):
            if case.startswith(tuple(only.split(","))):
                self.guard(case, step)
        if not only:
            self.note("B6", self.facts["cases"].get("E10 at 100", [False])[0], "a gem of 800 at Intelligence 100, see E10")
        from souls import Souls
        self.sweep()
        self.clear()
        Souls.save(self)
        for case, step in (("C2", self.c2), ("C3", self.c3)):
            if case.startswith(tuple(only.split(","))):
                self.guard(case, step)
        self.result_()

    # -- the loot, after the save, so that nothing of it is in the second game ------------------------------------------------
    def ours(self):
        """({form: chance of 100} of the chests and shamans our plugin has changed, the forms of the blank staves)"""
        import komp_soul_records as r
        raw = OURS[".esp"].read_bytes()
        own, rare = sum(t == b"MAST" for t, _ in r.fields(raw, 0)), {0x811: 10, 0x812: 3}
        out = {}
        for kind in (b"CONT", b"CREA"):
            for form, (plugin, row) in r.records(kind).items():
                if plugin == NAME + ".esp":
                    refs = [struct.unpack_from("<I", v)[0] for t, v in row if t == b"CNTO"]
                    out.update({form: rare[x & 0xffffff] for x in refs if x >> 24 == own and x & 0xffffff in rare})
        return out, {f for f, (plugin, _) in r.records(b"WEAP").items() if plugin == NAME + ".esp"}, r.records(b"CONT")

    def placed(self, form, count):
        """New references of this form before the hero."""
        before = {n for n, _ in Forms(self.pid).created()}
        self.console(f"player.placeatme {form:08X} {count} 900 0")
        time.sleep(1.5)
        forms = Forms(self.pid)
        return forms, [(n, k) for n, k in forms.created() if n not in before]

    def c2(self):
        """Chests as the game fills them: what lies inside is read from the memory."""
        rare, blank, chests = self.ours()
        for chance, times in ((10, 60), (3, 60)):
            some = [f for f in sorted(rare) if rare[f] == chance and f in chests]
            some = some[::max(1, len(some) // 12)][:12]
            seen, filled, kinds = [], 0, set()
            for form in some:
                forms, new = self.placed(form, times // len(some))
                kinds |= {k for _, k in new}
                for number, _ in new:
                    things = forms.holds(forms.form(number))
                    if not things:  # a chest nobody has asked for its things yet
                        self.console(f'"{number:08x}".additem {A.GOLD} 1')
                        things = Forms(self.pid).holds(forms.form(number))
                    filled += bool(things)
                    seen += [f for f, _ in things if f in blank]
            self.note(f"C2 {chance} of 100", filled >= times * .8 and 0 < len(seen) < times * .4, filled, "chests with things, blank staves", len(seen), [f"{x:08x}" for x in seen],
                      "kinds", [f"{k:x}" for k in kinds])

    def c3(self):
        """Two mages and a shaman. Alive they carry no blank staff, in t2 a conjurer threw his dagger away for one. Dead they leave it. The plugin of the
        run gives it always (.work/team045/esp_sure), the share of the pack is counted by test_staves.py."""
        import komp_soul_records as r
        people = {r.text(row, b"EDID"): f for kind in (b"NPC_", b"CREA") for f, (plugin, row) in r.records(kind).items() if plugin == NAME + ".esp"}
        blank, seen = self.ours()[1], {}
        for who in ("ConjurerMaleBreton3", "NecromancerFemaleBreton3", "GoblinTribeShamanA"):
            _, new = self.placed(people[who], 1)
            body = next((n for n, k in new if k in (0x32, 0x33)), None)
            if not body:
                seen[who] = "nobody came", [hex(k) for _, k in new]
                continue
            time.sleep(3)
            holds = lambda: [f for f, _ in Forms(self.pid).holds(Forms(self.pid).form(body))]
            alive, worn = holds(), self.ask(WORN, f"{body:08x}")
            self.console(f'"{body:08x}".kill')
            time.sleep(5)
            dead = holds()
            seen[who] = not blank & set(alive), bool(blank & set(dead)), worn, len(alive), len(dead)
            say("C3", who, seen[who])
        self.note("C3", all(x[0] is True and x[1] is True for x in seen.values()), seen)

    @staticmethod
    def lessons():
        """One spell of the game for Paralysis, Charm, Restore Health and Resist Fire, so that the hero knows the effects."""
        import komp_soul_records as r
        out = {}
        for form, (_, row) in sorted(r.records(b"SPEL").items()):
            codes = [v[:4] for t, v in row if t == b"EFID"]
            if form >> 24 == 0 and len(codes) == 1 and codes[0] in (b"PARA", b"CHRM", b"REHE", b"RSFI") and r.text(row, b"EDID").startswith("Standard"):
                out.setdefault(codes[0], f"{form:08X}")
        say("lessons", out)
        return out.values()

    # -- the second game: a cold start without our modules ------------------------------------------------------------------
    def second(self, only=""):
        self.dress()
        forms = Forms(self.pid)
        mine = {f"{f:08x}" for f, _ in forms.holds(forms.form(0x14))}
        staff, spell = self.facts.get("staff"), self.facts.get("spell")
        self.place()
        if staff in mine:
            self.console("player.equipitem " + staff)
            self.drawn()
            forty, far = self.control(), [self.shoot(staff, 600) for _ in range(2)]
            self.still("staff_after_restart", 3840)
            self.note("S-B3 S-B4", self.near(max(far), 50, forty), "without the modules, 50 points at 600 units take", far, "the staff of the game with 40 takes", forty)
        else:
            self.note("S-B3 S-B4", False, "the staff", staff, "is not among", len(mine), "things of the hero")
        if only:
            return self.result_()
        there = self.facts.get("sword") in mine
        seventy, ours = self.cast(spell) if spell in self.made() else (70, 0)
        self.note("B9", there and abs(ours / max(seventy, 1) - 200 / 70) < .2, "the sword", there, "the spell", spell, "damage", ours, "beside", seventy, "for 70")
        self.result_()


def temporary_staves():
    return A.trial_files.Trial(KEEP / "active", A.WHO, tuple(OURS.values()), ORDER)


def put(folder):
    trial = temporary_staves()
    trial.check()
    text = ORDER.read_bytes()
    line = b"\r\n" if b"\r\n" in text else b"\n"
    if NAME.lower().encode() + b".esp" in text.lower():
        raise ValueError("Staves already listed")
    trial.stage({p: (Path(folder) / p.name).read_bytes() for p in OURS.values()},
                text.rstrip(b"\r\n") + line + NAME.encode() + b".esp" + line)
    say("plugin in, number", f"{loaded():02X}")


def back():
    from uuid import uuid4
    trial = temporary_staves()
    trial.retire()
    trial.folder.rename(KEEP / ("retired_" + uuid4().hex))
    say("plugin out, Plugins.txt restored")


def step(*args):
    subprocess.run([sys.executable, "-B", "-X", "utf8", str(Path(__file__).resolve()), *map(str, args)], check=True)


def rest_of(run, *only):
    a, b = run + "a", run + "b"
    step("first", a, *only)
    step("stop", a)
    step("bare", b, a)
    step("second", b, *only)
    step("stop", b)


def on(run, *only):
    os.environ["KOMP_CALM"] = "1"
    rest_of(run, *only)
    back()
    subprocess.run([*session.LOCK, "release", "--who", A.WHO], check=True)
    say("DONE")


def go(run, altars, gems, folder, *only):
    a = run + "a"
    os.environ["KOMP_CALM"] = "1"  # in t1 the target of the first game killed the hero during the 32 s of the second one
    with session.with_lock(A.WHO, "staves and altars, one start and one cold start", 34):
        put(folder)
        try:
            step("start", a, altars, gems)
            rest_of(run, *only)
        finally:
            if session.running():
                say("THE GAME IS STILL OPEN: staves_run.py stop, then back")
            else:
                back()
    say("DONE")


if __name__ == "__main__":
    action, *rest = sys.argv[1:] or ["help"]
    if action in ("go", "on"):
        dict(go=go, on=on)[action](*rest)
    elif action == "start":
        temporary_staves().ready()
        A.start(rest[0], rest[1], rest[2], A.STAND)
    elif action == "bare":
        temporary_staves().ready()
        previous = A.trial_files.run_path(A.RUNS, rest[1])
        A.trial_files.start_bare(session, A.RUNS, rest[0], A.WHO, A.PLUGINS, A.NAMES, previous / "after/SaveGames")
    elif action == "stop":
        A.stop(rest[0], bare=rest[0].endswith("b"))
    elif action == "back":
        back()
    elif action in ("first", "second"):
        getattr(Staves(rest[0]), action)(*rest[1:])
    elif action == "case":
        print(getattr(Staves(rest[0]), rest[1])(*rest[2:]))
    else:
        raise SystemExit(__doc__)
