"""Trials for the open rows of ideas/oblivion/VERDICTS.md that a still cannot answer: a script does its work, a number goes up, the camera turns. One start by the lake.
Cases of testcases/TC_komp_trials180.md. [NOT-TESTED in the game]

  komp_trials.py open <lock name> <run>          inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed: the game opens on the
                                                 hidden desktop and stays open, the hero cannot die, nobody fights or walks, noon, the time stands still
  komp_trials.py step <lock name> <run> <trial>[,<trial>...]   one or more trials in that game, the names stand in TRIALS below
  komp_trials.py close <lock name> <run>         the game ends, the saves are compared

Exit code: 0 done, 1 a red trial, 2 the start or the step has no RESULT.

Nothing is saved. A trial gives the hero what it needs and reads the answer in the memory of the game or in the models of its menus, `komp_forms.py` and the remote.
"""
import json
import math
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
import komp_session as session  # noqa: E402
import komp_tour as tour  # noqa: E402
import turn  # noqa: E402
from komp_forms import Forms  # noqa: E402

WORK, WHO = KUMM / ".work/trials", os.environ.get("KOMP_TRIALS_WHO", "kumm-trials")
turn.WHO = WHO
HERO, SELF, GOLD, STONE = 0x14, 0x7, 0xF, 0x191      # the reference of the hero, his record, a coin, a Welkynd stone
STRENGTH, HEALTH, MARKSMAN = 0, 8, 28
DISABLED = 0x800
CHILLREND = [0x68BFC, 0x68BFD, 0x68BFE, 0x68BFF, 0x68C00]                    # for level 1, 5, 10, 15 and 20
ROBE, SHIELDED = "000748AB", "00049663"                                      # the robe of a conjurer, a steel shield with a lasting shield
GREAVES = {"iron": "0001C6D0", "leather": "00023198", "ebony": "00036354"}
ROBED = {"umbacano": "0002AB4E", "lady_rogbut": "0000BE80", "lucien": "000224ED", "arriana": "000234AA"}
SWORD, BOW = "00000C0C", "00025231"
NEXT_TAB = """
 for _,w in ipairs(FindAllOf("WBP_OriginalMenu_Inventory_C") or {}) do if valid(w) and w:IsVisible() then w:ChangeTab(true) return "next tab" end end return "no page"
"""
# Eleven rows fit on the page without scrolling. Iron, leather and ebony, then the other sets.
ARMOUR = {"one": "0001C6D1 0001C6CE 000352C1 0001C6D2 0002319A 0002319C 0002319B 00023199 0002AD85 00036351 00036356",
          "two": "00036343 0003633F 00036344 0002C0FE 0002C104 0003635B 00036357 0002299C 000229A1 00036349 0003634F",
          # iron, chainmail with its cuirass, greaves and helmet, the yellow heavy one of the arena, the Legion, and two of the palace guard
          "late": "0001C6D1 0001C6CE 0001C6D2 0001C6D3 0001C6D5 0001C6D7 000236EF 00028ADF 00028AE1 0018AE4C 0018AE4E",
          # pictures of our own: the palace guard, its old cuirass, armour and helmet of the Mythic Dawn, Rythe's apron, the black robe, the emperor's robe
          "own": "0018AE4B 0018AE4C 0018AE4D 0018AE4E 00064F75 00033525 00051B47 000C5B4A 00066A33 0000C4D5",
          # three robes of deflection of the row patch_fields: a monk's shirt before, a mantle of its own after
          "robes": "00005519 00005527 0000552C"}
