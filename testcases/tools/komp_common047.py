"""The common run of 0.4.7 in the game, cases R, T, A, N and D of .work/team047/QUEUE.md, in short starts on the hidden desktop. [TESTED: rules only, 2026-12-25, testcases/reports/2026-12-25_komp050_t4.md]

  komp_common047.py list                      the starts, their cases and what each of them needs
  komp_common047.py <start> <lock name>       one start. The caller holds the machine lock under that name, a Full edition is installed, the game is closed
  komp_common047.py inside <start> <run>      the half behind komp_hidden.py, called by the line above

Every case prints PASS or FAIL, what was seen and what is wanted. SEE means a still or a film for the eye. A case that breaks does not stop the next one.
The pack is known by its receipt: on 0.4.6 the same start asks for the numbers of 0.4.6, that is the control of the stand itself.
Things, stages, hour and place are set through the remote. Records of plugins are asked for by plugin and number, their place in the load order changes with the pack.
Results: .work/common047/<run>.out, stills and texts in .work/common047/runs/<run>. Saves for a later start: .work/common047/saves.
Exit code 0 when every case passed, 1 when one failed, 2 when the start did not come to its end.
"""
import csv
import json
import math
import os
from pathlib import Path
import re
import runpy
import shutil
import struct
import subprocess
import sys
import time
import wave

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
 vm:RegisterSendClickedButton(tonumber(arg) or 0) return "answered: "..line
"""
# The door under the crosshair, by the words a player sees. The model of the crosshair keeps the words of the last thing after the hero has looked away, run olddoor145418
# pressed Activate with his back to the door, so the name of the place behind it has to stand on the screen as well.
SEEN = """
 local vm=FindFirstOf("VHUDInfoViewModel") if not valid(vm) then return "no crosshair" end
 local to=vm:GetTargetedDoorDestinationName():ToString()
 if to=="" or actions.widgets(to)=="" then return "nothing" end
 return ("door|%s|%s"):format(vm:GetTargetedItemName():ToString(),to)
"""
LOOK = """
 local pc=controller() local p,y=arg:match("^(%S+) (%S+)$") pc:SetIgnoreLookInput(true)
 pc:SetControlRotation({Pitch=tonumber(p),Yaw=tonumber(y),Roll=0}) return "looks"
"""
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
# R7. Mod 2792: a creature or person, where the record holds the pointer to its style, the style. Read in the open game on 25 December 2026, 14:55: a style is kind 3E, its
# numbers lie from +30 as the plugin has them, a person points to it at +310, a creature at +200.
STYLE_MOD, READER = "Responsive Combat AI.esp", KUMM / ".work/ft_047/tools/pack050/plugin_file.py"
FIGHTERS = {"a wolf": (0x06E912, 0x200, 0x064F45), "a goblin": (0x01FCB1, 0x200, 0x02F243), "a skeleton": (0x02F474, 0x200, 0x02F47D), "a bandit with a bow": (0x03DC47, 0x310, 0x0CA0D7)}
BLADE = 0x03DB2B
# The wayshrines of the three blessings. A shrine's spell costs 19112 magicka and flies at a target, so no command of the console speaks it: player.cast did nothing in run rules150618,
# "<altar>".cast in rules151644, there it did nothing even with the well and the stones, which player.cast can do. The hero has to touch the altar.
# Use the placed references 175E85, 175F14 and 175F0D in Tamriel. In cxt5 a spawned actor at the cave door left the door under the crosshair.
# World position, words on the prompt, then approach offset and pitch. Arkay has a raised rim.
ALTARS = {"00177207": (-102951, 2196, 7181, "Талос", "Talos", 64, 56, -57),
          "00177206": (-172446, -29277, 4228, "Акатош", "Akatosh", 64, 56, -57),
          "00177204": (-183348, 587, 6682, "Арке", "Arkay", 24, 98, -79)}
SHRINE_TARGET = """
 local vm=FindFirstOf("VHUDInfoViewModel") if not valid(vm) then return "" end
 local n=vm:GetTargetedItemName():ToString()
 if n=="" or actions.widgets(n)=="" or actions.widgets(arg)=="" then return "" end
 return n
"""
STONE, SOUND = "00066CC2", KUMM / ".work/voice_lipsync/bin/game_sound.exe"
CLICK = 'FindFirstOf("VInventoryMenuViewModel"):RegisterSendClickOnItemHandler(tonumber(arg)) return "clicked"'
CLOSE_BOOK = 'local m=FindFirstOf("VBookMenuViewModel") if not valid(m) then return "no book" end m:RegisterSendCloseButtonClicked() return "closed"'
# case, thing, its record, the price in the new pack and in 0.4.6. None: only for the neighbours
GOODS = (("R4", "00000B86", "MiddleShirt04", 25, 2), ("R4", "00073909", "SEDementiaLowerPants01", 10, 10), ("R4", "00038026", "JewelryRing6Ebony6Diamond", 260, 260),
         ("R4", "00038013", "JewelryRing3Jade", None, None), ("R4", "0003801F", "JewelryRing4Silver", None, None), ("R4", "0001C6D1", "IronCuirass", None, None), ("R4", "0001E7FF", "LowerRobe01", None, None),
         ("R4", "0001C6D0", "IronGreaves", None, None), ("R4", "0001C6D2", "IronGauntlets", None, None), ("R4", "0001C6CF", "IronBoots", None, None),
         ("R5", "0001F112", "Book2CommonThiefOfVirtue", 20, 10), ("R5", "0000A2B3", "Book4RareGloriesAndLaments", 55, 45), ("R5", "00073A69", "SKLxAlteration4", 25, 25))
THINGS = {"MiddleShirt04": ("Красная льняная рубашка", "Burgundy Linen Shirt"), "SEDementiaLowerPants01": ("Рваные штаны", "Patchwork Pants"),
          "JewelryRing6Ebony6Diamond": ("Эбонитовое кольцо с алмазом", "Ebony Diamond Ring"), "JewelryRing3Jade": ("Нефритовое кольцо", "Jade Ring"), "JewelryRing4Silver": ("Серебряное кольцо", "Silver Ring"),
          "IronCuirass": ("Железная кираса", "Iron Cuirass"), "LowerRobe01": ("Роба монаха", "Monk Robe"), "Book2CommonThiefOfVirtue": ("Похититель целомудрия", "Thief of Virtue"),
          "IronGreaves": ("Железные поножи", "Iron Greaves"), "IronGauntlets": ("Железные перчатки", "Iron Gauntlets"), "IronBoots": ("Железные сапоги", "Iron Boots"),
          "Book4RareGloriesAndLaments": ("Слава и забвение", "Glories and Laments"), "SKLxAlteration4": ("Реальность и заблуждения", "Reality & Other Falsehoods")}
# R8, R9. A copy of Armand at his place in the garden, his answers ask for his record and for that marker within 100 units
ARMAND, GARDEN = "00034870", "000034A9"
# the nearest Armand to that marker, in units of the game. His answer «not yet» 034877 wants him within 100, 0097B2 speaks beyond 256, between the two he is silent
ARMAND_AT = """
 local x,y,best=15025.21*1.42875,-45413.07*1.42875,99999
 for _,a in ipairs(FindAllOf("VPairedPawn") or {}) do if valid(a) and a:GetFullName():find("Armand") then
  local l=a:K2_GetActorLocation() best=math.min(best,math.sqrt((l.X-x)^2+(l.Y-y)^2)/1.42875) end end
 return ("%.1f"):format(best)
