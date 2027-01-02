"""The parameters of cooked materials of Oblivion Remastered, one in a line, so that two of them can be laid beside one another.

komp_material_numbers.py <file.uasset> ...            parent, blend mode and every parameter of each
komp_material_numbers.py diff <file.uasset> ...       only the parameters that are not the same in all of them

The files come from `retoc-5.8 to-legacy --no-shaders --filter <name>`, komp_cooked_read.py does the reading. A material instance holds only what it changes, the rest
stands in its parent: ask the parent too.
[NOT-TESTED] by a case set. First use: the shadow of the lids over the eyes, KUMM bug 359.
"""
from pathlib import Path
import re
import subprocess as sp
import sys

READER = Path(__file__).with_name("komp_cooked_read.py")
KINDS = ("ScalarParameterValues", "VectorParameterValues", "DoubleVectorParameterValues", "TextureParameterValues", "StaticSwitchParameters")
HEAD = ("Parent", "BlendMode", "ShadingModel", "TwoSided", "OpacityMaskClipValue", "bHasStaticPermutationResource")


def numbers(path):
    """{name: value} of one material, the head of it under names with a point before them."""
    text = sp.run([sys.executable, "-B", "-X", "utf8", str(READER), path], capture_output=True, text=True, encoding="utf8").stdout
    out, name, value = {}, None, None
    for raw in text.splitlines():
        row = re.match(r"\s*(\w+) =\s*(.*)$", raw)
        if "STOP" in raw:
            out[".STOP"] = raw.strip()
        if not row:
            if re.match(r"\s*(ParameterValue|Value):?\s*$", raw):
                value = {}
            continue
        key, said = row.groups()
        if key in HEAD:
            out.setdefault("." + key, said)
        elif key == "Name":
            # A static switch names its value before its name, the others behind it.
            name = said
            if value is not None and name not in out:
                out[name], value = value, None
        elif key in ("ParameterValue", "Value") and said:
            if key == "Value":
                value = said
            else:
                out[name] = said
        elif key in "RGBA" and isinstance(value, dict):
            value[key] = said
            if key == "A":
                out[name], value = tuple(value.values()), None
    return out


def main(words):
    only_diff = words[:1] == ["diff"]
    files = words[only_diff:]
    if not files:
        raise SystemExit(__doc__)
    read = {Path(f).stem: numbers(f) for f in files}
    if not only_diff:
        for stem, values in read.items():
            print("##", stem)
            for name, value in values.items():
                print(f"   {name} = {value}")
        return
    for name in sorted(set().union(*read.values())):
        said = [str(values.get(name, "-")) for values in read.values()]
        if len(set(said)) > 1:
            print(f"{name}: " + " · ".join(f"{stem} {v}" for stem, v in zip(read, said)))


if __name__ == "__main__":
    main(sys.argv[1:])