# "Not playable" in Oblivion.esm: they go into the bag and the page never lists them, bug 293. The four of the palace guard, its old cuirass, the black robe, the emperor's robe
UNLISTED = set("0018AE4B 0018AE4C 0018AE4D 0018AE4E 00064F75 00066A33 0000C4D5".split())
BAG = """
 local out={} for _,e in ipairs(inventory():GetInventory()) do local r=e:get() out[#out+1]=("%s|%.3f|%.3f|%s"):format(r.Name:ToString(),r.WeaponDamage,r.Weight,tostring(r.bIsEquiped)) end
 return table.concat(out,";")
"""
SPELLS = """
 local out={} local v=FindFirstOf("VMagicMenuViewModel") if not valid(v) then return "no page" end
 v.Inventory:ForEach(function(_,e) local r=e:get() out[#out+1]=r.Name:ToString().."|"..r.Property end) return table.concat(out,";")
"""
BODY = 'local h=controller():K2_GetPawn() return ("%.1f %.1f %s"):format(h:K2_GetActorRotation().Yaw,controller():GetControlRotation().Yaw,tostring(h.bInCombatStance))'
LOOK = "controller():SetControlRotation({Pitch=-8,Yaw=tonumber(arg),Roll=0}) return arg"
BASE = 'local v=controller():K2_GetPawn().ActorValuesPairingComponent return v:GetIntBaseActorValue(tonumber(arg)).." "..v:GetIntModifiedActorValue(tonumber(arg))'
LIGHTS = """
 local h=controller():K2_GetPawn():K2_GetActorLocation() local out={}
 for _,kind in ipairs({"PointLightComponent","SpotLightComponent"}) do for _,l in ipairs(FindAllOf(kind) or {}) do
  if valid(l) and l:IsVisible() then local p=l:K2_GetComponentLocation() local d=math.sqrt((p.X-h.X)^2+(p.Y-h.Y)^2+(p.Z-h.Z)^2)
   if d<400 then out[#out+1]=("%s radius=%.0f intensity=%.1f away=%.0f"):format(l:GetFullName():match("[^.]+%.[^.]+$"),l.AttenuationRadius,l.Intensity,d) end end
 end end
 return table.concat(out," ; ")
"""
REST = """
 local v=FindFirstOf("VSleepWaitMenuViewModel") if not valid(v) then return "no model" end
 if arg=="functions" then local out={} for _,o in ipairs({v,FindFirstOf("WBP_ModernMenu_SleepWait_C")}) do if valid(o) then local c=o:GetClass()
  while valid(c) and not c:GetFullName():find("ViewModelBase") and not c:GetFullName():find("CommonActivatableWidget") do
   c:ForEachFunction(function(f) out[#out+1]=f:GetFName():ToString() end) c=c:GetSuperStruct() end end end return table.concat(out," ") end
 return ("visible=%s sleep=%s busy=%s hours=%s"):format(tostring(v.bVisible),tostring(v.bIsSleep),tostring(v.bIsWaitingInProgress),tostring(v.TimeToWait))
"""
# Six numbers of regeneration the wheel divides, and the speed of the world.
WHEEL = """
 local s=StaticFindObject("/Script/UE5AltarPairing.Default__VOblivionInitialSettings") local out={}
 for _,n in ipairs({"HealthRegenBase","HealthRegenOutsideCombatMult","FatigueRegenBase","FatigueRegenOutsideCombatMult","NewFormulaMagickaReturnLinearMult","MagickaRegenOutsideCombatMult"}) do
  out[#out+1]=("%.6f"):format(s:GetPropertyValue(n)) end
 return table.concat(out," ").." "..("%.4f"):format(controller():GetWorld().PersistentLevel.WorldSettings.TimeDilation)
"""
# The blow at 0.2 s, the block at the given second or never, the hero is asked in every frame whether he strikes. The clock is the one the mod goes by.
BLOW = """
 local block=tonumber(arg) local pc=controller() local h=pc:K2_GetPawn() local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local name="IA_Game_Combat_Attack" local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/"..name.."."..name) assert(valid(ia) and valid(input),"no input")
 local began,was,done,off=os.clock(),h:IsAttacking(),false,false KompBlow={"0.00 "..tostring(was)} KompBlowEnds=false KompBlowBegan=began
 if not KompBlowHooks then KompBlowHooks=true
  local function note(word) return function() if not KompBlowEnds then KompBlow[#KompBlow+1]=("%.2f %s"):format(os.clock()-KompBlowBegan,word) end end end
  RegisterHook("/Script/Altar.VEnhancedAltarPlayerController:OnAttackRequestReleased",note("released"))
  RegisterHook("/Script/Altar.VPairedPawn:ConsumeMeleeAttackFatigue",note("commit"))
  RegisterHook("/Script/Altar.VPairedPawn:CancelAnimatedAction",note("cancel"))
 end
 local function frame()
  local t=os.clock()-began
  if not valid(h) or t>3 then KompBlowEnds=true return end
  if t>=.2 and t<.26 then input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{}) end
  if block>0 and t>=block and not done then done=true pc:BlockInput_Pressed() KompBlow[#KompBlow+1]=("%.2f block"):format(t) end
  if done and not off and t>=block+.4 then off=true pc:BlockInput_Released() end
  local now=h:IsAttacking() if now~=was then KompBlow[#KompBlow+1]=("%.2f %s"):format(t,tostring(now)) was=now end
  ExecuteInGameThreadAfterFrames(1,frame)
 end
 frame() return "begun"
"""
BLOW_SAID = 'return tostring(KompBlowEnds).."|"..table.concat(KompBlow or {},"|")'
CLOCK = 'local w=controller():GetWorld() return ("%.1f %s"):format(StaticFindObject("/Script/Engine.Default__GameplayStatics"):GetTimeSeconds(w),w:GetFullName():match("[^/.]+$"))'
LOAD_OPEN = 'local m=FindFirstOf("WBP_ModernMenu_SaveLoad_C") return tostring(valid(m) and m:IsVisible())'
SURE = {"ru": "Вы уверены, что хотите загрузить", "en": "Are you sure you want to load"}


