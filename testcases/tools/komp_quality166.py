"""Read the desktop GraphicsQuality table and extracted UE scalability layers.

Run from KUMM after extracting the installed files described in plan 166.
This is a read-only inventory. It never writes to the game.
"""
import json
from pathlib import Path
import sys
import ast

ROOT = Path(__file__).resolve().parents[2]
PACK = ROOT.parent / "OblivionRemastered"
LAYERS = ("Base", "Default", "Windows")


def prop(row, key):
    value, = (item["Value"] for item in row if item["Name"] == key)
    return value


def selectors(path):
    rows = json.loads(path.read_bytes())["Exports"][0]["Data"][0]["Value"]
    groups = {}
    alternates = {}
    presets = []
    for index, row in enumerate(rows):
        fields = row["Value"]
        mask = prop(fields, "PlatformFlag")
        if mask & 1 and prop(fields, "Type") == "Preset":
            for item in prop(prop(fields, "PresetProperties"), "Presets"):
                presets.append([prop(x["Value"], "ConsoleCommand")
                                for x in prop(item["Value"], "Commands")])
        if prop(fields, "Type") != "Step" or prop(fields, "SubType") != "Quality":
            continue
        steps = prop(prop(fields, "StepProperties"), "Steps")
        commands = [prop(prop(x["Value"], "Command"), "ConsoleCommand") for x in steps]
        name = commands[0].split()[0].split(".")[-1]
        if not mask & 1:
            if mask != 224 or name in alternates:
                raise ValueError(f"Unexpected alternative for {name}")
            alternates[name] = dict(row=index, mask=mask, commands=commands,
                                    label=prop(steps[0]["Value"], "Label"),
                                    first_mask=prop(steps[0]["Value"], "PlatformFlag"))
            continue
        if name in groups or commands != [f"Altar.GraphicsOptions.{name} {i}" for i in range(4)]:
            raise ValueError(f"Unexpected desktop steps {commands}")
        groups[name] = dict(title=prop(fields, "Name").strip().split("_")[-1],
                            commands=commands, row=index, mask=mask)
    if groups.keys() != alternates.keys():
        raise ValueError("Missing or extra alternate row")
    for name, group in groups.items():
        alt = alternates[name]
        expected = [f"Altar.GraphicsOptions.{name} 4", *group["commands"]]
        if alt["commands"] != expected or not alt["label"].endswith("_GraphicOptionLowest"):
            raise ValueError(f"Check minimum command for {name}")
        group["alternate"] = alt
    if len(groups) != 10 or len(presets) != 5 or presets[4]:
        raise ValueError("Check desktop custom preset and group count")
    for i, commands in enumerate(presets[:4]):
        if sorted(commands) != sorted(r["commands"][i] for r in groups.values()):
            raise ValueError(f"Preset {i} differs from individual steps")
    return groups


def assignments(folder):
    # The last scalar assignment wins within one group and level. Never
    # propagate values between levels, or silently interpret array directives.
    result = {}
    for layer in LAYERS:
        file = folder / (layer + "Scalability.ini")
        section = ""
        for i, line in enumerate(file.read_text(encoding="utf-8-sig").splitlines(), 1):
            line = line.partition(";")[0].strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("[") and line.endswith("]"):
                section = line[1:-1]
                continue
            if "@" not in section:
                continue
            group, level = section.split("@")
            key, raw = map(str.strip, line.split("=", 1))
            if level not in ("0", "1", "2", "3", "Cine") or key[0] in "+-.!":
                raise ValueError(f"Check {file.name}:{i}")
            value = float(raw.rstrip("fF"))
            row = result.setdefault((group, key.lower()), dict(group=group, key=key, levels={}))
            row["levels"][level] = dict(value=value, source=f"{layer}:{i}")
    return result


def inventory(folder, table):
    groups = selectors(table)
    rows = assignments(folder)
    source = (PACK / "tools/pack050/graphics_sliders.py").read_text(encoding="utf8")
    controls, = (ast.literal_eval(node.value) for node in ast.parse(source).body
                 if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "CONTROLS")
    for name, lo, hi, *_ in controls:
        row, = (r for (group, k), r in rows.items() if k == name.lower() and group in groups)
        row["slider"] = [lo, hi]
    for row in rows.values():
        values = [row["levels"].get(str(i), {}).get("value") for i in range(4)]
        row["values"] = values
        row["varies"] = len(set(values) - {None}) > 1
    return dict(groups=groups, rows=list(rows.values()))


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv)>1 else ROOT / ".work/sprintfov"
    table = Path(sys.argv[2]) if len(sys.argv)>2 else ROOT / ".work/graphics257/DT_Modern_Settings_GraphicsQuality.json"
    print(json.dumps(inventory(folder, table), ensure_ascii=False))
