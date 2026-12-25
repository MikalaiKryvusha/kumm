"""The common run of 0.4.7 in the game, cases R, T, A, N and D of .work/team047/QUEUE.md, in short starts on the hidden desktop. [NOT-TESTED in the game, komp_common047_fake.py walks it without one]

  komp_common047.py list                      the starts, their cases and what each of them needs
  komp_common047.py <start> <lock name>       one start. The caller holds the machine lock under that name, a Full edition is installed, the game is closed
  komp_common047.py inside <start> <run>      the half behind komp_hidden.py, called by the line above

Every case prints PASS or FAIL, what was seen and what is wanted. SEE means a still or a film for the eye. A case that breaks does not stop the next one.
The pack is known by its receipt: on 0.4.6 the same start asks for the numbers of 0.4.6, that is the control of the stand itself.
Things, stages, hour and place are set through the remote. Records of plugins are asked for by plugin and number, their place in the load order changes with the pack.
Results: .work/common047/<run>.out, stills and texts in .work/common047/runs/<run>. Saves for a later start: .work/common047/saves.
Exit code 0 when every case passed, 1 when one failed, 2 when the start did not come to its end.
"""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parent.parent
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045"), str(HERE / "komp-combat"), str(HERE / "komp-texts")]
import komp_session as session  # noqa: E402
import run  # noqa: E402
import turn  # noqa: E402
from komp_forms import Forms  # noqa: E402
from texts import form as number  # noqa: E402

WORK = KUMM / ".work/common047"
SAVED = Path.home() / "Documents/My Games/Oblivion Remastered/Saved/SaveGames"
HERO = 0x14