class Trials(tour.Tour):
    def __init__(self, folder):
        super().__init__(folder)
        self.forms = Forms(self.g.pid)
        self.ahead = float(self.g.ask("return tostring(controller():GetControlRotation().Yaw)"))

    # what the hero has, what stands in the world
    def count(self, thing):
        return sum(n for f, n in self.forms.holds(self.forms.form(HERO)) if f == thing)

    def placed(self, base, away=150):
        """A thing of the world before the hero. Its number."""
        before = {n for n, _ in self.forms.created()}
        self.g.console(f"player.placeatme {base:08X} 1 {away} 0")
        time.sleep(1.5)
        fresh = [n for n, _ in self.forms.created() if n not in before]
        assert len(fresh) == 1, [hex(n) for n in fresh]
        return fresh[0]

    def number(self, plugin, low):
        return int(self.form((plugin, low)), 16)

    def off(self, ref):
        return bool(self.forms.u32(self.forms.form(ref) + 0xC) & DISABLED)

    def bag(self):
        """{name: (damage, weight, worn)} by the page of the inventory, which the game counts anew when it opens."""
        self.open("Inventory")
        rows = [r.split("|") for r in self.g.ask(BAG).split(";") if r.count("|") == 3]
        self.close()
        return {n: (float(d), float(w), e == "true") for n, d, w, e in rows}

    # the trials
    def stones(self):
        """1895: a Welkynd stone of the mod is taken, is gone, and stands there again on the next day, not before."""
        base = self.number("RespawningVarlaAndWelkyndStones.esp", 0xEDA)
        self.g.console("set gamedayspassed to 900")
        ref, had = self.placed(base), self.count(STONE)
        self.check("stone: it stands there", not self.off(ref), hex(ref))
        self.g.console(f'"{ref:08x}".activate player')
        time.sleep(2)
        self.check("stone: the hero has one more and it is gone", self.count(STONE) == had + 1 and self.off(ref), had, "to", self.count(STONE), "off:", self.off(ref))
        time.sleep(6)
        self.check("stone: on the same day it stays away", self.off(ref))
        self.g.console("set gamedayspassed to 901")
        time.sleep(6)
        self.check("stone: on the next day it is back", not self.off(ref), "rows 1895")

    def bounty(self):
        """5519: three fingers on the tray are 300 coins."""
        tray, finger = (self.number("Basic Bounty System.esp", n) for n in (0xED7, 0xED8))
        self.g.console(f"player.additem {finger:08X} 3")
        time.sleep(1)
        gold, fingers, ref = self.count(GOLD), self.count(finger), self.placed(tray)
        self.g.console(f'"{ref:08x}".activate player')
        time.sleep(2)
        self.check("bounty: 100 coins for a finger", fingers == 3 and self.count(GOLD) == gold + 300 and self.count(finger) == 0,
                   f"fingers {fingers} to {self.count(finger)}, coins {gold} to {self.count(GOLD)}, rows 5519")

    def upgrade(self):
        """567: Chillrend of level 1 grows when the hero reaches the next step. The script looks every nine seconds."""
        level = struct.unpack("<h", self.forms.read(self.forms.form(SELF) + 0x5A, 2))[0]
        self.g.console(f"player.additem {CHILLREND[0]:08X} 1")
        time.sleep(11)
        self.check("upgrade: the same level changes nothing", self.count(CHILLREND[0]) == 1, "the hero's level", level)
        self.g.console(f"player.setlevel {max(level + 1, 12)}")
        time.sleep(22)
        now = struct.unpack("<h", self.forms.read(self.forms.form(SELF) + 0x5A, 2))[0]
        want = CHILLREND[min(now // 5, 4)]
        self.check("upgrade: the sword goes with the hero", self.count(CHILLREND[0]) == 0 and self.count(want) == 1, "level", now, [(hex(c), self.count(c)) for c in CHILLREND], "rows 567")

    def attributes(self):
        """2323: strength 120 stays 120, its base goes to 95, so that the page of the next level can still raise it."""
        self.g.console("player.setav strength 120")
        self.say("SEE", "attributes, at once: base and whole", self.g.ask(BASE, str(STRENGTH)))
        time.sleep(7)
        base, whole = map(int, self.g.ask(BASE, str(STRENGTH)).split())
        self.check("attributes: strength above 100 stays and its base is free", base == 95 and whole == 120, f"base {base}, whole {whole}, rows 2323")

    def damage(self):
        """1846 and 2068: the damage the game itself shows for a bow and a sword, at 50, 100 and 200 of the skill and of strength, and the price of a spell."""
        for thing in (SWORD, BOW):
            self.con(f"player.additem {thing} 1")
        out = {}
        for skill, strength in ((50, 50), (100, 100), (200, 100), (100, 200)):
            self.g.skill("marksman", skill)
            self.g.console(f"player.setav blade {skill}")
            self.g.console(f"player.setav strength {strength}")
            time.sleep(7)
            bag = self.bag()
            out[skill, strength] = {n: d for n, (d, _, _) in bag.items() if d > 0}
            self.say("SEE", f"damage at skill {skill}, strength {strength}, really", self.g.ask(BASE, str(MARKSMAN)), "and", self.g.ask(BASE, str(STRENGTH)), out[skill, strength])
        names = set.intersection(*(set(v) for v in out.values()))
        self.check("damage: a skill of 200 beats 100", names and all(out[200, 100][n] > out[100, 100][n] * 1.05 for n in names), "rows 1846")
        self.check("damage: strength of 200 beats 100", any(out[100, 200][n] > out[100, 100][n] * 1.05 for n in names), "rows 2068")

    def spell_price(self):
        """1846: the magicka of a spell at destruction 50, 100 and 200."""
        seen = {}
        for value in (50, 100, 200):
            self.g.console(f"player.setav destruction {value}")
            time.sleep(1)
            self.open("Magic")
            seen[value] = dict(r.rsplit("|", 1) for r in self.g.ask(SPELLS).split(";") if "|" in r)
            self.close()
        falls = [n for n in seen[50] if n in seen[100] and n in seen[200] and float(seen[50][n]) > float(seen[100][n]) > float(seen[200][n]) > 0]
        self.check("spells: they go on getting cheaper above 100", falls, {n: [seen[v][n] for v in seen] for n in falls[:4]} or {k: list(v.items())[:5] for k, v in seen.items()}, "rows 1846")

    def turning(self):
        """2998: with the weapon put away the camera goes around the hero and he stays, with the weapon drawn he turns with it."""
        self.view(1)
        for drawn in (False, True):
            for _ in range(4):
                if self.g.ask(BODY).endswith(str(drawn).lower()):
                    break
                self.g.press("Combat/IA_Game_Combat_ReadyItem", 2)
                time.sleep(2.5)
            body, eye, stance = self.g.ask(BODY).split()
            self.g.ask(LOOK, str(float(eye) + 130))
            time.sleep(2)
            after = self.g.ask(BODY).split()
            turned = abs((float(after[0]) - float(body) + 180) % 360 - 180)
            self.g.still(f"turn_{'drawn' if drawn else 'away'}", 1920)
            self.check(f"camera: weapon {'drawn, he turns with it' if drawn else 'put away, he stays'}", stance == str(drawn).lower() and (turned > 60 if drawn else turned < 10), f"he turned by {turned:.0f} of 130 degrees, stance {stance}, rows 2998")
        self.view(0)

    def robed(self):
        """Bug 292: people who wear trousers under a robe since Robe Unlocker, and an Imperial with three greaves."""
        for label, base in ROBED.items():
            ref = self.person(base)
            time.sleep(6)
            self.portrait(label, ref, 170, (20, -60, 140), True)
            self.gone(ref)
            self.say("SEE", label, "bug 292")
        for label, greaves in GREAVES.items():
            ref = self.person(tour.IMPERIAL)
            self.con(f'"{ref}".removeallitems', *(f'"{ref}".{what} {form}{" 1" if what == "additem" else ""}' for form in (ROBE, greaves) for what in ("additem", "equipitem")))
            time.sleep(6)
            self.portrait(f"robe_{label}", ref, 170, (20, -60), True)
            self.gone(ref)
            self.say("SEE", f"robe over {label} greaves", "rows 836, bug 292")

    def fronts(self):
        """The faces from before, which had not faded in yet in run tour_1227."""
        for label, (rows, base) in tour.FACES.items():
            ref = self.person(base)
            time.sleep(8)
            self.portrait(f"front_{label}", ref, 55, (8,), False)
            self.gone(ref)
            self.say("SEE", label, "from the front, rows", rows)

    def horse(self):
        """698: Shadowmere, the saddle black and the bridle brown."""
        ref = self.person("00032BF4")
        time.sleep(6)
        self.portrait("shadowmere", ref, 420, (75, 150), True)
        self.gone(ref)
        self.say("SEE", "shadowmere rows 698")

    def shield(self):
        """5851: a lasting shield draws no blue line around him who has it."""
        ref = self.person(tour.IMPERIAL)
        self.con(f'"{ref}".additem {SHIELDED} 1', f'"{ref}".equipitem {SHIELDED}')
        time.sleep(8)
        self.portrait("shielded", ref, 210, (20, 200), True)
        self.gone(ref)
        self.say("SEE", "a person with a lasting shield, no blue line, rows 5851")

    def torch(self):
        """2821: midnight, a torch in the hand."""
        self.con("set gamehour to 0", "player.additem 0002CF9F 1", "player.equipitem 0002CF9F")
        self.view(1)
        time.sleep(4)
        self.say("SEE", "torch, the lights around the hero:", self.g.ask(LIGHTS), "rows 2821")
        self.g.still("torch_0", 3840)
        self.con("player.unequipitem 0002CF9F", "set gamehour to 12")
        self.view(0)

    def traveller(self):
        """3689: a traveller at midnight. He has a torch among his things, the game puts it into his hand."""
        self.con("set gamehour to 0")
        ref = self.person("0000A29D")            # Pinarus Inventius, one of the 75
        time.sleep(12)
        self.portrait("traveller", ref, 210, (25, 200), True)
        self.gone(ref)
        self.con("set gamehour to 12")
        self.say("SEE", "a traveller at midnight, a burning torch in his hand, rows 3689")

    def eyes(self):
        """Bug 294: the eyes of two orcs and a daedroth, from near."""
        for label, base, away, lens, lift in (("orc_lady", "0000BE80", 170, 9, 8), ("orc_lord", "0000BE7F", 170, 9, 8), ("daedroth", "0002B19A", 330, 14, 8)):
            ref = self.person(base)
            time.sleep(8)
            # From 32 units the game makes the person see-through, run old1. So the camera stands back and looks through a long lens.
            hx, hy, hz, _, _, _, fx, fy = (float(v) for v in self.g.ask(tour.POINTS, ref).split())
            face = math.degrees(math.atan2(fy, fx))
            for angle in (0, 25):
                a = math.radians(face + angle)
                self.scene.send("wcam", f"{hx + math.cos(a) * away:.0f} {hy + math.sin(a) * away:.0f} {hz + lift:.0f} {face + angle + 180:.0f} 0")
                self.g.ask("KompPhotoCam.CameraComponent.FieldOfView=tonumber(arg) return arg", str(lens))
                time.sleep(3)
                self.g.still(f"eyes_{label}_{angle}", 3840)
            self.scene.send("wcam", "stop")
            self.gone(ref)
            self.say("SEE", f"eyes of {label}, bug 294")

    def icons(self):
        """Bug 293: the page of the inventory with nothing but armour. The hero gives away everything, so it is the last trial of a game."""
        wanted = os.environ.get("KOMP_ICONS", " ".join(ARMOUR)).split()     # some of the bags alone
        for n, (label, forms) in enumerate((k, v) for k, v in ARMOUR.items() if k in wanted):
            self.g.console("player.removeallitems")
            time.sleep(1)
            left = len(self.bag())
            self.con(*(f"player.additem {f} 1" for f in forms.split()))
            time.sleep(1)
            self.open("Inventory")
            time.sleep(1)
            if n == 0:          # the page opens with the weapons, armour is one tab further, and it keeps the tab of the last visit
                self.g.ask(NEXT_TAB)
            rows = [r for r in self.g.ask(self.rows).splitlines() if r]
            time.sleep(2)           # the pictures are loaded when the page opens
            self.g.still(f"icons_{label}", 3840)
            self.close()
            self.check(f"icons {label}: the page has all its things", len(rows) == left + len(set(forms.split()) - UNLISTED), len(rows), "rows,", left, "could not be given away", [r.split("|")[0] for r in rows])
            self.say("SEE", f"icons {label}, bug 293")

    def cancel(self):
        """1228, bug 300: a blow of the sword ends early when the block is pressed in it. The mod itself refuses for 0.2 s after the key of the blow is let go and for 0.3 s
        after the blow is committed, so the first blow says when that is and the block is tried on both sides of it."""
        self.con(f"player.additem {SWORD} 1", f"player.equipitem {SWORD}")
        for _ in range(4):
            if self.g.ask(BODY).endswith("true"):
                break
            self.g.press("Combat/IA_Game_Combat_ReadyItem", 2)
            time.sleep(2.5)
        def blow(block, word):
            self.g.ask(BLOW, f"{block:.2f}")
            time.sleep(4)
            ends, *seen = self.g.ask(BLOW_SAID).split("|")
            moments = [(float(x.split()[0]), x.split()[1]) for x in seen]

            def first(name, after=0.0):
                return next((t for t, w in moments if w == name and t > after), None)
            start = first("true")
            told = {"released": first("released"), "commit": first("commit"), "block": first("block"), "cancel": first("cancel"), "stop": None if start is None else first("false", start)}
            self.say("SEE", "a blow,", word, seen, "over:", ends)
            return told
        whole = blow(0, "no block")
        self.check("cancel: the blow says when it is let go, committed and over", None not in (whole["released"], whole["commit"], whole["stop"]), whole, "rows 1228")
        free, commit = whole["released"] + .2, whole["commit"]
        tries = {"in the windup": (free + commit) / 2 if commit - free > .06 else None, "just committed": commit + .15, "0.4 s after": commit + .4, "0.7 s after": commit + .7}
        for word, moment in tries.items():
            if moment is None or moment > whole["stop"] - .15:
                self.say("SEE", "no room for a block", word, f"free from {free:.2f}, committed at {commit:.2f}, over at {whole['stop']:.2f}")
                continue
            told = blow(moment, word)
            early = told["stop"] is not None and told["stop"] < whole["stop"] - .1
            if word == "just committed":
                self.check("cancel: the mod refuses " + word, told["cancel"] is None and not early, told, "rows 1228")
            else:
                self.check("cancel: the block ends the blow " + word, told["cancel"] is not None and early, told, "rows 1228")
        self.check("cancel: the last blow without a block is whole again", abs(blow(0, "no block")["stop"] - whole["stop"]) < .15, "rows 1228")

    def worlds(self):
        """Does the clock of the world, by which Attack-Cancelling remembers a stagger, begin anew behind a door? The hero goes into a house and stays there."""
        before = self.g.ask(CLOCK)
        self.travel("coc ImperialDungeon01", seconds=47)
        after = self.g.ask(CLOCK)
        self.check("the clock of the world goes on behind a door", float(after.split()[0]) > float(before.split()[0]), before, "then", after, "rows 1228")

    def wheel(self):
        """1201 and bug 296: the wheel slows the world and the regeneration to a tenth, and a hero who dies with it open gets the numbers of the game back. Ends in a loaded save."""
        def now():
            return [float(x) for x in self.g.ask(WHEEL).split()]

        def same(a, b, part=1):
            return all(abs(x - y * part) <= abs(y) * 1e-3 for x, y in zip(a, b))
        own = now()
        self.check("wheel: closed, the world goes at its own speed", own[-1] == 1 and min(own) > 0, own)
        self.g.ask('controller():QuickMenuInput_Pressed() return "pressed"')
        time.sleep(1.5)
        held = now()
        self.g.still("wheel_open", 1920)
        self.check("wheel: open, a tenth of the speed and of the regeneration", same(held, own, .1), held, "rows 1201")
        self.g.ask('controller():QuickMenuInput_Released() return "let go"')
        time.sleep(1.5)
        self.check("wheel: closed again, all as before", same(now(), own), now())
        self.god(False)
        self.g.ask('controller():QuickMenuInput_Pressed() return "pressed"')
        time.sleep(1)
        self.g.console("player.kill")
        for _ in range(120):            # the fall of the hero takes ten times as long, too
            time.sleep(1)
            if self.g.ask(LOAD_OPEN) == "true":
                break
        else:
            raise RuntimeError("no menu of saves after the death")
        time.sleep(2)
        self.say("NOTE", "wheel, dead:", self.g.ask((HERE / "komp-scene/load_menu_row.lua").read_text("utf8"), "quicksave"))
        time.sleep(2)
        self.scene.send("message", SURE[json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]])
        time.sleep(25)
        self.g.ready()
        time.sleep(5)
        after = now()
        self.check("wheel: he died with it open, the numbers of the game are back", same(after, own), after, "own", own, "bug 296, rows 1201")

    def rest(self):
        """1659, first the page and what it can do."""
        self.g.ask(self.open_action, "Rest")
        time.sleep(2.5)
        self.say("SEE", "the page of waiting:", self.g.ask(REST))
        self.say("SEE", "its functions:", self.g.ask(REST, "functions"))
        self.g.still("rest_0", 1920)


TRIALS = ("stones", "bounty", "upgrade", "attributes", "damage", "spell_price", "turning", "robed", "fronts", "horse", "shield", "torch", "rest", "traveller", "cancel", "eyes", "icons", "worlds", "wheel")


def begin(name):
    """On the hidden desktop. The game stays open."""
    folder, language = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]
    session.start(folder, WHO, turn.SAVES["full", language], language)
    run = Trials(folder)
    run.g.ready()
    run.god(True)
    run.calm(True)
    run.con("set timescale to 0", "set gamehour to 12")
    session.say("RESULT", name, "the game is open")


