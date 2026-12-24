"""The numbers Alchemy counts with in the RUNNING game, and what a potion of this hero would be. [TESTED: 2026-12-24 · 22 numbers of Full RU 0.4.6 c2, all as in the files, testcases/reports/2026-12-24_komp_alchemy_reading.md] Cases: testcases/TC_komp_alchemy.md, B1 and B2

  komp_alchemy_numbers.py [<pid>]        Exit 1 when a number differs from what the files of the pack promise (EXPECT)

Reads the open game from outside, nothing is asked of it and nothing is written. Steam 1.512.105.0, read in the code on 24 December 2026, research 201:
settings of the old core stand where the code asks for them · the chances of a second potion and the experience of the hero stand in the default object of the class
VOblivionInitialSettings, class pointer exe+92CE650, default object +110, filled from Config/DefaultAltar.ini · the hero exe+941F708, record +50, own skill +1B8 + 7,
modifiers of the living hero +474, +594, +6C0 by the number of the value, 0x13 · Luck is value 7, own number in the record is not read here.
"""
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_exe_live import Game  # noqa: E402
from komp_settings_live import running  # noqa: E402

HERO, CLASS = 0x941F708, 0x92CE650
# name: address, kind, what the files of Full 0.4.6 say (the last plugin with the setting, else the number in the code)
CORE = {
    "fPotionT1MagMult": (0x8FB51D8, "f", 50), "fPotionMortPestleMult": (0x8FB51C8, "f", 0.25), "fMagicDurMagBaseCostMult": (0x8FB5B88, "f", 0.0095),
    "fMagicCostScale": (0x8FB6458, "f", 1.28), "fPotionGoldValueMult": (0x8FB52A8, "f", 0.45), "iActorLuckSkillBase": (0x8FB49C8, "i", -20),
    "fActorLuckSkillMult": (0x8FB49D8, "f", 0.4), "iMagicMaxPotionsNovice": (0x8FB60E8, "i", 4), "iMagicMaxPotionsApprentice": (0x8FB60F8, "i", 4),
    "iMagicMaxPotionsJourneyman": (0x8FB6108, "i", 6), "iMagicMaxPotionsExpert": (0x8FB6118, "i", 6), "iMagicMaxPotionsMaster": (0x8FB6128, "i", 10),
    "fWortalchmult": (0x8FB5ED8, "f", 1), "fWortStrMult": (0x8FB5EE8, "f", 0.2),
}
ALTAR = {
    "SkillLevelUpGrantedXPExponent": (0x830, 1.5), "PlayerLevelUpBaseLevelXP": (0x834, 1940), "PlayerLevelUpXPFactor": (0x838, 60), "PlayerLevelUpXPExponent": (0x83C, 1.75),
    "AlchemyApprenticeDoubleCraftChance": (0x84C, 0.25), "AlchemyJourneymanDoubleCraftChance": (0x850, 0.25), "AlchemyExpertDoubleCraftChance": (0x854, 1), "AlchemyMasterDoubleCraftChance": (0x858, 1),
}


def main(*args):
    game = Game(int(args[0]) if args else running())

    def get(kind, address):
        raw = game.read(address, struct.calcsize(kind))
        assert len(raw) == struct.calcsize(kind), f"nothing to read at {address:x}"
        return struct.unpack("<" + kind, raw)[0]

    bad = 0
    altar = get("Q", get("Q", game.base + CLASS) + 0x110)
    rows = [(n, get(k, game.base + a), w) for n, (a, k, w) in CORE.items()] + [(n, get("f", altar + a), w) for n, (a, w) in ALTAR.items()]
    for name, value, want in rows:
        same = abs(value - want) <= 1e-4 * max(1, abs(want))
        bad += not same
        print(f"{name:<36} {value:>12.5g}   files {want:g}{'' if same else '   DIFFERS'}")
    hero = get("Q", game.base + HERO)
    if hero:
        record = get("Q", hero + 0x50)
        own = get("B", record + 0x1B8 + 7)
        magic, script, damage = (get("f", hero + x + 4 * 0x13) for x in (0x474, 0x594, 0x6C0))
        print(f"Alchemy of the hero: own {own}, script {script:g}, magic {magic:g}, damage {damage:g} -> the skill without elixirs {own + script:g}, the living one {own + script + magic + damage:g}")
        print(f"experience of the hero {get('f', hero + 0x36C):.1f}")
    print("all as in the files" if not bad else f"{bad} differ")
    return int(bool(bad))


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