HELD = 'return tostring(FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing())'
# A question or a message of the game: its first button. The text has to stand on the screen, the model keeps an old one.
MESSAGE = """
 local vm=FindFirstOf("VMessageMenuViewModel") if not valid(vm) then return "no message" end
 local text=vm:GetMessage():ToString() local line=text:match("[^\\r\\n]+")
 if not line or actions.widgets(line)=="" then return "no message" end
 vm:RegisterSendClickedButton(0) return "answered: "..line
"""
# Turns the view until the crosshair names a door, a few frames for each direction. The answer lies in KompSeen, SEEN reads it.
SWEEP = """
 local pc=controller() local vm=FindFirstOf("VHUDInfoViewModel") if not valid(vm) then return "no crosshair" end
 pc:SetIgnoreLookInput(true) KompSeen="looking"
 local turns={} for _,p in ipairs({0,-12,10,-28}) do for y=0,345,15 do turns[#turns+1]={p,y} end end
 local function step(i)
  if not valid(pc) or not valid(vm) then KompSeen="gone" return end
  if i>0 and vm:HasContent() then
   local to=vm:GetTargetedDoorDestinationName():ToString()
   if to~="" then KompSeen=("door|%s|%s|%d %d"):format(vm:GetTargetedItemName():ToString(),to,turns[i][1],turns[i][2]) return end
  end
  if i==#turns then KompSeen="nothing" return end
  pc:SetControlRotation({Pitch=turns[i+1][1],Yaw=turns[i+1][2],Roll=0})
  ExecuteInGameThreadAfterFrames(6,function()
   local ok,why=pcall(step,i+1) if not ok then KompSeen="LUA "..tostring(why) end
  end)
 end
 step(0) return "looking"
"""
SEEN = "return tostring(KompSeen)"
# Some steps away from where the hero stands: distance and direction in degrees.
ASIDE = """
 local d,a=arg:match("^(%S+) (%S+)$") a=math.rad(tonumber(a)) d=tonumber(d)
 local h=controller():K2_GetPawn() local p=h:K2_GetActorLocation()
 return tostring(h:K2_TeleportTo({X=p.X+math.cos(a)*d,Y=p.Y+math.sin(a)*d,Z=p.Z+20},h:K2_GetActorRotation()))
"""
PLACE = 'local h=controller():K2_GetPawn() local p=h:K2_GetActorLocation() return ("%s|%.0f %.0f %.0f"):format(h:GetFullName(),p.X,p.Y,p.Z)'
# Every marker of the world map: may the hero travel there, its kind, its name.
MARKERS = """
 local out={} local vm=FindFirstOf("VMapMenuViewModel"):GetWorldMapMenuViewModel()
 vm.MapIcons:ForEach(function(_,e) local r=e:get() out[#out+1]=(r.FastTravelEnabled and 1 or 0).."|"..tostring(r.Type).."|"..r.Name:ToString() end)
 return table.concat(out,"\\n")
"""
# Beside the markers that case V3 of the row `travel` asks for: the south gate of Chorrol, the stables of Bruma and of Cheydinhal, agreed with «Моды дорог».
TOWNS = {"Chorrol": (-64641, 92031, 14184), "Bruma": (30488, 149134, 25832), "Cheydinhal": (112502, 92067, 7154)}
SPIRE = "dlcfrostcrag.esp"
KEY, DOOR = (SPIRE, 0x000D50), (SPIRE, 0x003EF3)
# Three fighters whose style mod 2792 changes, each with the part of the changes that fits it: (base, name). Bandits of close combat have no style, the mod does not touch them.
FIGHTERS = {"goblin": "0001FCB1", "skeleton": "0002F474", "wolf": "0006E912"}
# Follows one fighter for so many seconds: every change of his action of the old engine is counted, the hero stands with his back to him and swings his sword into the air
# every 1.6 s, because an enemy blocks against a blow alone. The numbers lie in KompFight, FOUGHT reads them.
FIGHT = """
 local ref,seconds=arg:match("^(%S+) (%S+)$") local pc=controller() local h=pc:K2_GetPawn() local foe
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then local o=p.ActorValuesPairingComponent.ObjectRefComponent
   if valid(o) and ("%08x"):format(o.FormIDInstance)==ref then foe=p end end
 end
 if not foe then return "gone" end
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local swing=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_Attack.IA_Game_Combat_Attack")
 local me={n={},frames=0,near=0,ends=os.clock()+tonumber(seconds),state="fighting"} KompFight=me local last
 local function frame()
  local now=os.clock()
  if now>me.ends then me.state="over" return end
  if not valid(foe) or not valid(h) then me.state="gone" return end
  local a=foe:GetOblivionAnimAction()
  if a~=last then last=a local k=tostring(a) me.n[k]=(me.n[k] or 0)+1 end
  local x,y=h:K2_GetActorLocation(),foe:K2_GetActorLocation()
  me.frames=me.frames+1 if (x.X-y.X)^2+(x.Y-y.Y)^2<400^2 then me.near=me.near+1 end
  pc:SetControlRotation({Pitch=0,Yaw=math.deg(math.atan(x.Y-y.Y,x.X-y.X)),Roll=0})
  if now%1.6<.06 then input:InjectInputVectorForAction(swing,{X=1,Y=0,Z=0},{},{}) end
  ExecuteInGameThreadAfterFrames(1,function() local ok,why=pcall(frame) if not ok then me.state="LUA "..tostring(why) end end)
 end
 frame() return "fighting"
"""
FOUGHT = """
 local me=KompFight local e=StaticFindObject("/Script/Altar.EOblivionAnimAction") local out={me.state,me.frames,me.near}
 for k,n in pairs(me.n) do local name=k pcall(function() name=e:GetNameByValue(tonumber(k)):ToString():match("[^:]+$") end) out[#out+1]=name.."="..n end
 return table.concat(out,"|")
"""
# The actions of the old engine by number, for a game that does not tell their names.
ACTIONS = dict(enumerate("EquipWeapon UnequipWeapon Attack AttackFollowThrough AttackBow AttackBowArrowAttached Block Recoil Stagger Dodge LowerBodyAnim SpecialIdle ScriptAnimation".split()))
ACTIONS = {str(k): v for k, v in ACTIONS.items()}
MEMOIRS, ARRIVAL = (SPIRE, 0x00EFBF), (65488, 144544, 38848)       # the book of the main room, the marker whose 500 units begin the quest of the spire
GUILD_DONE = "setstage MG18KingofWorms 100"
KEY_NAME = {"ru": "Ключ от Шпиля Фросткрег", "en": "Frostcrag Spire Key"}
SPIRE_20 = {"ru": "Я у Шпиля Фросткрег", "en": "I've arrived at Frostcrag Spire"}
SPIRE_30 = {"ru": "Внутри башни Фросткрег", "en": "I've discovered a dusty tome"}
# What the bag shows: place, worn, count, price, armour, the record's own name, the name a player reads.
BAG = """
 local m=FindFirstOf("VInventoryMenuViewModel") if not valid(m) then return "no bag" end local out={}
 for _,e in ipairs(m:GetInventory()) do local r=e:get() local own="?" pcall(function() own=r.form:GetFName():ToString() end)
  out[#out+1]=("%d|%d|%d|%.2f|%.2f|%s|%s"):format(r.InventoryIndex,r.bIsEquiped and 1 or 0,r.Count,r.Price,r.ArmorRating,own,r.Name:ToString()) end
 return table.concat(out,"\n")
"""


