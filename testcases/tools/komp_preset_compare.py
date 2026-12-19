"""Compare the hero in the KOMP character editor with a KrinikOblivionCharacterSaver preset file (bug 199).

Input: the preset JSON path and the `kcspheno` line of the KompScene probe (tab-separated key=value fields).
Checks race, sex, age, the six assets and every morph, skin value and skin colour (float32 tolerance).
An asset present on the hero but absent from the file is reported as EXTRA: import leaves such a slot as it was.
Exit 0 on a match, 1 on any difference. Trigger: one call per check; work: one file and one line.
"""
import json
import sys

ASSETS = ("FaceBaseMesh", "Hair", "Beard", "Mustache", "EyeMaterial", "Eyebrows")
TOL = 1e-4


def parse(line):
    fields = dict(part.split("=", 1) for part in line.strip().split("\t") if "=" in part)
    hero = {"Race": fields.get("Race"), "Sex": int(fields.get("Sex", "-1")), "SenescenceLevel": float(fields.get("SenescenceLevel", "nan"))}
    for name in ASSETS:
        hero[name] = fields.get(name) or None
    for name in ("FaceMorphValuesMap", "SkinParametersMap"):
        hero[name] = {k: float(v) for k, v in (kv.split(":", 1) for kv in fields.get(name, "").split(";") if kv)}
    hero["SkinColorsMapL"] = {k: [float(x) for x in v.split(",")] for k, v in (kv.split(":", 1) for kv in fields.get("SkinColorsMapL", "").split(";") if kv)}
    return hero


def compare(preset, hero):
    diffs, extra = [], []
    for key in ("Race", "Sex"):
        if preset.get(key) != hero.get(key):
            diffs.append(f"{key}: file {preset.get(key)} hero {hero.get(key)}")
    if abs(float(preset.get("SenescenceLevel", 0)) - hero["SenescenceLevel"]) > 1e-3:
        diffs.append(f"SenescenceLevel: file {preset.get('SenescenceLevel')} hero {hero['SenescenceLevel']}")
    for name in ASSETS:
        want = preset.get(name)
        if want and want != hero[name]:
            diffs.append(f"{name}: file {want} hero {hero[name]}")
        elif not want and hero[name]:
            extra.append(f"{name}: hero keeps {hero[name]}")
    for name in ("FaceMorphValuesMap", "SkinParametersMap"):
        for key, value in preset.get(name, {}).items():
            got = hero[name].get(key)
            if got is None or abs(float(value) - got) > TOL:
                diffs.append(f"{name}.{key}: file {value} hero {got}")
    for key, value in preset.get("SkinColorsMapL", {}).items():
        got = hero["SkinColorsMapL"].get(key)
        want = [value[c] for c in ("R", "G", "B", "A")]
        if got is None or any(abs(a - b) > TOL for a, b in zip(want, got)):
            diffs.append(f"SkinColorsMapL.{key}: file {want} hero {got}")
    return diffs, extra


def main(argv):
    preset = json.load(open(argv[0], encoding="utf-8"))
    line = open(argv[1], encoding="utf-8").read() if len(argv) > 1 and argv[1] != "-" else sys.stdin.read()
    line = line.split("OK ", 1)[-1]
    hero = parse(line)
    diffs, extra = compare(preset, hero)
    counted = sum(len(preset.get(n, {})) for n in ("FaceMorphValuesMap", "SkinParametersMap", "SkinColorsMapL"))
    print(("MATCH" if not diffs else f"DIFF {len(diffs)}") + f" | {counted} values, race {preset.get('Race', '').split('.')[-1]}, sex {preset.get('Sex')}"
          + (f" | EXTRA {'; '.join(extra)}" if extra else ""))
    for d in diffs[:12]:
        print("  " + d)
    return 0 if not diffs else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
