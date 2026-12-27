"""Closed towns and coaches for 0.5.0, the row `travel` of the composer, Nexus 259 with 1496: cases V1 to V11 of .work/team047/QUEUE.md.
[TESTED: 2026-12-26 · north, returns, castle and contacts on Full RU, testcases/reports/2026-12-26_komp050_t12.md. Boat activation unverified.]

  komp_travel047.py <start>[,<start>...] <lock name>        the caller holds the lock, a Full edition with `travel` is installed, the game is closed. One start on the hidden desktop for
                                                            each, five to seven minutes. `all` is every start but `seen`
  komp_travel047.py seen <lock name> [<folder of saves>]    V3, the save of a player: made in 0.4.6 by a hero who has been in three towns. Without a folder .work/common047/saves/archmage,
                                                            Full RU, which the start `old` of komp_common047.py leaves there. visits() below makes another one
  komp_travel047.py check [<BetterCyrodiilTravel.esp>]      no game: the prices of this file against the scripts of the plugin, the names of the 44 markers

  first    V1 a town nobody visited is on the map and closed, a click leads nowhere · V2 a stable in Tamriel, then Chorrol and the Market District entered through their gates, open by a visit,
           the hero goes away and is saved · V10 Cloud Ruler Temple
  kept     V2 the second half, a new start with the save of `first`: both still open, a click brings him there. THIS DECIDES ABOUT 259
  seen     V3 which of the three towns are still open for a hero of 0.4.6. A FAIL here is the answer Nikolai needs and no defect of the stand
  middle   V4 Cheydinhal, Imperial City, Skingrad by coach: the boxes, the gold, the hour, the place · V5 without gold · V11 a groom has no such answer
  west     V6 Kvatch to Anvil · V9 the plaque of the boat
  south    V6 Bravil to Leyawiin, Battlehorn Castle to Chorrol
  north    V7 Bruma: the spire is offered to an archmage alone, there and back
  castle   V6 Chorrol to Battlehorn Castle and back, followed by the ordinary menu
  retry    V7 a refused trip with 49 and another request with exactly 50
  returns  V6 and V7 in one session, castle then retry
  contacts V11 and V8, live interaction targets on the installed build. V9 needs the arrival in west.
  guides   V8 a guide of the Mages Guild: a stranger, a member, a member with the recommendation

For the start in 0.4.6 that makes the save of V3, in a game that is open: `import komp_travel047 as travel`, then `travel.visits(run)` with any Run of komp-mods045, three journeys of
47 s, and the quicksave behind it. It says how many of the 44 are open there. komp_common047.py goes to the same three places.

Numbers come from the game: whether a marker lets the hero travel is FastTravelEnabled of its row on the map, the gold is his bag and the hour the global GameHour, both read from outside.
Units: a place in the plugins is in units of Tamriel, the remote answers in units of Unreal, 1.42875 times as many, y turned.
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
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045"), str(HERE / "komp-texts"), str(HERE / "komp-combat")]
import komp_session as session  # noqa: E402
import turn  # noqa: E402
from run import BEFORE, POPUP, UNREAL, WHERE, Run  # noqa: E402

WORK, ARCHMAGE = KUMM / ".work/travel047", KUMM / ".work/common047/saves/archmage"
PLUGIN = turn.GAME / "OblivionRemastered/Content/Dev/ObvData/Data/BetterCyrodiilTravel.esp"
GOLD, HERO, GAME_HOUR, GUILD = 0x0F, 0x14, 0x38, "00022296"
COACHMAN, GUIDE, GROOM = "TestORMale", "TESTNecromancer", "TovasSelvani"
TOWNS = {"Anvil": "Анвил", "Bravil": "Бравил", "Bruma": "Брума", "Cheydinhal": "Чейдинхол", "Chorrol": "Коррол", "Imperial City": "Имперский город", "Kvatch": "Кватч", "Leyawiin": "Лейавин",
         "Skingrad": "Скинград", "Frostcrag Spire": "Шпиль Фросткрег", "Battlehorn Castle": "Замок Боевого рога"}
# from: {to: (gold, hours)}. The spire and Battlehorn Castle are offered by their quests, `check` compares all of it with the scripts of the plugin
FARES = {
    "Anvil": {"Bravil": (130, 3), "Bruma": (140, 4), "Cheydinhal": (150, 4.5), "Chorrol": (100, 2), "Imperial City": (120, 2.5), "Kvatch": (60, 1.5), "Leyawiin": (150, 4.5), "Skingrad": (80, 2)},
    "Bravil": {"Anvil": (130, 3), "Bruma": (150, 4.5), "Cheydinhal": (120, 3), "Chorrol": (110, 2.5), "Imperial City": (100, 2), "Kvatch": (140, 4), "Leyawiin": (70, 2), "Skingrad": (90, 3)},
    "Bruma": {"Anvil": (140, 4), "Bravil": (150, 4.5), "Cheydinhal": (90, 2), "Chorrol": (70, 1.5), "Imperial City": (60, 1.5), "Kvatch": (160, 4.5), "Leyawiin": (170, 5), "Skingrad": (100, 2.5),
              "Frostcrag Spire": (50, 1)},
    "Cheydinhal": {"Anvil": (150, 4.5), "Bravil": (120, 3), "Bruma": (90, 2), "Chorrol": (100, 2.5), "Imperial City": (80, 2), "Kvatch": (170, 5), "Leyawiin": (140, 4), "Skingrad": (110, 2.5)},
    "Chorrol": {"Anvil": (100, 3), "Bravil": (110, 3), "Bruma": (70, 1.5), "Cheydinhal": (100, 2.5), "Imperial City": (60, 1.5), "Kvatch": (90, 2.5), "Leyawiin": (130, 4), "Skingrad": (100, 2.5),
                "Battlehorn Castle": (50, 1)},
    "Imperial City": {"Anvil": (120, 2.5), "Bravil": (100, 2), "Bruma": (60, 1.5), "Cheydinhal": (80, 2), "Chorrol": (60, 1.5), "Kvatch": (130, 3), "Leyawiin": (120, 3), "Skingrad": (100, 2.5)},
    "Kvatch": {"Anvil": (60, 1.5), "Bravil": (140, 4), "Bruma": (160, 4.5), "Cheydinhal": (150, 4), "Chorrol": (110, 3), "Imperial City": (130, 3.5), "Leyawiin": (160, 4.5), "Skingrad": (90, 2.5)},
    "Leyawiin": {"Anvil": (150, 4.5), "Bravil": (70, 2), "Bruma": (150, 4.5), "Cheydinhal": (110, 3.5), "Chorrol": (140, 4), "Imperial City": (120, 3.5), "Kvatch": (160, 4.5), "Skingrad": (130, 4)},
    "Skingrad": {"Anvil": (80, 2.5), "Bravil": (90, 3), "Bruma": (140, 4), "Cheydinhal": (130, 4), "Chorrol": (100, 3.5), "Imperial City": (100, 3), "Kvatch": (90, 2.5), "Leyawiin": (120, 3.5)},
}
BY_QUEST = ("Frostcrag Spire", "Battlehorn Castle")
SCRIPTS = {"IC": "Imperial City"}                           # the name of a script behind bctStablesTravel, where it is not that of the town
# where a journey ends, units of Tamriel
ENDS = {"Imperial City": (17177, 64592), "Skingrad": (-73392, 3662), "Anvil": (-191210, -25774), "Leyawiin": (83258, -138645), "Frostcrag Spire": (65060, 147042), "Bruma": (30554, 148711),
        "Chorrol": (-64237, 88546), "Battlehorn Castle": (-89318, 99906)}
# the 44 markers of No Starting Map Markers as the map of each edition writes them
MARKS = {
    "Skingrad Castle": "Замок Скинград", "Weynon Priory": "Приорат Вейнон", "Kvatch": "Кватч", "Imperial City Waterfront": "Портовый район Имперского города", "Anvil Lighthouse": "Маяк Анвила",
    "Chestnut Handy Stables": 'Конюшня "Гнедые лошади"', "Castle Skingrad": "Замок Скинград", "Black Waterside Stables": 'Конюшня "Прибрежные вороные"',
    "Horse Whisperer Stables": 'Конюшня "Спокойные лошади"', "Five Riders Stables": 'Конюшня "Пять всадников"', "Wildeye Stables": 'Конюшня "Сильные лошади"',
    "North Country Stables": 'Конюшня "Северная страна"', "Grateful Pass Stables": 'Конюшня "Приятное путешествие"', "Bay Roan Stables": 'Конюшня "Чалые лошади"',
    "Imperial Prison Sewer": "Канализация Имперской тюрьмы", "Bruma East Gate": "Восточные ворота Брумы", "Castle Bruma": "Замок Брума", "Bruma North Gate": "Северные ворота Брумы", "Bravil": "Бравил",
    "Castle Bravil": "Замок Бравил", "Anvil Main Gate": "Главные ворота Анвила", "Anvil Dock Gate": "Ворота пристани Анвила", "Anvil Castle Gate": "Ворота замка Анвил",
    "Leyawiin - North East Gate": "Лейавин - Северо-восточные ворота", "Leyawiin - West Gate": "Лейавин - Западные ворота", "Leyawiin - Castle": "Лейавин - Замок",
    "Cheydinhal - West Gate": "Чейдинхол - Западные ворота", "Castle Cheydinhal": "Замок Чейдинхол", "Cheydinhal - East Gate": "Чейдинхол - Восточные ворота",
    "Skingrad - West Gate": "Скинград - Западные ворота", "Skingrad - East Gate": "Скинград - Восточные ворота", "Imperial City, The Arcane University": "Университет волшебства Имперского города",
    "Imperial City Market District": "Торговый район Имперского города", "Imperial City Arboretum": "Дендрарий Имперского города", "Imperial City Talos Plaza District": "Талос Плаза Имперского города",
    "Imperial City Elven Gardens District": "Эльфийские сады Имперского города", "Imperial City Temple District": "Храмовый район Имперского города", "Imperial City Arena": "Арена Имперского города",
    "Imperial City Prison": "Тюрьма Имперского города", "Imperial City Palace": "Дворец Имперского города", "Castle Chorrol": "Замок Коррол", "Chorrol North Gate": "Северные ворота Коррола",
    "Chorrol South Gate": "Южные ворота Коррола", "Castle Anvil": "Замок Анвил",
}
TEMPLE = {"en": "Cloud Ruler", "ru": "Повелител"}              # a part of the name, the rest of it was not read
STABLE, GATE = ("North Country Stables", (-64237, 88546, 14072)), ("Chorrol South Gate", (-64641, 92031, 14184))
THREE = [GATE, ("Wildeye Stables", (30488, 149134, 25832)), ("Black Waterside Stables", (112502, 92067, 7154))]  # the points of komp_common047.py, 435 and 150 units from their markers
AWAY = (-2100, 62600, 1400)                                 # Weye, by the road
# Of the 44 markers 14 stand in Tamriel, one in the castle of Skingrad and 29 in the worlds behind the gates, read in Oblivion.esm on 25 December 2026. So a town is entered:
# its marker, the door that leads in from Tamriel, the world, where the door puts him. 29 and 5 units from the marker.
INSIDE = (("Chorrol South Gate", "0000092F", "ChorrolWorld", (-64641, 92002, 14193)), ("Imperial City Market District", "0001C2C1", "ICMarketDistrict", (33596, 72017, 3331)))
LEVEL = "return controller():K2_GetPawn():GetFullName()"
SAYS = {
    "ru": {"travel": "Отправиться в путь", "question": "Куда вы хотите отправиться?", "next": "Далее", "previous": "Назад", "cancel": "Отмена", "price": "{} ({} зол.)", "poor": "недостаточно золота",
           "teleport": "Куда вы хотите переместиться? Телепортация стоит 200 золотых", "stranger": "только члены гильдии", "member": "нужна рекомендация", "closed": "Связь с отделением гильдии в Бравиле",
           "boat": "не можете отплыть в Сумеречную", "sail": "Отплыть", "name": "Фастус Травелус", "guide": "Маг-проводник"},
    "en": {"travel": "Travel", "question": "Where would you like to travel to?", "next": "Next", "previous": "Previous", "cancel": "Cancel", "price": "{} ({}g)", "poor": "enough gold",
           "teleport": "Where would you like to teleport to? Each trip costs 200 gold", "stranger": "a member of the guild", "member": "a recommendation", "closed": "not attuned to Bravil",
           "boat": "can't sail to Dunbarrow Cove", "sail": "Sail", "name": "Fastus Travelus", "guide": "Mage Guide"},
}
ICONS = """
 local out={} local function s(x) return type(x)=="string" and x or x:ToString() end
 FindFirstOf("VMapMenuViewModel"):GetWorldMapMenuViewModel().MapIcons:ForEach(function(_,e) local r=e:get()
  out[#out+1]=s(r.Name).."|"..tostring(r.Type).."|"..tostring(r.FastTravelEnabled).."|"..s(r.IconAddress) end)
 return table.concat(out,"\\n")
"""
CLICK = 'FindFirstOf("VMapMenuViewModel"):GetWorldMapMenuViewModel():RegisterSendWorldMapIconClickedHandlerAddress(arg) return "clicked"'  # what WBP_Modern_MapPage calls
BOX = """
 local v for _,w in ipairs(FindAllOf("WBP_ModernMenu_Message_C") or {}) do if valid(w) and w:IsVisible() then v=w end end
 if not v then return "no box" end
 local function s(x) return type(x)=="string" and x or x:ToString() end
 local m=FindFirstOf("VMessageMenuViewModel") local out={s(m:GetMessage())}
 m.ButtonsText:ForEach(function(_,e) out[#out+1]=s(e:get()) end)
 return table.concat(out,"\\n")
"""
BUTTON = 'FindFirstOf("VMessageMenuViewModel"):RegisterSendClickedButton(tonumber(arg)) return "pressed "..arg'
LEAVE = 'local vm=FindFirstOf("VDialogueMenuViewModel") if not valid(vm) then return "no talk" end vm:RegisterSendClickedCloseIcon() return "left"'


def unreal(place):
    return place[0] * UNREAL, -place[1] * UNREAL


def edition():
    return json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]


def marks(run, leave=True):
    """The world map as rows: [name, type, open, address]. The map is closed again, or stays for a click: whether an address outlives the closed map is not known."""
    run.open("Map")
    rows = [r.rsplit("|", 3) for r in run.g.ask(ICONS).splitlines() if r.count("|") >= 3]
    if leave:
        run.close()
    return [(name.strip(), kind, may == "true", address) for name, kind, may, address in rows]


def open_ones(rows, language):
    """(the names of the 44 that stand on the map, those of them a hero can travel to), in the words of the edition"""
    names = set(MARKS.values()) if language == "ru" else set(MARKS)
    here = [r for r in rows if r[0] in names]
    return sorted({r[0] for r in here}), sorted({r[0] for r in here if r[2]})


def local(name, language):
    return MARKS[name] if language == "ru" else name


def visits(run):
    """For the start in 0.4.6: the hero is brought to three towns, then the map is read. The caller saves behind it."""
    language = edition()
    for name, place in THREE:
        run.travel("player.positionworld {} {} {} 0 Tamriel".format(*place), unreal(place), 47)
    there, may = open_ones(marks(run), language)
    run.check("V3 in 0.4.6 all three towns are open", {local(n, language) for n, _ in THREE} <= set(may), f"{len(may)} of the {len(there)} on the map are open")


SHUT = 'local m=FindFirstOf("VDialogueMenuViewModel") if not valid(m) then return "no talk" end m:RegisterSendClickedCloseIcon() return "shut"'


DIALOGUES = """
 local out={}
 for _,m in ipairs(FindAllOf("VDialogueMenuViewModel") or {}) do
  if valid(m) then
   local n=0 m.Responses:ForEach(function() n=n+1 end)
   out[#out+1]=m:GetFullName().." ["..m.SpeakerName:ToString().."] "..n
  end
 end
 return table.concat(out," / ")
"""


APPROACH = """
 local h=controller():K2_GetPawn()
 return tostring(h:K2_TeleportTo({X=-274008,Y=49180,Z=300},h:K2_GetActorRotation()))
"""
# The collision centre is below the dock. The upper face is usable from the northeast (dock1).
SAIL_AIM = """
 local pc=controller() local c=pc.PlayerCameraManager:GetCameraLocation()
 local x,y,z=-274142-c.X,49348-c.Y,157-c.Z
 pc:SetControlRotation({Pitch=math.deg(math.atan(z,math.sqrt(x*x+y*y))),Yaw=math.deg(math.atan(y,x)),Roll=0})
 return tostring(c.Z)
"""


class Travel(Run):
    def __init__(self, folder):
        super().__init__(folder)
        from komp_forms import Forms
        self.language, self.forms, self.hour_at = edition(), Forms(self.g.pid), None
        self.words = SAYS[self.language]

    # -- the numbers
    def gold(self):
        return dict(self.forms.holds(self.forms.form(HERO))).get(GOLD, 0)

    def purse(self, want):
        self.con("player.removeitem 0000000F 1000000", f"player.additem 0000000F {want}")
        time.sleep(1)
        assert self.gold() == want, f"the purse holds {self.gold()} and not {want}"

    def floats(self):
        body = self.forms.read(self.forms.form(GAME_HOUR), 0x60)
        return [struct.unpack_from("<f", body, at)[0] for at in range(0, 0x60, 4)]

    def hour(self, now=None):
        """The hour of the game. With a number it is set first, and the place of the global in its record is found by two of them."""
        if now is None:
            return self.floats()[self.hour_at]
        if self.hour_at is None:
            self.con("set timescale to 0", "set gamehour to 9")
            time.sleep(.5)
            nine = self.floats()
            self.con("set gamehour to 12")
            time.sleep(.5)
            found = [i for i, (a, b) in enumerate(zip(nine, self.floats())) if abs(a - 9) < .02 and abs(b - 12) < .02]
            assert len(found) == 1, f"GameHour is not found in its record: {found}"
            self.hour_at, = found
        self.con(f"set gamehour to {now}")
        time.sleep(.5)
        return self.hour()

    def here(self):
        return tuple(float(x) for x in self.g.ask(WHERE).split()[:2])

    def near(self, place):
        return math.dist(self.here(), unreal(place)) / UNREAL

    def go(self, place):
        self.travel("player.positionworld {} {} {} 0 Tamriel".format(*place), unreal(place), 47)

    def enter(self, name, door, world, place):
        """Into a town through its gate, as a player goes: the hero stands before the door and presses Activate. Should it not take him, the console puts him behind it, and the
        line says so. Never `"<door>".activate player`: the game travels at once and keeps the opening of the door for the end of a fade as well. The window of the quest held the
        world behind the gate of Chorrol for 57 s, and with its button the game opened a door of the world he had left and ended itself, 66AA473, run first_1535."""
        self.quiet()
        self.travel(f"player.moveto {door}")
        self.g.first_person()
        way = "through the gate"
        for _ in range(2):
            self.g.press("Actions/IA_Game_Actions_Activate", 3)
            time.sleep(50)                  # a journey the remote does not know, its 45 s are waited here
            if world.lower() in self.g.ask(LEVEL).lower():
                break
        else:
            way = "by the console, the gate did not take him"
            self.travel("player.positionworld {} {} {} 0 {}".format(*place, world), unreal(place), 47)
        level = self.g.ask(LEVEL)
        self.quiet()                        # the window of a quest that knows the town
        self.g.press("Movement/IA_Game_Movement_MovementForward", 40)       # some steps, as a player comes in
        time.sleep(4)
        self.check(f"V2 the hero is inside, {name}", world.lower() in level.lower() and self.near(place) < 1500, way, level.split(".")[0][-60:], f"{self.near(place):.0f} units from the gate")
        self.say("INFO", "inside", name, "on the screen:", self.g.screen("V2_in_" + world)[:12])

    def quiet(self):
        """The windows of new and finished quests and the notices of a guild, until the world goes on."""
        for _ in range(12):
            time.sleep(1.2)
            if self.g.ask(POPUP) != "no window":
                continue
            said = self.g.ask(BOX)
            if said == "no box":
                return
            self.say("INFO", "a notice:", said.splitlines()[0][:120])
            self.g.ask(BUTTON, "0")
        raise RuntimeError("a window stays open")

    def told(self, label, part, seconds=6):
        """A line of the game on the screen that holds these words, looked for while it stands there."""
        end, rows = time.monotonic() + seconds, []
        while not rows and time.monotonic() < end:
            rows = self.g.screen(label, part)
        return rows

    # -- the box of a coachman
    def box(self, other=None, seconds=12):
        """[question, button, ...] as soon as a box stands there, and another one than `other`."""
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            said = self.g.ask(BOX)
            if said != "no box" and said.split("\n") != other:
                return said.split("\n")
            time.sleep(.5)
        raise RuntimeError("no box of the game" + (" but the old one" if other else ""))

    def press(self, box, text):
        assert text in box[1:], f"no button «{text}» in {box}"
        self.g.ask(BUTTON, str(box[1:].index(text)))
        time.sleep(1)

    def hail(self, who, name):
        """Speak to a person and ask for the journey. The lines he says."""
        for more in (True, False):          # a window of a quest over the talk leaves it without answers, runs north, south and guides of 26 December 2026: once more behind it
            try:
                spoken = self.talk(who, self.words["travel"])
                break
            except AssertionError as e:
                if not more or not str(e).endswith("{}"):
                    raise
                self.say("INFO", "no answers yet, the talk is shut and begun once more", self.g.ask(SHUT))
                self.quiet()
                time.sleep(6)
        rows = [r.split("\t") for r in spoken]
        speakers = {r[1] for r in rows if len(r) > 1 and r[1]}
        self.check(f"he is called {name}", name in speakers, speakers)
        return [r[3] for r in rows if len(r) > 3 and r[3]]

    def label(self, town, fare):
        return self.words["price"].format(TOWNS[town] if self.language == "ru" else town, fare)

    def pages(self, case, town, quests=(), maybe=()):
        """Both pages of the box against the prices, there and back again. Ends on the second one, returns both. maybe: offered or not, both are right."""
        first = self.box()
        self.press(first, self.words["next"])
        second = self.box(first)
        self.press(second, self.words["previous"])
        again = self.box(second)
        self.check(f"{case} {town}: «{self.words['previous']}» shows the first page again", again == first, again)
        self.press(again, self.words["next"])
        second = self.box(first)
        want = {self.label(to, fare) for to, (fare, _) in FARES[town].items() if to not in BY_QUEST or to in quests}
        offered = [x for page in (first, second) for x in page[1:] if x not in (self.words["next"], self.words["previous"], self.words["cancel"], *(self.label(to, FARES[town][to][0]) for to in maybe))]
        self.check(f"{case} {town}: the question and all {len(want)} prices", sorted(offered) == sorted(want) and first[0].strip() == second[0].strip() == self.words["question"], "missing", sorted(want - set(offered)),
                   "odd", sorted(set(offered) - want), first[0])
        self.g.still(f"{case}_{town.replace(' ', '')}_box", 2560)
        return first, second

    def ride(self, case, town, to, quests=()):
        """A whole journey by coach, from the greeting to the numbers behind it."""
        fare, hours = FARES[town][to]
        if to == "Battlehorn Castle":
            self.service(COACHMAN, self.words["name"], "V6_chorrol")
        else:
            self.hail(COACHMAN, self.words["name"])
        first, second = self.pages(case, town, quests)
        if self.label(to, fare) in first:
            self.press(second, self.words["previous"])
            second = self.box(second)
        purse, began = self.gold(), self.hour(12)
        self.press(second, self.label(to, fare))
        self.landed(case, to, purse, fare, began, hours)

    def landed(self, case, to, purse, fare, began, hours):
        time.sleep(50)              # a journey by a script is one the remote does not know, so its 45 s are waited here
        paid = purse - self.gold()  # A GameMode result can execute after the dialogue view has closed.
        far = self.near(ENDS[to])
        self.check(f"{case} the coach goes to {to}", far < 600, f"{far:.0f} units from the marker")
        self.check(f"{case} it costs {fare}", paid == fare, paid)
        self.check(f"{case} it takes {hours} h", abs(self.hour() - began - hours) < .1, f"{self.hour():.2f} after {began:.2f}")
        self.g.still(f"{case}_{to.replace(' ', '')}_arrival", 3840)
        self.say("SEE", f"{case} {to}", "the hero stands free, coachman and horse on the ground beside him")

    # -- the map
    def click(self, name, wait):
        """The click of the player on a marker, and yes to the question of the game. What the game has asked."""
        self.g.ask(CLICK, next(r for r in marks(self, leave=False) if r[0] == name)[3])
        time.sleep(2)
        said = self.g.ask(BOX)
        if said != "no box":
            self.g.ask(BUTTON, "0")
        time.sleep(wait)
        if self.state()["tab"] != "-":
            self.close()
        return said.replace("\n", " / ")

    def save(self):
        folder, began = Path.home() / "Documents/My Games/Oblivion Remastered/Saved/SaveGames", time.time()
        self.scene.send("quicksave")
        for _ in range(40):
            time.sleep(.5)
            new = [p for p in folder.glob("quicksave*.sav") if p.stat().st_mtime > began]
            if new and time.time() - new[0].stat().st_mtime > 2:
                return self.check("the hero is saved", True, new[0].name)
        return self.check("the hero is saved", False)

    # -- the starts
    def first(self):
        there, may = open_ones(marks(self), self.language)
        self.check("V1 the towns stand on the map", {local(n, self.language) for n in ("Bravil", STABLE[0], GATE[0])} <= set(there), f"{len(there)} names of {len(set(MARKS.values()))}")
        self.say("INFO", "not on the world map:", sorted({local(n, self.language) for n in MARKS} - set(there)), "· open before any visit:", may)
        town = local("Bravil", self.language)
        self.check("V1 Bravil is closed", town in there and town not in may)
        was = self.here()
        said = self.click(town, 8)
        self.check("V1 a click on it leads nowhere", math.dist(was, self.here()) < 300, "the game said:", said)
        for name, place in (STABLE, GATE):
            self.go(place)
            self.say("INFO", "at", name, "on the screen:", self.g.screen("V2_" + name.split()[0])[:12])
        _, may = open_ones(marks(self), self.language)
        self.say("INFO", "V2 before the gate of Chorrol, not yet inside, its marker is", "open" if local(GATE[0], self.language) in may else "closed")
        for town_ in INSIDE:
            self.enter(*town_)
        self.go(AWAY)
        rows = marks(self)
        _, may = open_ones(rows, self.language)
        self.check(f"V2 in Tamriel: the visit has opened {STABLE[0]}", local(STABLE[0], self.language) in may, may)
        for name, _, world, _ in INSIDE:
            self.check(f"V2 behind the gates, {world}: the visit has opened {name}", local(name, self.language) in may, may)
        self.check("V2 Bravil is still closed", town not in may)
        self.save()
        before = [r for r in rows if TEMPLE[self.language] in r[0]]
        self.con("setstage MQ04 30")
        self.quiet()
        after = [r for r in marks(self) if TEMPLE[self.language] in r[0]]
        self.check("V10 the quest shows Cloud Ruler Temple and leaves it closed", not before and len(after) == 1 and not after[0][2], "before", before, "after", after)

    def kept(self):
        _, may = open_ones(marks(self), self.language)
        self.check(f"V2 in Tamriel: {STABLE[0]} is still open after a new start", local(STABLE[0], self.language) in may, may)
        for name, _, world, _ in INSIDE:
            self.check(f"V2 behind the gates, {world}: {name} is still open after a new start", local(name, self.language) in may, may)
        self.check("V2 Bravil is still closed after a new start", local("Bravil", self.language) not in may)
        said = self.click(local(STABLE[0], self.language), 50)
        self.check("V2 the map brings him back there", self.near(STABLE[1]) < 1500, f"{self.near(STABLE[1]):.0f} units from the marker, the game said:", said)

    def seen(self):
        rows = marks(self)
        there, may = open_ones(rows, self.language)
        been = [local(n, self.language) for n, _ in THREE]
        still = [n for n in been if n in may]
        self.check("V3 a hero of 0.4.6 keeps the towns he has been in", len(still) == len(been), f"{len(still)} of {len(been)} are open", still, f"· of the {len(there)} on the map {len(may)} are open", may)
        self.say("INFO", "for Nikolai: on the whole map", sum(r[2] for r in rows), "of", len(rows), "markers are open, in 0.4.6 it is .work/common047/map_046.json")

    def middle(self):
        self.go((112352, 92083, 7300))
        self.purse(500)
        self.hour(12)
        self.case("V11", self.groom)
        self.ride("V4", "Cheydinhal", "Imperial City")
        self.ride("V4", "Imperial City", "Skingrad")
        self.purse(10)
        self.hail(COACHMAN, self.words["name"])
        box = self.box()
        fare = FARES["Skingrad"]["Anvil"][0]
        was = self.here()
        self.press(box, self.label("Anvil", fare))
        said = self.told("V5_poor", self.words["poor"])
        time.sleep(5)
        self.check("V5 without gold nobody travels", bool(said) and math.dist(was, self.here()) < 300 and self.gold() == 10, said[:2], self.gold(), "gold")

    def contact(self, who, name, label):
        """Check the target before Activate. Never retry a purchase."""
        sys.path.insert(0, str(HERE / "komp-voices"))
        from king import TALK

        def matches(value):
            return (value.split(" ")[0] if who == GROOM else value) == name

        for attempt in range(2):
            self.quiet()
            self.g.first_person()
            self.g.ask("controller():SetIgnoreLookInput(false) return 'look input on'")
            self.g.ask(BEFORE, who)
            time.sleep(1)
            placed = self.g.ask(BEFORE, who)
            time.sleep(.6)
            hud = self.g.screen(f"{label}_aim_{attempt}")
            self.say("INFO", label, placed, hud[-10:])
            if not placed.endswith(" true") or not any(matches(x.partition(" | ")[2]) for x in hud):
                continue
            self.g.press("Actions/IA_Game_Actions_Activate", 3)
            rows = self.heard(TALK, 12)
            last = rows[-1].split("\t") if rows else []
            if len(last) >= 5 and matches(last[1]) and self.options(rows):
                return rows
            self.say("INFO", label, "dialogue", last, self.g.ask(DIALOGUES), self.g.screen(f"{label}_talk_{attempt}")[-10:])
            if len(last) >= 5 and last[1]:
                self.g.ask(LEAVE)
            time.sleep(3)
        raise AssertionError(f"{label}: no confirmed talk with {name}, last placement {placed}")

    def service(self, who, name, label):
        rows = self.contact(who, name, label)
        spoken = self.answer(rows, self.words["travel"])
        return [r[3] for line in spoken if len(r := line.split("\t")) > 3 and r[3]]

    def groom(self, return_outside=True):
        inside = self.g.ask(BEFORE, GROOM) == "nobody"
        if inside:
            self.travel("coc CheydinhalBlackWatersideStables", None, 47)
        try:
            rows = self.contact(GROOM, "Товас" if self.language == "ru" else "Tovas", "V11")
            answers = rows[-1].split("\t")[-1] if rows else ""
            self.say("INFO", self.g.ask(LEAVE))
            time.sleep(3)
            self.check("V11 the groom has no such answer", "=" in answers and self.words["travel"] not in answers, answers)
        except AssertionError:
            if return_outside and inside:
                self.go((112352, 92083, 7300))
            raise
        if return_outside and inside:
            self.go((112352, 92083, 7300))

    def west(self):
        self.go((-146938, -27082, 7500))
        self.purse(500)
        self.ride("V6", "Kvatch", "Anvil")
        self.boat()

    def boat(self):
        self.go((-191875, -34300, 120))
        plaque = self.form(("BetterCyrodiilTravel.esp", 0x00CECB))
        from texts import FACE
        self.quiet()
        self.g.first_person()
        facing = self.g.ask(FACE, plaque.lower())
        self.say("INFO", "the plaque:", facing)
        assert facing != "gone", "V9 plaque disappeared"
        assert self.g.ask(APPROACH) == "true", "V9 could not approach the quay"
        time.sleep(2)
        place = tuple(map(float, self.g.ask(WHERE).split()[:3]))
        assert math.dist(place, (-274008, 49180, 194)) < 45, f"V9 quay not loaded: {place}"
        if os.environ.get("KOMP_RETURN_FILM"):
            from komp_menu_film import Tape
            with Tape(self.g.pid, self.g.run / "boat.mp4"):
                self.sail()
        else:
            self.sail()

    def sail(self):
        self.g.ask(SAIL_AIM)
        time.sleep(1)
        seen = self.g.screen("V9_plaque", self.words["sail"])
        self.say("SEE", "V9 the word under the crosshair", seen[:2], "V9_plaque.webp")
        assert any(row.endswith(" | " + self.words["sail"]) for row in seen), "V9 no Sail target"
        self.g.press("Actions/IA_Game_Actions_Activate", 3)
        said = self.told("V9_boat", self.words["boat"])
        self.check("V9 the boat does not go to a cove nobody has cleared", bool(said) and self.near((-191875, -34300)) < 1500, said[:2])

    def contacts(self):
        self.go((112352, 92083, 7300))
        self.hour(12)
        self.case("V11", lambda: self.groom(return_outside=False))
        self.case("V8", self.guides)

    def south(self):
        self.go((65907, -28276, 1050))
        self.purse(500)
        self.ride("V6", "Bravil", "Leyawiin")
        self.castle()

    def castle(self):
        # A direct positionworld into Battlehorn left the landscape unloaded (returns_1231).
        self.go((-64548, 88345, 14153))
        self.purse(500)
        self.con("setstage DLCBattlehornCastle 30")
        time.sleep(5)
        self.quiet()
        self.ride("V6 outbound", "Chorrol", "Battlehorn Castle", ("Battlehorn Castle",))
        self.quiet()
        self.g.still("V6_castle_grounds", 1920)
        self.straight("V6", "Chorrol")
        self.quiet()
        self.hail(COACHMAN, self.words["name"])
        _, second = self.pages("V6", "Chorrol", ("Battlehorn Castle",))
        self.press(second, self.words["cancel"])
        self.check("V6 two fares only", self.gold() == 400, self.gold())

    def straight(self, case, to):
        """The coachmen of the castle and of the spire know one way only, they ask nothing and take 50."""
        from contextlib import nullcontext
        purse, began = self.gold(), self.hour(12)
        film = nullcontext()
        if os.environ.get("KOMP_RETURN_FILM"):
            from komp_menu_film import Tape
            film = Tape(self.g.pid, self.g.run / f"return_{to}.mp4")
        with film:
            lines = (self.service(COACHMAN, self.words["name"], "V6_castle") if to == "Chorrol"
                     else self.hail(COACHMAN, self.words["name"]))
            if os.environ.get("KOMP_RETURN_FILM"):
                time.sleep(10)
        self.say("INFO", case, "he says", lines[-1:])
        self.landed(case, to, purse, 50, began, 0)

    def returns(self):
        self.case("castle", self.castle)
        self.case("retry", self.retry)

    def retry(self):
        """A rejected request must be consumed before the hero can afford the next one."""
        self.go((65060, 147042, 38000))
        self.quiet()
        self.purse(49)
        self.hail(COACHMAN, self.words["name"])
        said = self.told("V7_poor", self.words["poor"], 8)
        self.check("V7 refusal", bool(said) and self.gold() == 49 and self.near(ENDS["Frostcrag Spire"]) < 600, said[:2], self.gold())
        self.purse(50)
        time.sleep(8)
        assert self.gold() == 50 and self.near(ENDS["Frostcrag Spire"]) < 600, "a refused order was replayed"
        self.straight("V7 retry", "Bruma")

    def north(self):
        self.go((30554, 148711, 25950))
        self.purse(500)
        self.con("setstage DLCFrostcragSpire 20")
        self.quiet()
        self.hail(COACHMAN, self.words["name"])
        _, second = self.pages("V7 before the guild is done,", "Bruma")
        self.press(second, self.words["cancel"])
        time.sleep(2)
        self.con("setstage MG18KingofWorms 100")
        self.quiet()
        time.sleep(12)                      # ten windows of the guild come in a row, a second apart, REMOTE.md. With one of them open the coachman gave no answer, run north_0347
        self.quiet()
        self.ride("V7 as archmage,", "Bruma", "Frostcrag Spire", ("Frostcrag Spire",))
        self.say("INFO", "V7 map before return", [r[:3] for r in marks(self) if re.search("крег|crag|bruma|брум|wildeye|сильные лошади", r[0], re.I)])
        self.straight("V7 back,", "Bruma")
        self.hail(COACHMAN, self.words["name"])
        _, second = self.pages("V7 after return,", "Bruma", ("Frostcrag Spire",))
        self.press(second, self.words["cancel"])
        time.sleep(5)
        self.check("V7 no second charge after closing the menu", self.gold() == 400, self.gold())

    def guides(self):
        self.travel("coc AnvilMagesGuild", None, 47)
        self.purse(500)
        for word, rank in (("stranger", -1), ("member", 0)):
            self.con(f"player.setfactionrank {GUILD} {rank}")
            time.sleep(3)
            lines = self.service(GUIDE, self.words["guide"], f"V8_{word}")
            self.check(f"V8 what he tells a {word}", any(self.words[word] in x for x in lines), lines)
            self.say("INFO", self.g.ask(LEAVE))
            time.sleep(3)
        self.con("setstage MG04Restore 100")
        self.quiet()
        town = TOWNS["Bravil"] if self.language == "ru" else "Bravil"
        self.service(GUIDE, self.words["guide"], "V8_origin")
        box = self.box()
        self.check("V8 with the recommendation he asks where to", box[0].startswith(self.words["teleport"]) and len(box) == 9, box)
        self.g.still("V8_box", 2560)
        self.press(box, town)
        said = self.told("V8_closed", self.words["closed"])
        self.check("V8 a hall without a recommendation stays closed and costs nothing", bool(said) and self.gold() == 500, said[:2], self.gold(), "gold")
        self.con("setstage MG03Illusion 100")
        self.quiet()
        was = self.here()
        self.service(GUIDE, self.words["guide"], "V8_destination")
        self.press(self.box(), town)
        time.sleep(50)
        self.check("V8 selecting Bravil moves the hero for 200", self.gold() == 300 and math.dist(was, self.here()) > 100, self.gold(), "gold left")
        self.g.still("V8_bravil", 3840)
        self.say("SEE", "V8", "the hall of Bravil, the hero stands free")


STARTS = ("first", "kept", "middle", "west", "south", "north", "guides")


def inside(start, name, saves):
    folder, language = WORK / "runs" / name, edition()
    run = None
    try:
        session.start(folder, turn.WHO, saves, language)
        run = Travel(folder)
        run.g.ready()
        run.god(True)
        if os.environ.get("KOMP_RETURN_FILM"):
            from komp_menu_film import RESIZE, SIZE
            run.g.ask(RESIZE, SIZE)
            time.sleep(4)
        if start == "contacts" and os.environ.get("KOMP_RETURN_FILM"):
            from komp_menu_film import Tape
            with Tape(run.g.pid, folder / "contacts.mp4"):
                run.case(start, run.contacts)
        else:
            run.case(start, getattr(run, start))
        if os.environ.get("KOMP_RETURN_FILM"):
            run.g.ask(RESIZE, "3840x2160")
    finally:
        if folder.exists():
            session.stop(folder)
    if start == "first":
        (WORK / "last_first.txt").write_text(name, "ascii")
    session.say("RESULT", start, "FAILED: " + "; ".join(run.bad) if run and run.bad else "ALL PASS" if run else "NO RUN")
    sys.exit(1 if not run or run.bad else 0)


def go(starts, who, saves=None):
    os.environ["KOMP_LOCK_WHO"] = turn.WHO = who
    turn.mine()
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full" and PLUGIN.exists(), "a Full edition with the row `travel` has to be installed"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    for start in STARTS if starts == "all" else starts.split(","):
        assert start in (*STARTS, "seen", "castle", "retry", "returns", "contacts"), f"{start}: no such start"
        assert not session.running(), "a game is open"
        folder = saves or ARCHMAGE if start == "seen" else WORK / "runs" / (WORK / "last_first.txt").read_text("ascii") / "after/SaveGames" if start == "kept" else turn.SAVES["full", edition()]
        assert Path(folder).is_dir(), f"no saves in {folder}"
        name = f"{start}_{time.strftime('%H%M')}"
        output = WORK / f"{name}.out"
        code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", start, name, str(folder)]).returncode
        text = output.read_text("utf8", "replace")
        code = code if " RESULT " in text else 2
        print("\n".join(x for x in text.splitlines() if re.search(r"(?:^| )(PASS|FAIL|RESULT|INFO|SEE) |Error|GONE", x)), "\nexit", code, "·", output, flush=True)
        if session.running():
            raise SystemExit("the game is still open, the starts behind it do not begin")
        if code:                # 1 a case failed, 2 it did not come to its end: nothing goes on behind a red start
            raise SystemExit(code)


def check(plugin=PLUGIN):
    """The prices of this file against the source of the scripts in the plugin, and the pages the stand expects."""
    text, found = Path(plugin).read_bytes().decode("latin1"), {}
    number = {i + 1: t for i, t in enumerate(("Anvil", "Bravil", "Bruma", "Cheydinhal", "Chorrol", "Imperial City", "Kvatch", "Leyawiin", "Skingrad", ""))}
    for part in text.split("ScriptName bctStablesTravel")[1:]:
        town = re.match(r"\w+", part)[0]
        town = SCRIPTS.get(town, town)
        rows = re.findall(r"set travelTarget to (\d+)[^\n]*\n\s*set travelCost to (\d+)\s*\n\s*set travelHours to ([\d.]+)", part)
        special = {"Bruma": "Frostcrag Spire", "Chorrol": "Battlehorn Castle"}.get(town)
        found[town] = {number[int(a)] or special: (int(b), float(c)) for a, b, c in rows}
    assert found == FARES, {t: {k: (found.get(t, {}).get(k), v) for k, v in rows.items() if found.get(t, {}).get(k) != v} for t, rows in FARES.items() if found.get(t) != rows}
    assert len(MARKS) == 44 and {n for n, _ in (STABLE, GATE, *THREE)} <= MARKS.keys() and all(set(SAYS["en"]) == set(words) for words in SAYS.values())
    assert all(re.search("[а-яё]", x) for x in [*MARKS.values(), *TOWNS.values()])
    print("PASS", sum(map(len, FARES.values())), "prices of", len(FARES), "coachmen are those of the plugin,", len(MARKS), "markers")


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    if step == "inside":
        turn.WHO = os.environ["KOMP_LOCK_WHO"]
        inside(*rest)
    elif step == "check":
        check(*rest)
    elif len(rest) in (1, 2):
        go(step, *rest)
    else:
        raise SystemExit(__doc__)