class Stand(run.Run):
    def __init__(self, folder):
        super().__init__(folder)
        receipt = json.loads(turn.RECEIPT.read_text("utf-8-sig"))
        self.version, self.language = receipt["version"], receipt["language"]
        self.before = self.version == "0.4.6"
        self.forms = Forms(self.g.pid)
        self.notices = []                           # the entries of the journal that came as a window
        self.g.keep(calm=True, still=True)          # komp_enter.py has sent both toggles, KOMP_CALM
        self.god(True)

    def check(self, case, ok, *facts):
        """facts: what was seen, then what is wanted."""
        words = [w for name, fact in zip(("· seen:", "· wanted:"), facts) for w in (name, fact)]
        self.say("PASS" if ok else "FAIL", case, *words, *facts[2:])
        return ok

    def held(self):
        """{form: how many} of the hero, read in the memory of the game, no menu is opened."""
        return dict(self.forms.holds(self.forms.form(HERO)))

    def count(self, what):
        return self.held().get(int(number(what), 16), 0)

    def until(self, read, wanted, seconds):
        """(the last value, after how many seconds). Ends as soon as it is the wanted one."""
        began = time.time()
        while True:
            now, spent = read(), time.time() - began
            if now == wanted or spent >= seconds:
                return now, round(spent, 1)
            time.sleep(.1)

    def windows(self, quiet=4, longest=90):
        """Every window that stops the world gets its first button, until none has come for `quiet` seconds. The end of the guild of mages brings a dozen of them one after
        the other with a second between, run old144017. IsFreezing may stay true behind a closed window, so nothing left to press counts as quiet as well."""
        said, last, ends = [], time.time(), time.time() + longest
        while time.time() - last < quiet:
            if time.time() > ends:
                raise RuntimeError(f"windows without an end: {said[-3:]}")
            answer = "nothing"
            if self.g.ask(HELD) == "true":
                self.notices += [x for x in self.texts() if len(x) > 40]
                answer = self.g.ask(run.POPUP)
                if answer == "no window":
                    answer = self.g.ask(MESSAGE)
            if answer not in ("nothing", "no message"):
                said.append(answer)
                last = time.time()
            time.sleep(.8)
        if said:
            session.say(len(said), "windows closed:", *dict.fromkeys(said))
        return said

    def bag(self):
        """The rows of the bag as a player sees them, {place, worn, count, price, armour, record, name}."""
        self.open("Inventory")
        rows = [x.split("|", 6) for x in self.g.ask(BAG).splitlines() if x.count("|") >= 6]
        return [dict(place=r[0], worn=r[1] == "1", count=int(r[2]), price=float(r[3]), armour=float(r[4]), record=r[5], name=r[6]) for r in rows]

    def move(self, x, y, z, yaw=0):
        """A step inside the loaded world, a place in the numbers of the game. No travel, nothing is loaded."""
        return self.g.ask(run.MOVE, f"{x * run.UNREAL:.0f} {-y * run.UNREAL:.0f} {z * run.UNREAL + 40:.0f} {yaw}") == "true"

    def texts(self):
        """Every text a player sees now."""
        rows = (x.partition("\t")[2].strip() for x in self.scene.send("widgets").splitlines())
        return list(dict.fromkeys(x for x in rows if x))

    def said_after(self, action, seconds=5):
        """What appears on the screen after an action."""
        known, new = set(self.texts()), []
        action()
        ends = time.time() + seconds
        while time.time() < ends:
            for text in self.texts():
                if text not in known:
                    known.add(text)
                    new.append(text)
            time.sleep(.2)
        return new

    def save(self, name):
        """A quicksave of the open game, kept with its list of saves under .work/common047/saves/<name> for a later start."""
        self.windows()                  # behind an open window the game saves nothing and says nothing, run old144017
        began = time.time()
        self.scene.send("quicksave")
        for _ in range(60):
            time.sleep(.5)
            new = [p for p in SAVED.glob("quicksave*.sav") if p.stat().st_mtime > began]
            if new and time.time() - max(p.stat().st_mtime for p in new) > 3:
                folder = WORK / "saves" / name
                folder.mkdir(parents=True, exist_ok=True)
                for old in folder.glob("*.sav"):
                    old.unlink()
                for file in (max(new, key=lambda p: p.stat().st_mtime), SAVED / "saves_meta.sav"):
                    shutil.copy2(file, folder / file.name)
                return self.check(f"the hero is saved for a later start, {name}", True, sorted(p.name for p in folder.iterdir()))
        self.g.still("no_quicksave", 1920)
        return self.check(f"the hero is saved for a later start, {name}", False, "no new quicksave in 30 s")

    def to_world(self, case, x, y, z, heading=0):
        """Tamriel by the numbers of the game. A place inside a slope moves nobody and says nothing, so the distance is read."""
        self.travel(f"player.positionworld {x} {y} {z} {heading} Tamriel")
        at = [float(v) for v in self.g.ask(PLACE).split("|")[1].split()]
        away = ((at[0] / run.UNREAL - x) ** 2 + (at[1] / run.UNREAL + y) ** 2) ** .5
        return self.check(f"{case} the hero stands there", away < 1500, f"{away:.0f} units away", "below 1500")

    def world_map(self, label):
        """{name: may travel} of every marker, a still of the whole province beside it."""
        at = self.open("Map")
        if at["page"] == "0":
            self.g.ask(run.SWITCH, "1")
            time.sleep(3)
        self.g.ask(run.WHOLE)
        time.sleep(1.5)
        rows = [x.split("|", 2) for x in self.g.ask(MARKERS).splitlines() if x.count("|") >= 2]
        self.g.still(label, 3840)
        self.close()
        (Path(self.g.run) / f"{label}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=0), "utf8")
        return {name: may == "1" for may, _, name in rows}

    # -- bug 308, the key of Frostcrag Spire
    def key_reader(self):
        """The count itself is proven first: a thing that is given is seen, else a 0 would say nothing."""
        ring = "00000B86"
        had = self.count(ring)
        self.g.console(f"player.additem {ring} 1")
        now, _ = self.until(lambda: self.count(ring), had + 1, 5)
        self.check("T0 the stand sees a thing that is given", now == had + 1, now, had + 1)

    def archmage(self):
        """Stage 100 of the last quest of the guild. Returns the keys he has then and after how many seconds."""
        before = self.held()
        self.g.console(GUILD_DONE)
        key, after = self.until(lambda: self.count(KEY), 1, 1 if self.before else 5)
        self.windows()
        time.sleep(1)
        new = {f"{k:08x}": v - before.get(k, 0) for k, v in self.held().items() if v > before.get(k, 0)}
        others = [k for k in new if int(k, 16) != int(number(KEY), 16)]
        self.check("T2 robe and hood of the archmage came", len(others) >= 2, new, "two new things beside the key")
        return key, after

    def to_the_door(self):
        self.travel(f"player.moveto {number(DOOR)}")
        self.windows()
        self.g.first_person()

    def find_door(self):
        """The view on the door of the spire. The hero stands in its frame after moveto, so the next tries begin some steps away."""
        for aside in (None, "150 0", "150 90", "150 180", "150 270"):
            if aside:
                self.g.ask(ASIDE, aside)
                time.sleep(.8)
            self.g.ask(SWEEP)
            ends = time.time() + 40
            while (row := self.g.ask(SEEN)) == "looking" and time.time() < ends:
                time.sleep(.4)
            session.say("the crosshair:", row)
            if row.startswith("door"):
                return row
        raise RuntimeError("no door under the crosshair")

    def try_door(self, case, opens):
        """The player's own Activate on the door, what the game answers, and where the hero is afterwards."""
        label = re.sub(r"\W+", "_", case)[:30]
        self.find_door()
        self.g.still(label + "_before", 1920)
        outside = self.g.ask(PLACE).split("|")[0]
        activate = lambda: self.g.press("Actions/IA_Game_Actions_Activate", 3)
        for _ in range(3):              # a window of a quest may take the press, run old144017
            said = self.said_after(lambda: (activate(), time.sleep(.7), self.g.still(label + "_answer", 3840)))
            about = [x for x in said if re.search("ключ|key", x, re.I)]
            if about or not self.windows():
                break
        if not opens:
            there = self.g.ask(PLACE).split("|")[0]
            return self.check(case, bool(about) and there == outside, about or said, "«Вам нужен ключ», the hero stays outside", there)
        self.windows()
        inside = self.g.ask(PLACE)
        if inside.split("|")[0] == outside:         # the first press unlocks, the second goes in
            activate()
            time.sleep(12)
            self.windows()
            inside = self.g.ask(PLACE)
        time.sleep(35)                              # the remote knows nothing of this travel, so its rest is kept here
        self.g.still(label + "_inside", 1920)
        return self.check(case, bool(about) and inside.split("|")[0] != outside, about or said, "the key is named, the hero stands inside", inside)

    def key(self):
        """T1, T2, T3, T6 and the first half of T4: a hero without the guild becomes archmage before the door."""
        self.case("T0", self.key_reader)

        def below():
            seen = [self.count(KEY)]
            time.sleep(10)
            seen.append(self.count(KEY))
            self.check("T1 a hero below the end has no key, at once and after 10 s", seen == [0, 0], seen, [0, 0])
            self.to_the_door()
            self.try_door("T1 the door is shut for him", opens=False)
        self.case("T1", below)

        def archmage():
            key, after = self.archmage()
            self.check("T2 the archmage has the key", key == 1, f"{key} after {after} s", "1, the script looks ten times a second")
            time.sleep(5)
            self.check("T2 and only one", self.count(KEY) == 1, self.count(KEY), 1)
            names = [r["name"] for r in self.bag()]
            self.g.still("T2_bag", 3840)
            self.close()
            self.check("T2 the name of the key", KEY_NAME[self.language] in names, [n for n in names if re.search("ключ|key", n, re.I)], KEY_NAME[self.language])
        self.case("T2", archmage)

        def arrival():
            self.move(*ARRIVAL)
            time.sleep(2)
            self.windows()
            self.check("T6 the quest of the spire begins at the arrival, stage 20", any(SPIRE_20[self.language] in x for x in self.notices), self.notices[-2:], SPIRE_20[self.language])
            self.move(64867, 144482, 39342)
            time.sleep(2)
        self.case("T6 arrival", arrival)
        self.case("T3", lambda: self.try_door("T3 the door opens with the key", opens=True))

        def book():
            self.travel(f"player.moveto {number(MEMOIRS)}")
            self.windows()
            self.check("T6 the book, stage 30", any(SPIRE_30[self.language] in x for x in self.notices), self.notices[-2:], SPIRE_30[self.language])
        self.case("T6 book", book)
        self.case("T4", lambda: (self.check("T4 one key before the save", self.count(KEY) == 1, self.count(KEY), 1), self.save("has_key")))

    def keykept(self):
        """T4, the second half: a new start of the game with the save of `key`."""
        self.windows()
        has = self.count(KEY)
        self.check("T4 one key after a new start", has == 1, has, 1)
        time.sleep(10)
        self.check("T4 still one after 10 s", self.count(KEY) == 1, self.count(KEY), 1)
        self.g.console(f"player.removeitem {number(KEY)} 1")
        gone, _ = self.until(lambda: self.count(KEY), 0, 5)
        time.sleep(10)
        self.check("T4 a key that is taken away does not come again", (gone, self.count(KEY)) == (0, 0), (gone, self.count(KEY)), (0, 0))

    def keyold(self):
        """T5, the second half: the archmage of 0.4.6 without a key, loaded in this pack."""
        has = self.count(KEY)
        self.check("T5 the archmage of 0.4.6 has the key after the load", has == 1, has, "1, the save held none")
        time.sleep(10)
        self.check("T5 and only one after 10 s", self.count(KEY) == 1, self.count(KEY), 1)
        self.windows()
        self.case("T5 door", lambda: (self.to_the_door(), self.try_door("T5 the door opens for him", opens=True)))

    # -- R7, mod 2792
    def setting(self, name):
        """A number the old engine counts with, read in the running game."""
        import komp_settings_live as live
        from komp_exe_live import Game
        from komp_exe_refs import Exe
        _, found = live.in_game(Game(self.g.pid), live.Names(Exe(str(live.EXE))), [name])
        return sorted({v for _, v in found.get(name, [])})

    def duel(self, name, seconds=45):
        """How often one fighter strikes and blocks in so many seconds. Returns {action: times}."""
        self.g.place(FIGHTERS[name], 250, hold=False)
        ref = self.g.state["target"]
        self.g.console(f'"{ref}".startcombat player')
        time.sleep(4)
        assert self.g.ask(FIGHT, f"{ref} {seconds}") == "fighting", "the fighter is gone"
        time.sleep(seconds / 2)
        self.g.still(f"R7_{name}", 1920)
        ends = time.time() + seconds
        while (row := self.g.ask(FOUGHT).split("|"))[0] == "fighting" and time.time() < ends:
            time.sleep(1)
        assert row[0] == "over", row
        done = dict(state=row[0], frames=int(row[1]), near=int(row[2]), **{ACTIONS.get(k, k): int(v) for k, v in (x.rsplit("=", 1) for x in row[3:])})
        session.say("R7", name, done)
        self.g.clear()
        return done

    def fight(self):
        """R7 and its neighbours. The same start on 0.4.6 gives the numbers it is compared with, they lie in fight_<version>.json."""
        counted = {}
        self.g.console("player.additem 00000C0C 1")
        self.g.console("player.equipitem 00000C0C")
        time.sleep(2)
        session.say(self.scene.send("draw"))
        self.g.ask("controller():SetIgnoreLookInput(true) return 'look input off'")
        self.g.console("set gamehour to 12")
        self.calm(False)
        for name in FIGHTERS:
            self.case(f"R7 {name}", lambda: counted.update({name: self.duel(name)}))
        self.calm(True)
        rows = {n: dict(blows=sum(v for k, v in d.items() if re.search("attack", k, re.I) and not re.search("follow", k, re.I)), blocks=sum(v for k, v in d.items() if re.search("block", k, re.I)),
                        beside=round(d["near"] / max(1, d["frames"]), 2)) for n, d in counted.items()}
        file = WORK / f"fight_{self.version}.json"
        file.write_text(json.dumps(dict(rows=rows, raw=counted), indent=1), "utf8")
        for name, row in rows.items():
            self.check(f"R7 {name} stood beside the hero and struck", row["blows"] > 0 and row["beside"] > .5, row, "blows in 45 s, beside him for more than half of the time")
        before = WORK / "fight_0.4.6.json"
        if self.before:
            session.say("INFO", "R7 the control is written,", file)
        elif not before.exists():
            self.say("SEE", "R7 no numbers of 0.4.6 to compare with", rows)
        else:
            was = json.loads(before.read_text("utf8"))["rows"]
            both = {n: (was[n]["blows"], rows[n]["blows"], was[n]["blocks"], rows[n]["blocks"]) for n in rows if n in was}
            a, b = (sum(x[i] for x in both.values()) for i in (0, 1))
            self.check("R7 blows follow each other faster than in 0.4.6", b > 1.15 * a, f"{b} blows, {both}", f"more than 1.15 times the {a} of 0.4.6")
            a, b = (sum(x[i] for x in both.values()) for i in (2, 3))
            self.check("R7 blocks are not rarer than in 0.4.6", b >= a, b, f"{a} or more")
        self.case("R7 setting", lambda: self.check("R7 iNumberActorsInCombatPlayer", self.setting("iNumberActorsInCombatPlayer") == [80], self.setting("iNumberActorsInCombatPlayer"), [80]))

        def head():
            self.g.ready_up()
            self.g.place()
            self.g.crouch("off")
            self.g.log("^$")
            text, arrows = [], 0
            while not text and arrows < 6:
                self.g.step(250)
                self.g.shot("head9")
                arrows += 1
                text = [x for x in self.g.last if "headshot" in x and "->" in x]
            self.check("R7 a shot into the head counts double", bool(text), text[-1:] or f"none in {arrows} arrows", "a line «headshot a -> b» of KrinikOblivionCombat")
        self.case("R7 headshot", head)

    # -- the starts
    def old(self):
        """The hero of a player of 0.4.6 for T5 and V3: archmage without a key before a closed door, three towns seen, saved for the start `oldsave`."""
        assert self.before, f"0.4.6 has to be installed for this start, here is {self.version}"
        self.case("T0", self.key_reader)

        def bug():
            has = self.count(KEY)
            self.check("T1 0.4.6, a hero below the end has no key", has == 0, has, 0)
            self.archmage()
            time.sleep(10)
            has = self.count(KEY)
            self.check("T5 0.4.6, the archmage has no key after 10 s, that is the bug", has == 0, has, 0)
            self.save("archmage_lake")              # should anything below break, T5 still has its save
        self.case("T5", bug)

        def door():
            self.to_the_door()
            self.try_door("T5 0.4.6, the door of the spire stays shut", opens=False)
            self.windows()
        self.case("T5 door", door)
        for town, place in TOWNS.items():
            self.case(f"V3 {town}", lambda: (self.to_world(f"V3 {town}", *place), self.windows()))

        def province():
            seen = self.world_map("V3_map_046")
            open_ones = sorted(n for n, may in seen.items() if may)
            self.check("V3 0.4.6, the map has markers to travel to", bool(open_ones), f"{len(open_ones)} of {len(seen)}: " + ", ".join(open_ones)[:900])
            shutil.copyfile(Path(self.g.run) / "V3_map_046.json", WORK / "map_046.json")
        self.case("V3 map", province)
        self.case("save", lambda: self.save("archmage"))

    def olddoor(self):
        """The refusal of the door alone, out of the save of `old`."""
        assert self.before, f"0.4.6 has to be installed for this start, here is {self.version}"
        self.windows()
        has = self.count(KEY)
        self.check("T5 0.4.6, the archmage of the save has no key", has == 0, has, 0)
        self.case("T5 door", lambda: (self.to_the_door(), self.try_door("T5 0.4.6, the door of the spire stays shut", opens=False)))


# name of a start: (its cases, about how many minutes, saves of an earlier start or none, what it needs)
STARTS = {
    "old": ("T5 and V3, first half: stage 100 and no key, the closed door, three towns, the markers of the map, the save", 9, None, "0.4.6 installed, before the pack is changed"),
    "key": ("T1, T2, T3, T6: no key and a shut door, then archmage, the key, the open door, the quest of the spire. Leaves the save for `keykept`", 8, None, "the new pack"),
    "keykept": ("T4: one key after a new start, a key taken away does not come again", 3, "has_key", "the new pack, `key` before it"),
    "keyold": ("T5 second half: the archmage of 0.4.6 gets the key at the load and the door opens", 5, "archmage", "the new pack, `old` has run in 0.4.6"),
    "fight": ("R7: a goblin, a skeleton and a wolf for 45 s each, their blows and blocks are counted. Neighbours: the setting 80, a headshot", 8, None, "any pack, 0.4.6 first: it gives the numbers to compare with"),
    "olddoor": ("T5, the refusal of the door alone, when `old` has its save but not the door", 4, "archmage", "0.4.6 installed"),
}


def inside(step, name):
    folder, receipt = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))
    saves = WORK / "saves" / STARTS[step][2] if STARTS[step][2] else turn.SAVES["full", receipt["language"]]
    stand = None
    try:
        session.start(folder, os.environ["KOMP_LOCK_WHO"], saves, receipt["language"])
        stand = Stand(folder)
        session.say("pack", stand.version, stand.language, receipt["recipeId"][:12])
        getattr(stand, step)()
        session.say("RESULT", step, "FAILED: " + "; ".join(stand.bad) if stand.bad else "ALL PASS", *(("· for the eye:", "; ".join(stand.see)) if stand.see else ()))
    finally:
        if folder.exists():
            session.stop(folder)
    sys.exit(1 if stand.bad else 0)