"""
JOBS = {"ru": "Особая работа", "en": "special jobs"}
NOT_YET = {"ru": "набраться опыта", "en": "need more experience"}
REFUSE = {"ru": "Не сейчас", "en": "Not right now"}
BOOK = """
 local vm=FindFirstOf("VMapMenuViewModel") if not valid(vm) then return "no journal" end local out={}
 vm.Quests:ForEach(function(_,e) local q=e:get() out[#out+1]=q.Name:ToString().."|"..q.Body:ToString():gsub("[\\r\\n]+"," ") end) return table.concat(out,"\\n")
"""
# Does a window of a quest stand there? The question of POPUP in run.py, but nothing is pressed.
STANDS = """
 for _,p in ipairs(FindAllOf("WBP_ModernMenu_QuestAdded_C") or {}) do
  if valid(p) and p:IsVisible() and valid(p.qadd_button_quit) then return "stands" end end return "no window"
"""
CLOSE_TALK = 'local m=FindFirstOf("VDialogueMenuViewModel") if not valid(m) then return "no talk" end m:RegisterSendClickedCloseIcon() return "closed"'
# R6. The two large fires of RockmilkCave, ActivatorFlameNode8, the game's numbers
FIRES = ((3904, 1565, 7170), (3904, 1525, 7170), (3864, 1565, 7170), (3944, 1565, 7170), (3904, 1605, 7170))
# A1 to A6. The age is the clock of the actor, the field OblivionArrowAge stands at 0.0 for ever, run arrows021819.
# A1 to A6. Arrows that lie, fly or stick, each with its name, its age, its place and who carries it. The one on the bowstring hangs on the hero.
ARROW, BOW = "00017829", "00025231"
LYING = """
 local out={} for _,a in ipairs(FindAllOf("VAmmunition") or {}) do if valid(a) then
  local p,l=a:GetAttachParentActor(),a:K2_GetActorLocation()
  out[#out+1]=("%s|%.1f|%.0f %.0f %.0f|%s"):format(a:GetFName():ToString(),a:GetGameTimeSinceCreation(),l.X,l.Y,l.Z,valid(p) and p:GetFName():ToString() or "-") end end
 return table.concat(out,"\\n")
"""
# So many shots by the player's own Attack: hold, pause, pitch, all in real seconds. The view goes a little to the side with every shot.
SHOOT = """
 local n,hold,pause,pitch=arg:match("^(%S+) (%S+) (%S+) (%S+)$") n,hold,pause,pitch=tonumber(n),tonumber(hold),tonumber(pause),tonumber(pitch)
 local pc=controller() local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem") pc:SetIgnoreLookInput(true)
 local attack=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_Attack.IA_Game_Combat_Attack")
 local yaw,began=pc:GetControlRotation().Yaw,os.clock() KompShots="shooting"
 local function frame()
  local now=os.clock()-began local k=math.floor(now/(hold+pause))
  if k>=n or not valid(pc) then pc:SetControlRotation({Pitch=pitch,Yaw=yaw,Roll=0}) KompShots="over" return end
  pc:SetControlRotation({Pitch=pitch-(k%5)*1.5,Yaw=yaw+((k%9)-4)*2.5,Roll=0})
  if now-k*(hold+pause)<hold then input:InjectInputVectorForAction(attack,{X=1,Y=0,Z=0},{},{}) end
  ExecuteInGameThreadAfterFrames(1,function() local ok,why=pcall(frame) if not ok then KompShots="LUA "..tostring(why) end end)
 end
 frame() return "shooting"
"""
SHOTS = "return tostring(KompShots)"
PACE = 'StaticFindObject("/Script/Engine.Default__GameplayStatics"):SetGlobalTimeDilation(controller(),tonumber(arg)) return "pace "..arg'
# To an arrow by its name, looking down at it from a step beside.
TO_ARROW = """
 for _,a in ipairs(FindAllOf("VAmmunition") or {}) do if valid(a) and a:GetFName():ToString()==arg then
  local pc=controller() local h,l=pc:K2_GetPawn(),a:K2_GetActorLocation()
  local went=h:K2_TeleportTo({X=l.X-70,Y=l.Y,Z=l.Z+110},h:K2_GetActorRotation()) local c=pc.PlayerCameraManager:GetCameraLocation()
  local e=h:K2_GetActorLocation() local x,y,z=l.X-e.X,l.Y-e.Y,l.Z-(e.Z+60)
  pc:SetControlRotation({Pitch=math.deg(math.atan(z,math.sqrt(x*x+y*y))),Yaw=math.deg(math.atan(y,x)),Roll=0}) return tostring(went)
 end end return "gone"
"""
# N1 to N4. The plant of the wood, komp-mods045 has seen it there, in Unreal units
# The root 06BCE7 by Battlehorn Castle, the next one is 283 m away. The one of the start before, -51529 25566, has two others 21 and 24 m beside it: no silence is possible there.
PLANT = (-89504 * run.UNREAL, -92640 * run.UNREAL, 15977 * run.UNREAL)
# metres: where the hero listens, units of Tamriel, level open land 60 units above the ground of Oblivion.esm. Run chime010637 put him 107 units under it, he fell and heard the wind
LISTEN = {100: (-87110, 99217, 16953), 10: (-89626, 93329, 16147), 40: (-91649, 90840, 16399)}
ROOT = {"ru": "Корень Нирна", "en": "Nirnroot"}
CHIME = """
 local o={} for _,a in ipairs(FindAllOf("BP_NirnrootPlant_C") or {}) do local s=valid(a) and a.VAltarAkAudioComponent
  if s and valid(s) then local l=a:K2_GetActorLocation() o[#o+1]=("%s %.1f %.0f %.0f %.0f"):format(tostring(s.bOverrideAttenuationScalingFactor),s.AttenuationScalingFactor,l.X,l.Y,l.Z) end end return table.concat(o,"\\n")
"""
# The hero so many metres from a point, on ground he can stand on, his face to it. arg: x y z metres
FROM = """
 local x,y,z,m=arg:match("^(%S+) (%S+) (%S+) (%S+)$") x,y,z,m=tonumber(x),tonumber(y),tonumber(z),tonumber(m)*100
 local pc=controller() local h=pc:K2_GetPawn()
 for up=0,3000,150 do for turn=0,330,30 do local a=math.rad(turn)
  if h:K2_TeleportTo({X=x+math.cos(a)*m,Y=y+math.sin(a)*m,Z=z+100+up},h:K2_GetActorRotation()) then
   pc:SetIgnoreLookInput(true) pc:SetControlRotation({Pitch=0,Yaw=turn+180,Roll=0}) return turn.." degrees, "..up.." up" end end end
 return "no place"
"""
AWAY_FROM = """
 local x,y,z=arg:match("^(%S+) (%S+) (%S+)$") local l=controller():K2_GetPawn():K2_GetActorLocation()
 return ("%.1f"):format(math.sqrt((l.X-x)^2+(l.Y-y)^2+(l.Z-z)^2)/100)
"""
FACE_PLANT = """
 local pc=controller() local e=pc.PlayerCameraManager:GetCameraLocation() local best,near
 for _,a in ipairs(FindAllOf("BP_NirnrootPlant_C") or {}) do if valid(a) then local l=a:K2_GetActorLocation() local d=(l.X-e.X)^2+(l.Y-e.Y)^2+(l.Z-e.Z)^2 if not near or d<near then best,near=l,d end end end
 if not best then return "no plant" end local x,y,z=best.X-e.X,best.Y-e.Y,best.Z+25-e.Z
 pc:SetControlRotation({Pitch=math.deg(math.atan(z,math.sqrt(x*x+y*y))),Yaw=math.deg(math.atan(y,x)),Roll=0}) return "looks"
"""
# D1, D2. The four distances of the spine of every skeleton near, the line of mods-own
BONES = """
 local o={} local B={"Neck_M","Chest_M","Spine2_M","Spine1_M","Root_M"}
 for _,a in ipairs(FindAllOf("BP_Skeleton_C") or {}) do local m=valid(a) and a.Mesh if m and valid(m) then
  local p,body=m.PhysicsAssetOverride,m.SkinnedAsset if not valid(p) and valid(body) then p=body.PhysicsAsset end local r={}
  for i=1,4 do local s,t=m:GetSocketLocation(FName(B[i])),m:GetSocketLocation(FName(B[i+1])) r[i]=("%.1f"):format(math.sqrt((s.X-t.X)^2+(s.Y-t.Y)^2+(s.Z-t.Z)^2)) end
  local l=a:K2_GetActorLocation()
  o[#o+1]=("%.0f %.0f %.0f|%s|%.2f|%s|%s"):format(l.X,l.Y,l.Z,valid(p) and p:GetFName():ToString() or "none",a:GetActorScale3D().X,tostring(m:IsSimulatingPhysics(FName("Chest_M"))),table.concat(r," "))
 end end return table.concat(o,"\\n")
"""
SOUND_SPINE = (14.7, 13.9, 14.2, 13.4)
# M1 to M9, the flowers of mod 2954. Apple, beef, ginkgo, garlic. Everything is done through the widgets of the page itself.
APPLE, BEEF, GINKGO, GARLIC = 0x03365D, 0x03365F, 0x033678, 0x033677
ALCHEMY, ATTRIBUTES = 19, {"DGAT", "FOAT", "REAT", "DRAT", "ABAT"}
PAGE = """
 local page for _,x in ipairs(FindAllOf("WBP_ModernMenu_AlchemyMenu_C") or {}) do if valid(x) and x:IsVisible() then page=x end end
 if not page then return "no page" end local f=page.Alchemy_Filters if not valid(f) or not valid(f.ListView_Filters) then return "no page" end
 local list=f.ListView_Filters:GetListView() if not valid(list) then return "no page" end
"""
FILTERS = PAGE + """
 if arg=="open" then page:ToggleFilterWidget(true) elseif arg=="shut" then page:ToggleFilterWidget(false)
 elseif arg=="good" or arg=="bad" then f["Switch Effect Tab"](f,arg=="good")
 elseif arg=="all" then page.VAlchemyMenuViewModel:OnMustContainSelectedFiltersClicked() elseif arg=="clear" then page.VAlchemyMenuViewModel:OnClearAllFiltersClicked()
 elseif arg=="is all" then return tostring(page.VAlchemyMenuViewModel:MustContainAllSelectedFilters()) elseif arg=="is open" then return tostring(page.bIsFilterViewOpen) end
 return arg
"""
# The whole list of the page: the mark of the two flowers, harmful or not, the words.
WISHES = PAGE + """
 local out={} f.EffectsList:ForEach(function(_,e) local r=e:get() out[#out+1]=(r.bIsUnknow and 1 or 0).."|"..(r.bIsHostile and 1 or 0).."|"..r.Text:ToString() end) return table.concat(out,"\\n")
"""
# The lines that stand on the screen: left flower, rhomb, right flower as their visibility, 3 seen and 1 gone, the plate of the marked line, the words.
LINES = PAGE + """
 local out={} for _,w in ipairs(FindAllOf("WBP_ModernMenu_FilterEffectEntry_C") or {}) do if valid(w) and w:IsVisible() and valid(w.EffectText) and valid(w.EffectText:GetParent()) then
  local row=w.EffectText:GetParent() local n=row:GetChildrenCount() local function at(i) return n==4 and tostring(row:GetChildAt(i):GetVisibility()) or "-" end
  out[#out+1]=at(0).."|"..tostring(w.Checkmark:GetVisibility()).."|"..at(3).."|"..tostring(w.Hovered_State:GetVisibility()).."|"..w.EffectText.Text:ToString() end end
 return table.concat(out,"\\n")
"""
STEP_TO = PAGE + "local n=tonumber(arg) list:ScrollIndexIntoView(n) list:SetSelectedIndex(n) return 'line '..n"
WISH = PAGE + "page.VAlchemyMenuViewModel:OnEffectFilterClicked(arg) return 'clicked'"
# The words of the four effects that can be brewed out of apple, beef, ginkgo and garlic
FLOWERY = {"REFA": {"ru": "запас", "en": "fatigue"}, "REAT4": {"ru": "скорост", "en": "speed"}, "RSDI": {"ru": "болезн", "en": "disease"}, "DGAT7": {"ru": "удач", "en": "luck"}}
MEMOIRS, ARRIVAL = (SPIRE, 0x00EFBF), (65488, 144544, 38848)       # the book of the main room, the marker whose 500 units begin the quest of the spire
GUILD_DONE = "setstage MG18KingofWorms 100"
KEY_NAME = {"ru": "Ключ от Шпиля Фросткрег", "en": "Frostcrag Spire Key"}
SPIRE_20 = {"ru": "Я у Шпиля Фросткрег", "en": "I've arrived at Frostcrag Spire"}
SPIRE_30 = {"ru": "Внутри башни Фросткрег", "en": "I've discovered a dusty tome"}
# What the bag shows: place, worn, count, price, armour, the name a player reads. The field `form` of a row is not asked: some rows have none, and a name asked of an empty object
# ends the game, pcall does not hear it. Run rules151644, access violation at 0x18.
BAG = """
 local m=FindFirstOf("VInventoryMenuViewModel") if not valid(m) then return "no bag" end local out={}
 for _,e in ipairs(m:GetInventory()) do local r=e:get()
  out[#out+1]=("%d|%d|%d|%.2f|%.2f|%s"):format(r.InventoryIndex,r.bIsEquiped and 1 or 0,r.Count,r.Price,r.ArmorRating,r.Name:ToString()) end
 return table.concat(out,"\\n")
"""


def chime_levels(files, band=None):
    """(the tones of the chime in Hz, {name: level in dB}). files: {metres: wav}. The tones are those that stand out at 10 m against 100 m, the level is the power of these tones alone,
    so wind, water and birds count little."""
    import numpy as np

    def spectrum(file):
        with wave.open(str(file)) as f:
            rate, raw = f.getframerate(), np.frombuffer(f.readframes(f.getnframes()), np.int16).reshape(-1, f.getnchannels()).mean(1) / 32768
        size = 8192
        blocks = np.lib.stride_tricks.sliding_window_view(raw, size)[::size // 2] * np.hanning(size) if len(raw) >= size else np.zeros((1, size))
        return np.fft.rfftfreq(size, 1 / rate), (np.abs(np.fft.rfft(blocks)) ** 2).mean(0) + 1e-9
    seen = {m: spectrum(f) for m, f in files.items()}
    hertz = next(iter(seen.values()))[0]
    if band is None:
        ratio = np.where((hertz > 300) & (hertz < 12000), seen[10][1] / seen[100][1], 0)
        band = sorted(float(hertz[i]) for i in np.argsort(ratio * seen[10][1])[-12:])
    at = [int(round(f / hertz[1])) for f in band]
    return [round(f) for f in band], {m: round(float(10 * np.log10(s[1][at].sum())), 1) for m, s in seen.items()}


def post_key(pid, code):
    """A key as a message to the window, the only one a hidden desktop knows. Unreal hears it, a library that asks for the keyboard itself does not."""
    from komp_hidden_still import user, window
    hwnd = window(pid)
    for message, flags in ((0x100, 1), (0x101, 0xC0000001)):
        user.PostMessageW(hwnd, message, code, flags | user.MapVirtualKeyW(code, 0) << 16)
        time.sleep(.08)


class Stand(run.Run):
    def __init__(self, folder):
        super().__init__(folder)
        receipt = json.loads(turn.RECEIPT.read_text("utf-8-sig"))
        self.version, self.language = receipt["version"], receipt["language"]
        self.before = self.version == "0.4.6"
        self.forms = Forms(self.g.pid)
        self.pilgrim = False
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
        the other with a second between, run old144017. IsFreezing may stay true behind a closed window, so nothing left to press counts as quiet as well.
        Only a window that stood before its words were read is closed: in run guild005848 the entry of stage 25 came between the look and the press and was gone unread."""
        said, last, ends, first = [], time.time(), time.time() + longest, True
        while time.time() - last < quiet:
            if time.time() > ends:
                raise RuntimeError(f"windows without an end: {said[-3:]}")
            answer, held = "nothing", self.g.ask(HELD) == "true"
            if held or first:           # the first look asks for a window in any case: one that came over a talk may stand without holding the world
                stood, first = self.g.ask(STANDS) == "stands", False
                words = [x for x in self.texts() if len(x) > 40]
                answer = self.g.ask(run.POPUP) if stood else "no window"
                if held or answer == "closed":
                    self.notices += words
                if not held and answer == "closed":
                    session.say("INFO", "a window stood and the world went on:", words)
                if held and answer == "no window":
                    answer = self.g.ask(MESSAGE)
            if answer not in ("nothing", "no message", "no window"):
                said.append(answer)
                last = time.time()
            time.sleep(.8)
        if said:
            session.say(len(said), "windows closed:", *dict.fromkeys(said))
        return said

    def bag(self):
        """The rows of the bag as a player sees them, {place, worn, count, price, armour, name}."""
        # A notice of the guild comes up to twenty seconds behind the others and lies over the bag: the list below it is an old one, run key152232.
        for _ in range(4):
            self.windows()
            self.open("Inventory")
            if self.g.ask(run.POPUP) == "no window":
                break
        rows = [x.split("|", 5) for x in self.g.ask(BAG).splitlines() if x.count("|") >= 5]
        return [dict(place=r[0], worn=r[1] == "1", count=int(r[2]), price=float(r[3]), armour=float(r[4]), name=r[5]) for r in rows]

    def move(self, x, y, z, yaw=0):
        """A step inside the loaded world, a place in the numbers of the game. No travel, nothing is loaded."""
        return self.g.ask(run.MOVE, f"{x * run.UNREAL:.0f} {-y * run.UNREAL:.0f} {z * run.UNREAL + 40:.0f} {yaw}") == "true"

    def texts(self):
        """Every text a player sees now."""
        rows = (x.partition("\t")[2].strip() for x in self.scene.send("widgets").splitlines())
        return list(dict.fromkeys(x for x in rows if x))

    def said_after(self, action, seconds=5, until=None):
        """What appears on the screen after an action. until: ends as soon as a new text holds these words. The screen is read at once and all the time: a line in the corner
        stands for some three seconds, and a still in 4K takes as long. A still inside of the action missed the line of the door in run key201645, so the still comes afterwards."""
        known, new = set(self.texts()), []
        action()
        ends = time.time() + seconds
        while time.time() < ends:
            for text in self.texts():
                if text not in known:
                    known.add(text)
                    new.append(text)
            if until and any(re.search(until, x, re.I) for x in new):
                break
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
        # The windows of the guild hold the world, and the script that gives the key waits with it: seven of them, 18 s, run key152232. So the seconds count from the last one.
        time.sleep(1)
        self.windows()
        key, after = self.until(lambda: self.count(KEY), 1, 1 if self.before else 5)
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
        """The view on the door of the spire. After moveto the hero looks at it by himself, so that view comes first, then a turn on the spot, then the same some steps away."""
        for aside in (None, "150 0", "150 90", "150 180", "150 270"):
            if aside:
                self.g.ask(ASIDE, aside)
                time.sleep(.8)
            for view in (None, *(f"{pitch} {yaw}" for pitch in (0, -15) for yaw in range(0, 360, 30))):
                if view:
                    self.g.ask(LOOK, view)
                    time.sleep(.5)
                row = self.g.ask(SEEN)
                if row.startswith("door"):
                    session.say("the crosshair:", row, "· view", view or "of his own", "· aside", aside or "no")
                    return row
        self.g.still("no_door", 1920)
        raise RuntimeError("no door under the crosshair")

    def try_door(self, case, opens):
        """The player's own Activate on the door, what the game answers, and where the hero is afterwards."""
        label = re.sub(r"\W+", "_", case)[:30]
        self.find_door()
        self.g.still(label + "_before", 1920)
        outside = self.g.ask(PLACE).split("|")[0]
        activate = lambda: self.g.press("Actions/IA_Game_Actions_Activate", 3)
        for _ in range(3):              # a window of a quest may take the press, run old144017. A shut door is asked again when nothing was read, it stays shut
            said = self.said_after(activate, 5, "ключ|key")
            self.g.still(label + "_answer", 3840)
            about = [x for x in said if re.search("ключ|key", x, re.I)]
            if about or not self.windows() and opens:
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
        # moveto turns his face to the door. Behind the arrival he stood with his back to it, and the words of the door were still on the screen, run key152232.
        self.case("T3", lambda: (self.to_the_door(), self.try_door("T3 the door opens with the key", opens=True)))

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

    def styles(self):
        """R7, mod 2792 without a fight, his word of 25 December 2026 14:53: the numbers the engine holds for a style are those of the plugin and not those of the game."""
        file = runpy.run_path(str(READER))
        data = turn.GAME / "OblivionRemastered/Content/Dev/ObvData/Data"

        def written(name):
            return {r.form[1]: {k: v for k, v, _ in file["fields"](r.body)}[b"CSTD"] for r in file["walk"]((data / name).read_bytes(), name) if r.tag == b"CSTY"}
        game, mod = written("Oblivion.esm"), written(STYLE_MOD) if (data / STYLE_MOD).exists() else {}
        self.check("R7 the plugin of 2792 is in the pack", bool(mod) != self.before, len(mod), "0 styles" if self.before else "86 styles")
        show = lambda x: dict(block=x[36], attack=x[37], pause=[round(v, 2) for v in struct.unpack_from("<2f", x, 28)], hold=[round(v, 2) for v in struct.unpack_from("<2f", x, 72)])
        for name, (person, at, style) in FIGHTERS.items():
            wanted = game[style] if self.before else mod.get(style, b"")
            holds = self.forms.form(style)
            live = self.forms.read(holds + 0x30, len(wanted) or 124)
            uses = self.forms.u64(self.forms.form(person) + at) == holds
            # only the numbers are compared, the bytes between them carry rubbish of the editor
            self.check(f"R7 {name} fights by the style {style:06X} with the numbers of {'0.4.6' if self.before else 'the plugin'}", uses and bool(wanted) and show(live) == show(wanted), show(live), show(wanted) if wanted else "?",
                       "· in the game without the mod:", show(game[style]))
        blade = self.forms.u64(self.forms.form(BLADE) + 0x310)
        self.check("R7 a bandit with a blade has no style, as before", blade == 0, hex(blade), 0)
        limit = self.setting("iNumberActorsInCombatPlayer")
        self.check("R7 iNumberActorsInCombatPlayer", limit == [80], limit, [80])

    # -- R1 to R5, blessings, clothes, books
    def free(self):
        self.g.console("player.dispelallspells")
        time.sleep(1.2)

    def visit_shrine(self, altar):
        """Travel before sampling any baseline. The short final move puts the hero beside the disk, below the columns. [TESTED: 2026-12-25, rules171958, testcases/reports/2026-12-25_komp050_t4.md]"""
        if not self.pilgrim:
            self.g.console("setstage NDPilgrim 10")
            self.windows()
            self.pilgrim = True
        x, y, z, _, name, dx, dz, pitch = altar
        if not self.to_world(name, x + 112, y, z + 130) or not self.move(x + dx, y, z + dz, 180):
            raise RuntimeError(f"Could not reach {name}")
        time.sleep(2)
        # A successful teleport can land above the floor on a column. Never trust a stale HUD label there.
        px, py, pz = (float(v) / run.UNREAL for v in self.g.ask(run.WHERE).split()[:3])
        if (px - x) ** 2 + (py + y) ** 2 > 100 ** 2 or not 0 < pz - z < 130:
            raise RuntimeError(f"Off the shrine floor at {name}: {px:.0f} {-py:.0f} {pz:.0f}")
        self.g.ask(LOOK, f"{pitch} 180")
        time.sleep(1)
        self.g.still("target_" + name, 1920)

    def pray(self, altar):
        """The target name can outlive the prompt. Never press Activate over an unrelated object."""
        target = self.g.ask(SHRINE_TARGET, "Активировать" if self.language == "ru" else "Activate")
        wanted = altar[3 if self.language == "ru" else 4]
        if not self.check("R shrine target", wanted.lower() in target.lower(), target, wanted):
            raise RuntimeError("The shrine is not under the crosshair")
        self.g.press("Actions/IA_Game_Actions_Activate", 3)
        time.sleep(1.5)
        self.say("SEE", "shrine reply", self.texts()[:24])
        self.windows(quiet=2)

    def blessing(self, case, spell, gains, lasts):
        """A spell on the hero as the shrine casts it. gains: {name: (number of the value, new, old)}, lasts: (new, old) seconds."""
        if spell in ALTARS:
            self.visit_shrine(ALTARS[spell])
        self.free()
        now = 1 if self.before else 0
        was = {n: self.value(v[0]) for n, v in gains.items()}
        self.windows(quiet=1)               # a notice of the last case holds the world, and with it every effect
        if spell in ALTARS:
            self.pray(ALTARS[spell])
        else:
            self.g.console(f"player.cast {spell} player")
        want = {n: v[1 + now] for n, v in gains.items()}
        got, after = self.until(lambda: {n: self.value(v[0]) - was[n] for n, v in gains.items()}, want, 8)
        self.check(f"{case}, how much", got == want, got, want, f"after {after} s")
        rows = [r for r in self.spell(int(spell, 16)) if r[2]]
        self.check(f"{case}, how long, by the engine", {r[2] for r in rows} == {lasts[now]}, rows, f"{lasts[now]} s for every effect that lasts")
        return rows

    def spell(self, form):
        """[(effect, strength, seconds, number of the value)] of a spell as the engine holds it. Read in the open game on 25 December 2026: the row begins at +50 with {effect, next},
        an effect has its letters at +8, strength +C, area +10, seconds +14, range +18, value +1C. The list of active effects of the hero stays empty, run rules151644."""
        node, out = self.forms.form(form) + 0x50, []
        while node and len(out) < 20:
            item, node = self.forms.u64(node), self.forms.u64(node + 8)
            if item:
                code, power, _, seconds, _, value = struct.unpack("<4s4Ii", self.forms.read(item + 8, 24))
                out.append((code.decode("latin1"), power, seconds, value))
        return out

    def wounded(self, much):
        """(health before, health after the wound)."""
        self.god(False)
        full = self.value(8)
        self.g.console(f"player.modav health -{much}")
        left = self.value(8)
        return full, left

    def shrine(self):
        self.blessing("R1 Tiber Septim, Strength", "00177207", {"Strength": (0, 25, 10)}, (1800, 600))
        self.free()
        full, left = self.wounded(max(20, self.value(8) - 20))
        try:
            self.pray(ALTARS["00177207"])
            healed, _ = self.until(lambda: self.value(8) - left, full - left, 8)
        finally:
            self.god(True)
        self.check("R1 the shrine heals at once", full - left >= 15 and healed >= min(full - left, 200) - 3, f"{healed} of {full - left} lost", "all that is lost, a hero of the test save has less than 200")
        power = next((r[1] for r in self.spell(0x177207) if r[0] == "REHE"), None)
        self.check("R1 how much the engine heals with it", power == (200 if self.before else 500), power, 200 if self.before else 500)

    def stone(self):
        """R3 by the real way: the standing stone of the game stands before the hero, he touches it and says yes."""
        self.free()
        was = self.value(28)
        sound = subprocess.Popen([str(SOUND), str(self.g.pid), "14", str(Path(self.g.run) / "R3_stone.wav")])
        self.g.put(STONE)
        self.g.press("Actions/IA_Game_Actions_Activate", 3)
        time.sleep(2)
        self.g.still("R3_stone_question", 1920)
        said = self.g.ask(MESSAGE, "1")
        time.sleep(3)
        gained = self.value(28) - was
        sound.wait(30)
        self.check("R3 the standing stone asks and gives the same", said.startswith("answered") and gained == (0 if self.before else 25), [said, f"Marksman +{gained}"], "a question, Marksman +" + ("0" if self.before else "25"))
        self.say("SEE", "R3 the sound of the stone, R3_stone.wav, and R3_stone_question.webp")

    def bow_and_helmet(self):
        before = self.held()
        self.blessing("R3 the stone of bow and helmet", "0006A8DA", {"Marksman": (28, 25, 0)}, (600, 120))
        new = {k for k, v in self.held().items() if v > before.get(k, 0)}
        self.check("R3 bow and helmet are both there", {0x02627D, 0x026272} <= new, sorted(f"{k:06X}" for k in new), "02627D bow, 026272 helmet")

    def prices(self):
        """R4 and R5: the value in the bag, then what the neighbours still do."""
        now = 1 if self.before else 0
        for _, form, *_ in GOODS:
            self.g.console(f"player.additem {form} 1")
        known = {THINGS[record][self.language == "en"]: record for _, _, record, _, _ in GOODS}
        rows = {known[r["name"]]: r for r in self.bag() if r["name"] in known}
        self.g.still("R4_bag", 3840)
        for case, form, record, new, old in GOODS:
            row, want = rows.get(record), (new, old)[now]
            if want is not None:
                self.check(f"{case} {record}", bool(row) and round(row["price"]) == want, row and row["price"], want, row["name"] if row else f"not in the bag among {len(rows)}")

        def wear(case, records, expected):
            for record in records:
                self.g.ask(CLICK, rows[record]["place"])
                time.sleep(1.8)
            seen = {known[x[5]]: x[1] == "1" for x in (x.split("|", 5) for x in self.g.ask(BAG).splitlines()) if len(x) == 6 and x[5] in known}
            actual = {r: seen.get(r) for r in expected}
            self.check(case, actual == expected, actual, expected)

        # Robe Unlocker frees legs, hands and feet. Both torso items still use bit 04. [TESTED: 2026-12-25, rules171958, testcases/reports/2026-12-25_komp050_t4.md]
        rings = ("JewelryRing6Ebony6Diamond", "JewelryRing3Jade", "JewelryRing4Silver")
        armour = ("IronGreaves", "IronGauntlets", "IronBoots", "IronCuirass")
        self.case("R4 rings", lambda: wear("R4 three rings at once", rings, dict.fromkeys(rings, True)))
        self.case("R4 armour", lambda: wear("R4 before the robe", armour, dict.fromkeys(armour, True)))
        self.case("R4 robe", lambda: wear("R4 only the cuirass comes off", ("LowerRobe01",),
                                        {**dict.fromkeys(armour, True), "IronCuirass": False, "LowerRobe01": True}))
        was = self.value(20)
        self.g.ask(CLICK, rows["SKLxAlteration4"]["place"])
        time.sleep(2.5)
        self.g.still("R5_book", 1920)
        self.g.ask(CLOSE_BOOK)
        time.sleep(1.5)
        self.check("R5 a book that teaches still teaches", self.value(20) == was + 1, f"Alteration {was} -> {self.value(20)}", "one more")
        self.close()

    def fire_spell(self):
        """R6 in the numbers of the engine. The burn itself is the start `fire`: cast by the console this spell of touch burns nobody, run rules151644."""
        rows, want = self.spell(0x0689B2), [("FIDG", 8, 2)] if self.before else [("FIDG", 16, 4)]
        self.check("R6 the spell of the camp fires, strength and seconds", [r[:3] for r in rows] == want, rows, want)

    def rules(self):
        """R1 to R7 of mods-rules in one place, without a journey."""
        self.case("R7", self.styles)
        self.case("R1", self.shrine)
        self.case("R2 Akatosh", lambda: self.blessing("R2 Akatosh, Speed and Magicka", "00177206", {"Speed": (4, 25, 10), "Magicka": (9, 100, 10)}, (1800, 600)))
        self.case("R2 Arkay", lambda: self.blessing("R2 Arkay, Health", "00177204", {"Health": (8, 100, 10)}, (1800, 600)))
        self.case("R3 standing stone", self.bow_and_helmet)
        self.case("R3 doom stone", lambda: self.blessing("R3 the doom stone Jone", "0006B69E", {"Sneak": (31, 30, 30), "Acrobatics": (26, 30, 30), "Athletics": (13, 30, 30)}, (300, 120)))
        self.case("R3 well", lambda: self.blessing("R3 the well, Magicka", "0006A8D8", {"Magicka": (9, 100, 50)}, (1800, 300)))
        self.case("R3 real stone", self.stone)
        self.free()
        self.case("R6", self.fire_spell)
        self.case("R4 R5", self.prices)

    # -- R8 and R9, the sums of the Thieves Guild
    def journal(self, seconds):
        """The entries of the journal that come as windows within so many seconds."""
        at, ends = len(self.notices), time.time() + seconds
        while time.time() < ends and len(self.notices) == at:
            self.windows(quiet=1)
        self.windows()
        return self.notices[at:]

    def book(self):
        """The entries of the quests that run, as the page of the journal holds them. What an answer in a talk writes there comes without a window."""
        self.windows()
        self.open("Map")
        self.turn(run.QUEST)            # the list is filled when its page is turned to: run guild005848 asked it behind the map and got nothing
        rows = self.g.ask(BOOK).splitlines()
        self.close()
        return [x for x in rows if "|" in x]

    def entry(self, case, rows, amount):
        """One entry of the journal with this sum in it, in the language of the edition."""
        good = [x for x in rows if re.search(rf"(?<!\d){amount}(?!\d)", x)]
        self.check(case, bool(good), good or rows, f"an entry with {amount}")
        text = " ".join(rows)
        self.check(f"{case}, its language", bool(rows) and "LOC_" not in text and "MISSING" not in text and bool(re.search("[а-яё]{3}", text, re.I)) == (self.language == "ru"), text[:200], self.language)

    def ask_armand(self):
        """The talk about special jobs. Returns (is his answer «not yet», what he said to it, what came on the screen since before the talk). His greeting is no answer: it stays
        in the model, and in run guild202439 «no not yet at 250» was green by the greeting alone. The line with the sum may come while he still speaks."""
        known, seen = set(self.texts()), []

        def look():
            new = [x for x in self.texts() if x not in known]
            known.update(new)
            seen.extend(new)
        self.each = look                    # his script speaks while the talk is still open, and its line is gone three seconds later, run guild232202
        try:
            rows = self.talk("Armand", JOBS[self.language])
            greeting = self.asked_at.split("\t")[3:4]
            said = " ".join(dict.fromkeys(x.split("\t")[3] for x in rows if len(x.split("\t")) > 3 and x.split("\t")[3:4] != greeting)).strip()
            if any(REFUSE[self.language] in x for x in self.options(rows).values()):
                self.answer(rows, REFUSE[self.language])    # he has offered the work, and a talk with such a question does not end before it is answered
        finally:
            self.each = None
        seen += [x for x in self.said_after(lambda: self.g.ask(CLOSE_TALK), 4) if x not in known]
        self.windows()
        return NOT_YET[self.language] in said, said[-300:], seen

    def guild(self):
        """R8 and R9: a hero who has just joined, then the last sum. The sums go up by the console, everything else is the game's own way."""
        first, last = (50, 1000) if self.before else (250, 5000)

        def begin():
            for line in ("startquest TG01BestThief", "setstage TG01BestThief 90", "startquest TGStolenGoods"):
                self.g.console(line)
            self.windows()
            self.travel(f"player.moveto {GARDEN}")
            self.windows()
            self.g.console(f"player.placeatme {ARMAND} 1 60 0")
            time.sleep(3)
            away = float(self.g.ask(ARMAND_AT))
            self.check("R8 the stand: Armand is where his answers want him", away < 95, f"{away:.0f} units from the marker", "below 95, his record asks for less than 100")
            at = len(self.notices)
            late, said, seen = self.ask_armand()
            self.check("R8 Armand says «not yet» to a hero who has sold nothing", late, said, NOT_YET[self.language])
            rows = self.notices[at:] + self.journal(8)
            self.say("INFO", "R8 stage 20 comes as a window:", rows or "no", "· beside the talk:", [x for x in seen if len(x) > 40 and x not in said])
            self.entry("R8 the journal, stage 20", self.book(), first)
        self.case("R8 begin", begin)

        def below():
            self.g.console(f"ModAmountSoldStolen {first - 1}")
            rows = self.journal(12)                     # the script of the quest looks every 5 s
            self.check(f"R8 nothing happens at {first - 1}", not rows, rows, "no entry in 12 s")
            late, said, seen = self.ask_armand()
            self.check(f"R8 «not yet» at {first - 1}", late, said, NOT_YET[self.language])
            counted = [x for x in seen if re.search(rf"(?<!\d){first - 1}(?!\d)", x)]
            self.check("R9 the game still says how much was sold, with the number", bool(counted), counted or seen, first - 1)
        self.case("R8 below", below)

        def reached():
            self.g.console("ModAmountSoldStolen 1")
            self.entry(f"R8 the journal at {first}, stage 25", self.journal(15), first)
            late, said, _ = self.ask_armand()
            self.check(f"R8 no «not yet» at {first}", not late and bool(said), said, "another answer")
        self.case("R8 reached", reached)

        def top():
            for line in ("stopquest TG02Taxes", "startquest TG11Heist", "setstage TG11Heist 1"):
                self.g.console(line)
            self.windows()
            at = len(self.notices)
            self.g.console("setstage TGStolenGoods 110")
            self.entry("R9 the journal, stage 110", self.notices[at:] + self.journal(8), last)
            self.g.console(f"ModAmountSoldStolen {last - 1 - first}")
            rows = self.journal(12)
            self.check(f"R9 nothing happens at {last - 1}", not rows, rows, "no entry in 12 s")
            self.g.console("ModAmountSoldStolen 1")
            self.entry(f"R9 the journal at {last}, stage 115", self.journal(15), last)
        self.case("R9", top)

    # -- R6, a camp fire
    def fire(self):
        """R6 by the real way: the hero stands in a large fire of RockmilkCave and walks out of it. Then one look at Kvatch."""
        def burn():
            # One burn and out of the fire again: 16 a second for 4 s of the pack take 64, 8 for 2 s of 0.4.6 take 16. The hero of the test save has 73 points and `forceav` gives him no more,
            # run fire015415, so he must not stand in it for a second one.
            self.travel("coc RockmilkCave")
            home = self.g.ask(run.WHERE).split()
            self.g.console("player.resethealth")
            time.sleep(1)
            shield = [self.value(61), self.value(64)]
            self.god(False)
            went, full, now = False, self.value(8), None
            for spot in FIRES:              # the zone that burns begins with a step into it
                went, ends = self.move(*spot), time.time() + 2.5
                while (now := self.value(8)) >= full and time.time() < ends:
                    time.sleep(.1)
                if now < full:
                    break
            outside = f"{home[0]} {home[1]} {float(home[2]) + 60:.0f} 0"
            self.g.ask(run.MOVE, outside)
            rows = [full, now]
            for _ in range(14):
                time.sleep(.5)
                rows.append(self.value(8))
            self.god(True)
            resist = (1 - min(100, max(0, shield[0])) / 100) * (1 - min(100, max(0, shield[1])) / 100)
            lost = (full - rows[-1]) / max(.01, resist)
            low, high = (10, 34) if self.before else (52, 90)
            self.check("R6 the fire of a camp", went and now < full and low <= lost <= high, f"one burn took {lost:.0f}, health {rows}", f"{low} to {high}, a burn of {'8 for 2 s' if self.before else '16 for 4 s'}",
                       f"resistances {shield}")
            self.check("R6 it stops burning outside", rows[-1] > 0 and rows[-1] == rows[-4], rows, "still at the end, and the hero lives")
            self.move(*FIRES[0])            # the picture for the eye, the hero cannot be hurt any more
            time.sleep(1)
            self.g.still("R6_fire", 1920)
            self.g.ask(run.MOVE, outside)
        self.case("R6", burn)

        def kvatch():
            cave = self.g.ask(PLACE).split("|")[0]
            self.travel("coc KvatchMainPlaza")          # a cell with two burning zones. KvatchEntrance is a world: coc goes nowhere with it and says OK
            there = self.g.ask(PLACE).split("|")[0]
            self.g.still("R6_kvatch", 3840)
            if self.check("R6 the hero has left the cave for Kvatch", there != cave, there, "another level than the cave"):
                self.say("SEE", "R6 Kvatch, R6_kvatch.webp")
        self.case("R6 Kvatch", kvatch)

    # -- A1 to A6, arrows
    def lying(self):
        """{name: (age, place, who carries it)} of every arrow but the one on the bowstring."""
        rows = [x.split("|") for x in self.g.ask(LYING).splitlines() if x.count("|") == 3]
        return {r[0]: (float(r[1]), tuple(map(float, r[2].split())), r[3]) for r in rows if "PlayerCharacter" not in r[3]}

    def archer(self):
        self.g.console(f"player.additem {ARROW} 300")
        self.g.ready_up()
        self.god(True)

    def volley(self, n, hold, pause, pitch):
        """Returns how many arrows are new in the world. The quiver tells nothing: with `tgm` the hero shoots and keeps every arrow, ten flew and 300 were left, run arrows021819."""
        had = set(self.lying())
        self.g.ask(SHOOT, f"{n} {hold} {pause} {pitch}")
        ends = time.time() + n * (hold + pause) + 20
        time.sleep(n * (hold + pause))
        while (now := self.g.ask(SHOTS)) == "shooting" and time.time() < ends:
            time.sleep(.5)
        assert now == "over", now
        time.sleep(1.5)
        return len(set(self.lying()) - had)

    def grow(self, names, age, step=1):
        """Until the youngest of these arrows has this age. In real time: the old engine takes them away by a clock of its own, in a world ten times faster nine arrows lay at 626 s of the
        world and 220 s of the machine, run arrows022529."""
        def youngest():
            return min((v[0] for k, v in self.lying().items() if k in names), default=None)
        first = youngest()
        if first is None or first >= age:
            return first
        self.g.ask(PACE, str(step))
        began = time.time()
        time.sleep(3)
        now = youngest()
        fast = now is not None and now - first > 3 * (time.time() - began)
        if not fast:
            self.g.ask(PACE, "1")
        while now is not None and now < age and time.time() - began < age + 60:
            time.sleep(max(.5, min(20, (age - now) / (step if fast else 1) * .8)))
            now = youngest()
        self.g.ask(PACE, "1")
        time.sleep(1)
        session.say("INFO", f"the youngest arrow is {now} s old after {time.time() - began:.0f} s of the machine")
        return now

    def loaded_line(self):
        rows = [x.split("] ", 1)[-1] for x in run.LOG.read_text("utf8", "replace").splitlines() if "Arrows lie:" in x or "Arrows: the settings" in x]
        self.check("A1 the module says what it has written", (len(rows) == 1 and rows[0].count("now 600 s") == 2) != self.before, rows, "nothing in 0.4.6" if self.before else "one line, twice «90 s, now 600 s»")
        numbers = [self.setting("fArrowAgeMax"), self.setting("iArrowMaxRefCount")]
        self.check("A1 the settings of the old engine", numbers == ([[90], [15]] if self.before else [[600], [200]]), numbers, "90 and 15" if self.before else "600 and 200")

    def arrows(self):
        """A1, A2, A3 and picking one up, in a dungeon with a floor and walls near."""
        self.case("A1", self.loaded_line)
        ours = {}

        def shoot():
            self.travel("coc FortAsh01")
            self.archer()
            known = set(self.lying())
            flew = self.volley(5, 2.3, 1.4, -55) + self.volley(5, 2.3, 1.4, 0)
            ours.update({k: v for k, v in self.lying().items() if k not in known})
            self.g.still("A2_arrows", 1920)
            self.check("A2 ten arrows are shot and lie or stick", flew == 10 and len(ours) == 10, f"{flew} shot, {len(ours)} there", 10)
        self.case("A2 shoot", shoot)
        body = {}

        def creature():
            self.g.place("00009ADD")                # a necromancer of the tests with 54 health and no arrows of his own
            foe = self.g.state["target"]
            known = set(self.lying())
            for _ in range(8):
                self.g.step(250)
                self.g.shot("body")
                if "dead=true" in self.g.look():
                    break
            time.sleep(2)
            body.update({k: v for k, v in self.lying().items() if k not in known and v[2] != "-"})
            self.check("A3 arrows stick in the body", "dead=true" in self.g.look() and bool(body), body, f"at least one, {foe} dead")
        self.case("A3", creature)

        def hundred():
            age = self.grow(set(ours) | set(body), 100)         # until the last arrow in the body is that old as well
            still = self.lying()
            left, inside = [k for k in ours if k in still], [k for k in body if k in still]
            self.check("A2 at 100 s", (len(left) == 0) if self.before else (len(left) == len(ours) == 10), f"{len(left)} of {len(ours)}, the youngest {age} s", "none, 90 s is the end" if self.before else "all ten")
            if not self.before:
                self.check("A3 the arrows in the body are there after 90 s", len(inside) == len(body) > 0, f"{len(inside)} of {len(body)}", "all")
        self.case("A2 100 s", hundred)
        if self.before:
            return

        def pick():
            self.grow(set(ours), 300)
            floor = min((k for k in self.lying() if k in ours), key=lambda k: ours[k][1][2])
            had = self.count(ARROW)
            self.g.ask(TO_ARROW, floor)
            time.sleep(1)
            self.g.still("A5_arrow", 1920)
            more = []
            for _ in range(2):                  # the actor stays in the list for a while behind the picking, run arrows022529. What the player knows: the place gives one arrow and not two
                self.g.press("Actions/IA_Game_Actions_Activate", 3)
                time.sleep(1.5)
                more.append(self.count(ARROW) - had)
            ours.pop(floor)
            self.check("A5 an arrow of 300 s goes back into the quiver", more == [1, 1], f"{more} more behind the first and the second press", "[1, 1]")
        self.case("A5", pick)

        def end():
            age = self.grow(set(ours), 500)
            left = [k for k in ours if k in self.lying()]
            self.check("A2 at 500 s", len(left) == len(ours), f"{len(left)} of {len(ours)}, the youngest {age} s", "all that nobody picked up")
            self.grow(set(ours), 625)
            left = [k for k in ours if k in self.lying()]
            self.check("A2 gone after 620 s", not left, len(left), 0)
        self.case("A2 end", end)

    def manyarrows(self):
        """A4 and A6: twenty arrows, then more than 200, then what they cost. The world runs four times faster for the volley: the first arrow must not grow old before the last flies."""
        self.g.console("set gamehour to 12")
        self.archer()
        state = {}
        if not self.before:                 # the price first, no arrow lies yet: they would have to be waited for, eleven minutes
            def none():
                self.g.console("Altar.GraphicsOptions.ShowFPS 0")
                state["without"] = self.frames("A6_without")
            self.case("A6 none", none)

        def twenty():
            known = set(self.lying())
            self.g.ask(PACE, "4")
            flew, first = 0, []
            for timing in ((.35, .2), (.4, .25), (.5, .3), (.7, .4)):         # the fastest hand that looses every arrow
                out = self.volley(4, *timing, -35)
                flew += out
                first = first or [k for k, v in sorted(self.lying().items(), key=lambda x: -x[1][0]) if k not in known][:1]
                if out == 4:
                    break
            assert first and out == 4, f"the bow does not keep pace, {flew} arrows flew"
            for _ in range(4):              # the fast hand loses one or two of a volley, 18 of 20 in run manyarrows of 26 December 2026 03:11
                if flew < 20:
                    flew += self.volley(20 - flew, *timing, -35)
            now = [k for k in self.lying() if k not in known]
            state.update(known=known, first=first[0], flew=flew, timing=timing)
            self.check("A4 twenty arrows and more", flew >= (16 if self.before else 20) and (first[0] in now) != self.before and len(now) == (15 if self.before else flew), f"{flew} flew, {len(now)} lie, the first {'lies' if first[0] in now else 'is gone'}",
                       "15 lie, the first is gone" if self.before else "all lie, the first too")
        self.case("A4", twenty)
        if self.before:
            self.g.ask(PACE, "1")
            return

        def many():
            for _ in range(5):              # in one go, the pauses between two volleys make the first arrow old
                if state["flew"] >= 210:
                    break
                state["flew"] += self.volley(210 - state["flew"], *state["timing"], -35)
            self.g.ask(PACE, "1")
            rows = {k: v for k, v in self.lying().items() if k not in state["known"]}
            oldest = max((v[0] for v in rows.values()), default=0)
            # Owner accepted all 210 staying on 26 December. Check the load for A6, record the first arrow separately.
            self.check("A4 stress scene populated", state["flew"] >= 210 and 200 <= len(rows) <= state["flew"], f"{state['flew']} flew, {len(rows)} lie, the first {'lies' if state['first'] in rows else 'is gone'}, the oldest {oldest:.0f} s",
                       "at least 200 in the scene after 210 shots, no more than were fired")
            self.g.still("A4_200_arrows", 3840)
        self.case("A4 210", many)

        def price():
            session.say(self.scene.send("stow"))
            lying = len([k for k in self.lying() if k not in state["known"]])
            with_them = self.frames("A6_with")
            self.check("A6 the comparison is one of many arrows with none", lying > 150 and "without" in state, [lying, state.get("without")], "about 200, and the numbers of before")
            self.say("SEE", "A6 the price of the arrows, ms a frame, median and worst", f"with {with_them}, without {state.get('without')}", "the video card is not counted on the hidden desktop" if os.environ.get("KOMP_HIDDEN") else "the game in front")
        self.case("A6", price)

    def frames(self, label):
        """[median, worst of 100] of the time between two frames and of the work of the processor, after thirty seconds of standing, house rule 7."""
        from komp_live import PRESENTMON
        self.g.console("r.VSync 0")
        self.g.console("t.MaxFPS 0")
        time.sleep(30)
        file = Path(self.g.run) / f"{label}.csv"
        subprocess.run([str(PRESENTMON), "--process_id", str(self.g.pid), "--output_file", str(file), "--no_console_stats", "--session_name", "KOMP_COMMON", "--terminate_on_proc_exit", "--timed", "15",
                        "--terminate_after_timed"], check=True, creationflags=subprocess.CREATE_NO_WINDOW)
        rows, out = list(csv.DictReader(file.open(encoding="utf-8-sig")))[1:], {}
        for key in ("MsBetweenPresents", "MsCPUBusy", "MsGPUBusy"):
            a = sorted(float(r[key]) for r in rows if r.get(key, "NA") != "NA")
            if a:
                out[key] = [round(a[len(a) // 2], 2), round(a[int(.99 * len(a))], 2)]
        return out

    # -- N1 to N4, the chime of the Nirnroot
    def listen(self, label, seconds=5):
        file = Path(self.g.run) / f"{label}.wav"
        file.unlink(missing_ok=True)    # the recorder leaves a file that is there as it is: run e2 of 27 December 2026 judged the sound of six minutes before
        subprocess.run([str(SOUND), str(self.g.pid), str(seconds), str(file)], check=False, creationflags=subprocess.CREATE_NO_WINDOW)
        assert file.exists(), f"nothing was recorded, {label}"
        return file

    def hush(self):
        """Music and voices off for this start, day."""
        for name in ("Music", "Dialogue", "Footsteps", "Interface"):
            self.g.console(f"Altar.Audio.{name}Volume 0")
        self.g.console("set gamehour to 12")
        self.g.console("set timescale to 0")

    def factors(self, case):
        rows = [x.split() for x in self.g.ask(CHIME).splitlines() if x]
        want = ["false", "1.0"] if self.before else ["true", "4.0"]
        self.check(f"{case} the reach of every plant", bool(rows) and all(r[:2] == want for r in rows), [r[:2] for r in rows], want)
        return [tuple(map(float, r[2:])) for r in rows]

    def chime(self):
        """N1 to N3 and the save for N4: the plant from 10, 40 and 100 m, then it is picked."""
        plants = []

        def reach():
            self.travel("player.positionworld {} {} {} 0 Tamriel".format(*LISTEN[10]))
            self.hush()
            plants.extend(self.factors("N1"))
        self.case("N1", reach)

        def far():
            plant = min(plants, key=lambda a: sum((x - y) ** 2 for x, y in zip(a, PLANT))) if plants else PLANT
            files = {}
            for metres, (x, y, z) in LISTEN.items():
                self.move(x, y, z, round(math.degrees(math.atan2(plant[1] + y * run.UNREAL, plant[0] - x * run.UNREAL))))
                time.sleep(4)
                away = float(self.g.ask(AWAY_FROM, " ".join(map(str, plant))))
                self.check(f"N2 the stand: the hero stands {metres} m from the plant", abs(away - metres) <= 1 + metres * .05, away, metres)
                files[metres] = self.listen(f"N2_{metres}m"), away
                if metres == 10:
                    self.save("chime")
            band, levels = chime_levels({m: f for m, (f, _) in files.items()})
            (WORK / f"chime_{self.version}.json").write_text(json.dumps(dict(band=band, levels=levels, away={m: a for m, (_, a) in files.items()})), "utf8")
            over = {m: round(levels[m] - levels[100], 1) for m in (10, 40)}
            self.check("N2 the stand hears the chime at 10 m", over[10] >= 10, f"{over[10]} dB over the silence at 100 m, tones {band} Hz", "10 dB or more")
            self.check("N2 at 40 m", (over[40] < 4) if self.before else (4 <= over[40] < over[10]), f"{over[40]} dB, at 10 m {over[10]}", "less than 4, silence" if self.before else "4 or more, quieter than at 10 m")
        self.case("N2", far)

        def pick():
            plant = min(plants, key=lambda a: sum((x - y) ** 2 for x, y in zip(a, PLANT)))
            before = self.held()

            def gained():
                return {f"{k:06X}": v - before.get(k, 0) for k, v in self.held().items() if v > before.get(k, 0)}
            for metres in ("1.2", "0.9", "1.6"):
                self.g.ask(FROM, " ".join(map(str, (*plant, metres))))
                time.sleep(1.5)
                self.g.ask(FACE_PLANT)
                offered, _ = self.until(lambda: any(ROOT[self.language] in x for x in self.texts()), True, 5)       # the crosshair needs a moment, a press before it goes nowhere
                self.g.press("Actions/IA_Game_Actions_Activate", 3)
                self.until(lambda: bool(gained()), True, 6)
                new = gained()
                session.say("INFO", f"from {metres} m the name of the root stands on the screen: {offered}, new in the bag: {new or 'nothing'}")
                if new:
                    break
            self.g.still("N3_plant", 1920)
            kept = json.loads((WORK / f"chime_{self.version}.json").read_text("utf8"))
            _, levels = chime_levels({0: self.listen("N3_after")}, kept["band"])
            over = round(levels[0] - kept["levels"]["100"], 1)
            self.check("N3 the root is in the bag and the chime is over", bool(new) and over < 4, [new, f"{over} dB"], "a new thing, less than 4 dB over the silence")
        self.case("N3", pick)

    def chimekept(self):
        """N4: the save beside the plant in a new start."""
        self.hush()
        time.sleep(5)
        self.factors("N4")

        def one():
            kept = json.loads((WORK / f"chime_{self.version}.json").read_text("utf8"))
            _, levels = chime_levels({0: self.listen("N4_loaded")}, kept["band"])
            off = round(levels[0] - kept["levels"]["10"], 1)
            self.check("N4 one chime and not two", abs(off) <= 3, f"{off} dB against the first time at 10 m", "3 dB at most, two would be 3 to 6 louder")
        self.case("N4", one)
        self.g.console("set gamehour to 0")
        time.sleep(4)
        self.g.still("N4_glow", 3840)
        self.say("SEE", "N4 the glow of 5229 at night, N4_glow.webp")

    # -- M1 to M9, the flowers in the filters of alchemy
    def herbs(self):
        """{number for the console: [its effects in their order]} of every herb of the load order, the last record wins."""
        file, data, out = runpy.run_path(str(READER)), turn.GAME / "OblivionRemastered/Content/Dev/ObvData/Data", {}
        order = [x.strip() for x in (data / "Plugins.txt").read_text("utf8", "replace").splitlines() if x.strip()]
        places = {n.lower(): i for i, n in enumerate(order)}
        for name in order:
            for r in file["walk"]((data / name).read_bytes(), name):
                if r.tag == b"INGR" and r.form[0] in places:
                    rows = [v for t, v, _ in file["fields"](r.body) if t == b"EFIT"]
                    out[places[r.form[0]] << 24 | r.form[1]] = [v[:4].decode("latin1") + (str(struct.unpack_from("<i", v, 20)[0]) if v[:4].decode("latin1") in ATTRIBUTES else "") for v in rows]
        return out

    def brewable(self, bag, skill):
        """(all known effects of these herbs, those that can be brewed now). Four steps of knowledge at 25, 50 and 75, a master needs one herb for its first effect."""
        known = {h: self.all_herbs[h][:1 + (skill >= 25) + (skill >= 50) + (skill >= 75)] for h in bag}
        every = {e for row in known.values() for e in row}
        return every, {e for e in every if sum(e in row for row in known.values()) >= 2 or skill >= 99 and any(row[0] == e for row in known.values())}

    def alchemist(self, skill, bag):
        """A hero with this skill, these herbs {number: how many} and no other, one mortar, the window open and the filters open."""
        import komp_brew201 as brew
        for form in [k for k, n in self.held().items() if n > 0 and (k in self.all_herbs or f"{k:08X}" in brew.TOOLS)]:
            self.g.console(f"player.removeitem {form:08X} 999")
        for form, n in bag.items():
            self.g.console(f"player.additem {form:08X} {n}")
        self.g.console(f"player.additem {brew.MORTAR} 1")
        self.g.console(f"player.setav alchemy {skill}")
        now, _ = self.until(lambda: self.value(ALCHEMY), skill, 5)
        assert now == skill, f"Alchemy is {now} and not {skill}"
        self.workbench()

    def workbench(self):
        import komp_brew201 as brew
        self.g.console("player.equipitem " + brew.MORTAR)
        time.sleep(3)
        said = self.g.ask(FILTERS, "open")
        assert said == "open", f"the window of alchemy: {said}"
        time.sleep(1.2)

    def leave_bench(self):
        import komp_brew201 as brew
        self.g.ask(FILTERS, "shut")
        time.sleep(.6)
        self.g.ask(brew.LEAVE)
        time.sleep(2)

    def wishes(self):
        return [(m == "1", h == "1", text) for m, h, text in (x.split("|", 2) for x in self.g.ask(WISHES).splitlines() if x.count("|") >= 2)]

    def lines(self):
        """[(left flower, right flower, rhomb, plate, words)] on the screen, True for seen."""
        rows = [x.split("|", 4) for x in self.g.ask(LINES).splitlines() if x.count("|") >= 4]
        return [(r[0] == "3", r[2] == "3", r[1] not in ("1", "2"), r[3] not in ("1", "2"), r[4]) for r in rows]

    def flowers_at(self, case, bag, skill):
        """The list against the records: how many effects, how many flowers, and at which of the four."""
        every, marked = self.brewable(bag, skill)
        if self.before:
            marked = set()
        rows = self.wishes()
        got = [text for mark, _, text in rows if mark]
        self.check(f"{case}: effects and flowers by the herbs and the skill", (len(rows), len(got)) == (len(every), len(marked)), f"{len(rows)} effects, {len(got)} with flowers: {got[:8]}", f"{len(every)} effects, {len(marked)} with flowers")
        for effect, words in FLOWERY.items():
            if effect in every and len(bag) <= 4:
                mine = [mark for mark, _, text in rows if words[self.language] in text.lower() and (effect != "REAT4" or not re.search("повыш|fortify", text, re.I))]
                self.check(f"{case}: {words[self.language]}", mine == [effect in marked], mine, [effect in marked])
        return rows

    def same_lines(self, case, rows):
        """Every line on the screen shows the mark of its effect, both flowers or none."""
        marks, seen = {text: mark for mark, _, text in rows}, self.lines()
        wrong = [x for x in seen if (x[0], x[1]) != (marks.get(x[4]),) * 2]
        self.check(f"{case}: the lines show it", bool(seen) and not wrong, wrong or f"{len(seen)} lines right", "both flowers or none, as the list says")
        return seen

    def m7(self):
        """[TESTED: 2026-12-26 · Full RU, m7124755, testcases/reports/2026-12-26_komp050_t12.md]"""
        if not hasattr(self, "all_herbs"):
            self.all_herbs = self.herbs()

        def brewed():
            import komp_brew201 as brew
            bag = {APPLE: 1, BEEF: 1, GINKGO: 2, GARLIC: 3}
            self.alchemist(5, bag)
            self.flowers_at("M7 before the brew", bag, 5)
            self.g.ask(FILTERS, "shut")
            selected = set()
            for place in ("0", "1"):
                self.g.ask(brew.PLACE, place)
                time.sleep(1.2)
                at = [x.split()[0] for x in self.g.ask(brew.LIST).split(";") if x and x.split()[1] == "1"]
                # flowers032003: the list keeps both singletons until Create.
                at = [x for x in at if x not in selected]
                assert len(at) == 2 - len(selected), f"unexpected singleton indices {at}, selected {selected}"
                selected.add(at[0])
                self.g.ask(brew.TAKE, at[0])
                time.sleep(1.2)
            preview = self.g.ask(brew.READ)
            assert preview.startswith("effect|"), f"no potion effect: {preview}"
            name = f"Flower{int(time.time())}"
            self.g.ask(brew.CREATE, name)
            time.sleep(1.5)
            self.g.ask(FILTERS, "open")
            time.sleep(1)
            left = {GINKGO: 2, GARLIC: 3}
            held = self.held()
            counts = {h: held[h] for h in bag if held.get(h, 0) > 0}
            self.check("M7 only apple and beef are used up", counts == left, counts, left)
            self.same_lines("M7 after the brew", self.flowers_at("M7 after the brew", left, 5))
            # The repair view can still cover the bag after the alchemy window exits (m7124012).
            self.g.ask(FILTERS, "shut")
            time.sleep(.6)
            brew.Brew.leave(self)
            bottles = brew.Brew.bottles(self, name)
            self.check("M7 new potion in the bag", isinstance(bottles, int) and bottles > 0, (name, bottles), "at least one")
        self.case("M7", brewed)

    def flowers(self):
        """M1 to M7 and M9, M8 in the English Full. Mouse and gamepad themselves are for the hand, here the list is walked by its own selection."""
        self.all_herbs = self.herbs()
        four = dict.fromkeys((APPLE, BEEF, GINKGO, GARLIC), 1)
        self.fresh(".")

        def novice():
            self.alchemist(5, four)
            rows = self.flowers_at("M1 Alchemy 5", four, 5)
            self.g.still("M1_novice", 3840)
            self.same_lines("M1 Alchemy 5", rows)
            for n in range(len(rows)):              # M4
                self.g.ask(STEP_TO, str(n))
                time.sleep(.4)
                seen = self.same_lines(f"M4 the selection on line {n + 1}", rows)
                self.check(f"M4 one plate, line {n + 1}", sum(x[3] for x in seen) == 1, [x[4] for x in seen if x[3]], "one line")
            self.g.still("M4_plate", 3840)
        self.case("M1", novice)

        def chosen():
            rows = self.wishes()
            for mark in (True, False):
                name = next((text for m, _, text in rows if m == mark), rows[0][2])
                self.g.ask(WISH, name)
                time.sleep(1)
                line = [x for x in self.lines() if x[4] == name]
                self.check(f"M5 a chosen filter {'with' if mark else 'without'} flowers", line == [(mark and not self.before,) * 2 + (True, line[0][3], name)] if line else False, line, "rhomb and name, flowers as before")
                self.g.still(f"M5_{'flower' if mark else 'plain'}", 3840)
                herbs = len(self.g.ask(__import__("komp_brew201").LIST).split(";"))
                # the list of the model stays whole, the page leaves lines out: two of four stood on the still, run flowers of 26 December 2026 03:22
                self.say("SEE", f"M5 the herbs on the page are those of «{name}», the model holds {herbs}, M5_{'flower' if mark else 'plain'}.webp")
                was = self.g.ask(FILTERS, "is all")
                self.g.ask(FILTERS, "all")
                time.sleep(.5)
                self.check("M9 the button «all chosen effects» turns", self.g.ask(FILTERS, "is all") != was, [was, self.g.ask(FILTERS, "is all")], "the other way")
                self.g.ask(FILTERS, "all")
                self.g.ask(FILTERS, "clear")
                time.sleep(.6)
        self.case("M5", chosen)
        self.case("M1 leave", self.leave_bench)

        self.m7()
        for skill in (98, 99):
            self.case(f"M2 {skill}", lambda: (self.alchemist(skill, four), self.both_tabs(f"M2 Alchemy {skill}", four, skill), self.leave_bench()))

        def ring():
            self.alchemist(90, four)
            self.leave_bench()
            thing = number(("oblivion.esm", 0x092ABB))
            self.g.console(f"player.additem {thing} 1")
            self.g.console(f"player.equipitem {thing}")
            living, _ = self.until(lambda: self.value(ALCHEMY), 100, 8)
            self.workbench()
            self.both_tabs(f"M3 Alchemy 90 with a ring, {living} living", four, living)
            self.leave_bench()
            self.g.console(f"player.unequipitem {thing}")
            self.g.console(f"player.removeitem {thing} 1")
        self.case("M3", ring)

        def many():
            bag = dict(four)
            for form in sorted(self.all_herbs):
                if len(bag) < 24 and form >> 24 == 0 and form not in bag:
                    bag[form] = 1
            self.alchemist(76, bag)
            here = {k: 1 for k in bag if self.count(f"{k:08X}")}
            rows = self.flowers_at(f"M6 {len(here)} kinds of herbs", here, 76)
            end = len([1 for _, bad, _ in rows if not bad]) - 1
            for n in (0, end // 2, end, end // 3, 0):
                self.g.ask(STEP_TO, str(n))
                time.sleep(.6)
                self.same_lines(f"M6 scrolled to line {n + 1}", rows)
            longest = max((x for x in rows if not x[1]), key=lambda x: (x[0], len(x[2])))[2]
            self.g.ask(STEP_TO, str(sorted(x[2] for x in rows if not x[1]).index(longest)))
            time.sleep(.6)
            self.g.still("M8_longest", 3840)
            self.say("SEE", "M6 M8", f"the longest name with flowers, «{longest}», M8_longest.webp")
        self.case("M6", many)

        def back():
            post_key(self.g.pid, 0x1B)
            time.sleep(1.2)
            self.check("M9 Esc closes the filters and not the page", self.g.ask(FILTERS, "is open") == "false", self.g.ask(FILTERS, "is open"), "false, the page stands")
            self.leave_bench()
            errors = [x for x in self.fresh("rror|ccessed None") if "KompScene" not in x]
            self.check("M9 no new error in the log", not errors, errors[:4], "none")
        self.case("M9", back)

    def both_tabs(self, case, bag, skill):
        rows = self.flowers_at(case, bag, skill)
        for tab, bad in (("good", False), ("bad", True)):
            self.g.ask(FILTERS, tab)
            time.sleep(.8)
            self.g.still(re.sub(r"\W+", "_", case)[:24] + tab, 3840)
            self.same_lines(f"{case}, tab {tab}", rows)

    # -- D1 and D2, dead skeletons, a reading alone
    def spines(self, case):
        rows = [x.split("|") for x in self.g.ask(BONES).splitlines() if x.count("|") == 4]
        for place, asset, scale, moves, spine in rows:
            parts = [float(v) / max(.01, float(scale)) for v in spine.split()]
            worst = max(a / b for a, b in zip(parts, SOUND_SPINE))
            session.say("INFO", case, f"at {place}, {asset}, scale {scale}, simulated {moves}, spine {spine}", "· RUBBER, the longest is" if worst > 1.5 else "· sound, the longest is", f"{worst:.2f} times the sound one")
        self.say("SEE" if rows else "FAIL", f"{case} {len(rows)} skeletons read")

    def bones(self):
        """D1, D2: what the bodies of dead skeletons are made of, two journeys, nothing is changed."""
        def cave():
            self.travel("coc FelgageldtCave")
            self.move(-1511 + 90, 1483, 687, 180)
            time.sleep(3)
            self.g.still("D1_skeleton", 3840)
            self.spines("D1")
        self.case("D1", cave)

        def lake():
            self.to_world("D2", 25946, 33948, 150)
            time.sleep(3)
            self.g.still("D2_skeleton", 3840)
            self.spines("D2")
        self.case("D2", lake)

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
    "rules": ("R1 to R5, R7 and the numbers of R6: shrines, stones and the well cast on the hero, the real standing stone, prices, rings, robe, a book that teaches, the styles of combat in memory", 8, None, "any pack, 0.4.6 gives the control"),
    "guild": ("R8, R9: Armand and the journal at the first and the last sum of the fences, in the language of the edition", 7, None, "any pack, once in Full RU and once in Full EN"),
    "fire": ("R6 by the real way: eight seconds in a camp fire of RockmilkCave, a still of Kvatch", 6, None, "any pack"),
    "arrows": ("A1, A2, A3, A5: ten arrows in floor and wall and some in a body, at 100, 300, 500 and 620 s of their age", 16, None, "any pack. In real time, the old engine takes the arrows away"),
    "manyarrows": ("A4, A6: twenty arrows, then 210, the time of a frame with 200 and with none", 9, None, "any pack, 0.4.6 ends behind the twenty"),
    "chime": ("N1, N2, N3: the reach in the two blueprints, the chime at 10, 40 and 100 m by its own tones, the plant is picked", 6, None, "any pack"),
    "chimekept": ("N4: the save beside the plant in a new start, one chime, the glow at night", 4, "chime", "`chime` before it in the same pack"),
    "m7": ("M7 only: brew apple and beef, check the filters and the bottle", 3, None, "a pack with the row alchemy_marks"),
    "flowers": ("M1 to M7 and M9: the flowers of mod 2954 at Alchemy 5, 98, 99, 90 with a ring, with 24 herbs and after a brew. M8 is the same start in Full EN", 8, None, "a pack with the row alchemy_marks"),
    "bones": ("D1, D2: the spines of dead skeletons, a reading alone, the first to leave out", 5, None, "any pack"),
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
        if step == "m7":
            from komp_menu_film import RESIZE, SIZE, Tape
            stand.g.ask(RESIZE, SIZE)
            time.sleep(4)
            with Tape(stand.g.pid, folder / "brew.mp4"):
                stand.m7()
            stand.g.ask(RESIZE, "3840x2160")
        else:
            getattr(stand, step)()
        session.say("RESULT", step, "FAILED: " + "; ".join(stand.bad) if stand.bad else "ALL PASS", *(("· for the eye:", "; ".join(stand.see)) if stand.see else ()))
    finally:
        if folder.exists():
            session.stop(folder)
    sys.exit(1 if stand.bad else 0)


def start(step, who):
    if (WORK / "stop").exists():        # whoever has to leave lays this file down: the start that runs comes to its end, none begins behind it, and the queue stops at the 2
        print("stopped by .work/common047/stop, no game was started")
        return 2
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
    print("\n".join(x for x in text.splitlines() if re.search(r"(?:^| )(PASS|FAIL|SEE|RESULT|INFO) |Error|GONE|gone", x)), "\nexit", code, "·", output, flush=True)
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
