"""Run 51 (plan 139, spell light): one vanilla spell per magic effect that owns a light blueprint, for Nikolai's test in the cave.
Nikolai 2026-12-20 02:29 «дай магии, но не все подряд, по одному из каждого эффекта». The effects are the BPCI_Spell_<Effect>_* blueprints
(game map, «Spell light»); the spells are the game's own `Standard*` spell forms (asset names = editor IDs), the lowest tier first and a
ranged (Target) variant first, so the projectile flies. Prints one `player.addspell <EditorID>` per line, or sends them with --send.
Usage: python -B -I -X utf8 spell_sampler.py [--send]   [NOT-TESTED]
"""
import re
import subprocess
import sys
from pathlib import Path

ASSETS = Path("D:/work/ai_sandbox/KUMM/.work/native199/all_assets.txt")
CALL = Path(__file__).with_name("call.py")
TIERS = ("Novice", "Apprentice", "Journeyman", "Expert", "Master")
# Light blueprint effect → the spell-name fragment that casts it (the BPCI names and the Standard* names differ in places).
EFFECTS = {
    "FireDamage": "FireDamage", "FrostDamage": "FrostDamage", "ShockDamage": "ShockDamage", "Damage": "DamageHealth",
    "Absorb": "AbsorbHealth", "Drain": "DrainHealth", "Disintegrate": "DisintegrateArmor", "Weakness": "WeaknessFire",
    "Restore": "RestoreHealth", "Fortify": "FortifyHealth", "Resist": "ResistFire", "TurnUndead": "TurnUndead", "Dispel": "Dispel",
    "Shield": "Shield", "FireShield": "FireShield", "FrostShield": "FrostShield", "ShockShield": "ShockShield",
    "Burden": "Burden", "Feather": "Feather", "OpenLock": "Open", "Telekinesis": "Telekinesis", "WaterBreathing": "WaterBreathing",
    "WaterWalking": "WaterWalking", "Paralyze": "Paralyze", "Charm": "Charm", "Frenzy": "Frenzy", "Illusion": "Light",
    "Chameleon": "Chameleon", "Detect": "DetectLife", "SoulTrap": "SoulTrap", "Reflect": "Reflect", "SpellAbsorbtion": "SpellAbsorption",
    "Reanimate": "Reanimate", "SummonDaedra": "SummonScamp", "SummonGhost": "SummonGhost", "Clairvoyance": "Clairvoyance",
}


def rank(name):
    tier = next((i for i, t in enumerate(TIERS) if t in name), len(TIERS))
    return ("Target" not in name, "Test" in name or "Area" in name, tier, len(name), name)


ESM = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm")


def spell_form_ids():
    """EditorID → FormID of every SPEL record of Oblivion.esm. 02:31 Nikolai «не появились»: `player.addspell <EditorID>` ran and added
    nothing — the console wants the FormID. TES4 layout: a record header is 20 bytes (type, data size, flags, FormID, version), a group
    header 20 bytes (GRUP, size with header, label, type, stamp); subrecords are type + 2-byte size; flag 0x40000 = zlib data."""
    import struct
    import zlib
    data = ESM.read_bytes()
    out, pos = {}, 0

    def walk(pos, end):
        while pos < end:
            typ = data[pos:pos + 4]
            size = struct.unpack_from("<I", data, pos + 4)[0]
            if typ == b"GRUP":
                walk(pos + 20, pos + size)
                pos += size
                continue
            flags, form = struct.unpack_from("<II", data, pos + 8)
            body = data[pos + 20:pos + 20 + size]
            if typ == b"SPEL":
                if flags & 0x40000:
                    body = zlib.decompress(body[4:])
                p = 0
                while p + 6 <= len(body):
                    st, sz = body[p:p + 4], struct.unpack_from("<H", body, p + 4)[0]
                    if st == b"EDID":
                        out[body[p + 6:p + 6 + sz].rstrip(b"\0").decode("latin-1")] = form
                        break
                    p += 6 + sz
            pos += 20 + size

    walk(0, len(data))
    return out


def main():
    spells = sorted({Path(line.strip()).stem for line in ASSETS.read_text(encoding="utf-8").splitlines()
                     if "Forms/magic/spell/Standard" in line})
    ids = spell_form_ids()
    chosen = []
    for effect, fragment in EFFECTS.items():
        pattern = re.compile(r"^Standard" + fragment + r"(?![a-z])")
        found = sorted((s for s in spells if pattern.search(s)), key=rank)
        chosen.append((effect, found[0] if found else None))
    for effect, spell in chosen:
        form = ids.get(spell) if spell else None
        print(f"{effect:16} {spell or '-- none'} {form and format(form, '08X') or '-- no FormID'}")
    if "--send" in sys.argv:
        for _, spell in chosen:
            if spell and ids.get(spell) is not None:
                out = subprocess.run([sys.executable, "-B", "-I", "-X", "utf8", str(CALL), "kcscmd",
                                      f"player.addspell {ids[spell]:08X}"],
                                     capture_output=True, text=True, encoding="utf-8").stdout.strip()
                print(out)


if __name__ == "__main__":
    main()