def start(step, who):
    os.environ["KOMP_LOCK_WHO"], os.environ["KOMP_CALM"] = who, "1"
    turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    receipt = json.loads(turn.RECEIPT.read_text("utf-8-sig"))
    assert receipt["profile"] == "full", "a Full edition has to be installed"
    assert not step.startswith("key") or receipt["version"] != "0.4.6", f"`{step}` wants the new pack, installed is 0.4.6"
    assert not step.startswith("old") or receipt["version"] == "0.4.6", f"`{step}` wants 0.4.6, installed is {receipt['version']}"
    needed = STARTS[step][2]
    assert not needed or (WORK / "saves" / needed).exists(), f"no save {needed}, an earlier start makes it: komp_common047.py list"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    name = step + time.strftime("%H%M%S")
    output = WORK / f"{name}.out"
    code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", step, name]).returncode
    text = output.read_text("utf8", "replace")
    print("\n".join(x for x in text.splitlines() if re.search(r" (PASS|FAIL|SEE|RESULT|INFO) |Error|GONE|gone", x)), "\nexit", code, "·", output, flush=True)
    return code if " RESULT " in text else 2


if __name__ == "__main__":
    command, *rest = sys.argv[1:] or [""]
    if command == "list":
        for name, (cases, minutes, _, needs) in STARTS.items():
            print(f"{name:10} about {minutes} min · {cases}\n{'':10} needs: {needs}")
    elif command == "inside":
        inside(*rest)
    elif command in STARTS and len(rest) == 1:
        sys.exit(start(command, *rest))
    else:
        raise SystemExit(__doc__)