def inside(name, trials):
    run = Trials(WORK / "runs" / name)
    for trial in trials.split(","):
        assert trial in TRIALS, f"{trial} is none of {TRIALS}"
        run.case(trial, getattr(run, trial))
    session.say("RESULT", name, "FAILED: " + "; ".join(run.bad) if run.bad else "nothing failed")
    return 1 if run.bad else 0


def hidden(who, name, label, *words, join=False):
    os.environ["KOMP_TRIALS_WHO"] = turn.WHO = who
    turn.mine()
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    output = WORK / f"{Path(name).name}_{label}.out"      # a run of another stand comes as a path
    code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), *(("--join", who) if join else ()), str(output), sys.executable, "-B", "-X", "utf8", __file__, *words]).returncode
    said = output.read_text("utf8", "replace")
    print("\n".join(x[:600] for x in said.splitlines() if re.search(r" (PASS|FAIL|SEE|RESULT) |Traceback|Error:|GONE", x)), "\nexit", code, flush=True)
    return code if label == "close" or " RESULT " in said else 2


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    if step == "open":
        assert not session.running(), "a game is open"
        assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
        sys.exit(hidden(rest[0], rest[1], "open", "begin", rest[1]))
    elif step == "step":
        sys.exit(hidden(rest[0], rest[1], rest[2].split(",")[0], "inside", rest[1], rest[2], join=True))
    elif step == "close":
        ended = hidden(rest[0], rest[1], "close", "end", rest[1], join=True)
        tour.sheets(WORK / "runs" / rest[1])
        sys.exit(ended)
    elif step == "begin":
        begin(rest[0])
    elif step == "inside":
        sys.exit(inside(*rest))
    elif step == "end":
        session.stop(WORK / "runs" / rest[0])
    else:
        raise SystemExit(__doc__)
