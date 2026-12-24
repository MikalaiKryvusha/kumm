"""What a level of each skill costs the hero of the running game, and is it what the code says? [TESTED: 2026-12-24 · 21 prices of a hero in Full RU, the code fits all, testcases/reports/2026-12-24_komp_further166.md] Cases: testcases/TC_komp_alchemy.md

  komp_skill_points.py [<pid>] [<skill> ...]     English names, without one all 21. Exit 1 when a price differs from the formula

Reads the open game from outside, nothing is asked of it and nothing is written. The hero is the pointer at exe+941F708, Steam 1.512.105.0, read in the code on 24 December 2026:
own skill, one byte, record +1B8 · modifiers of the living hero +474, +594 (ModAV of a script), +6C0 · points +370 · price of the next level +B14 · class, record +1D0, its specialization
+78 and seven major skills +7C. The price: 68A2CF0, (skill * fSkillUseFactor) ^ fSkillUseExp * (fSkillUseSpecMult or 1) * (fSkillUseMajorMult or fSkillUseMinorMult), the five settings are
read out of the same game. The column «other» is the reading this tool is to refute, fSkillUseFactor * skill ^ fSkillUseExp with the same multipliers.
"""
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_exe_live import Game  # noqa: E402
from komp_settings_live import running  # noqa: E402

SKILLS = ("Armorer Athletics Blade Block Blunt HandToHand HeavyArmor Alchemy Alteration Conjuration Destruction Illusion Mysticism Restoration "
          "Acrobatics LightArmor Marksman Mercantile Security Sneak Speechcraft").split()     # 12 to 32, seven for each specialization
HERO, CHARGEN = 0x941F708, 0x8FB57F8
FACTOR, EXPONENT, SPEC, MAJOR, MINOR = 0x8FB5928, 0x8FB5918, 0x8FB4EB8, 0x8FB4EC8, 0x8FB4ED8


def look(game):
    def get(kind, address, count=1):
        size = struct.calcsize(f"<{count}{kind}")
        raw = game.read(address, size)
        assert len(raw) == size, f"nothing to read at {address:x}, is a hero loaded?"
        values = struct.unpack(f"<{count}{kind}", raw)
        return values if count > 1 else values[0]

    hero = get("Q", game.base + HERO)
    assert hero, "no hero, load a save first"
    record = get("Q", hero + 0x50)
    job = get("Q", record + 0x1D0)
    plain = get("I", job + 0x10) == get("I", game.base + CHARGEN)       # the class of the prison counts for nothing
    special, major = get("I", job + 0x78), get("I", job + 0x7C, 7)
    factor, exponent, spec, much, little = (get("f", game.base + x) for x in (FACTOR, EXPONENT, SPEC, MAJOR, MINOR))
    rows = {}
    for i, name in enumerate(SKILLS):
        own = get("B", record + 0x1B8 + i)
        multiplier = (spec if not plain and special == i // 7 else 1) * (much if not plain and i + 12 in major else little)
        rows[name] = dict(own=own, magic=get("f", hero + 0x474 + 4 * (i + 12)), script=get("f", hero + 0x594 + 4 * (i + 12)), damage=get("f", hero + 0x6C0 + 4 * (i + 12)),
                          points=get("f", hero + 0x370 + 4 * i), price=get("f", hero + 0xB14 + 4 * i), multiplier=multiplier,
                          code=(factor * own) ** exponent * multiplier or 1.0, other=factor * own ** exponent * multiplier or 1.0)
    return dict(factor=factor, exponent=exponent, spec=spec, major=much, minor=little), rows


def main(*args):
    args = list(args)
    pid = int(args.pop(0)) if args and args[0].isdigit() else running()
    wrong = [x for x in args if x not in SKILLS]
    assert not wrong, f"unknown {wrong}, one of {SKILLS}"
    settings, rows = look(Game(pid))
    print({k: round(v, 4) for k, v in settings.items()})
    print("%-12s %4s %7s %7s %7s | %9s %9s %7s | %10s %9s %9s" % ("skill", "own", "+474", "+594", "+6C0", "points", "price", "done", "multiplier", "code", "other"))
    bad = 0
    for name, r in rows.items():
        if args and name not in args:
            continue
        good = abs(r["price"] - r["code"]) <= 0.005 * r["code"]
        bad += not good
        print("%-12s %4d %7.1f %7.1f %7.1f | %9.2f %9.2f %6.2f%% | %10.4f %9.2f %9.2f %s" % (
            name, r["own"], r["magic"], r["script"], r["damage"], r["points"], r["price"], 100 * r["points"] / r["price"], r["multiplier"], r["code"], r["other"], "" if good else "DIFFERS"))
    print("the price of the code" if not bad else f"{bad} differ")
    return int(bool(bad))


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
