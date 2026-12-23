"""Weight, price and damage of weapons in Oblivion.esm of the installed game: komp_weapon_numbers.py <regex on the editor id>. Read only. [TESTED: 2026-12-24 · 62 for the daedric claymore as on the still of the inventory · testcases/reports/2026-12-24_komp045_look1.md]"""
from pathlib import Path
import re
import runpy
import struct
import sys

S = runpy.run_path("D:/work/ai_sandbox/KUMM/.work/ft_045/tools/pack050/staves.py")
F = S["FILE"]
raw = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm").read_bytes()
at = 20 + struct.unpack_from("<I", raw, 4)[0]
first = raw[:at]
while at < len(raw):
    size, label = struct.unpack_from("<I4s", raw, at + 4)
    if label == b"WEAP":
        for r in F["walk"](first + raw[at:at + size], "Oblivion.esm"):
            name = S["text"](r.body)
            if re.search(sys.argv[1], name):
                kind, speed, reach, flags, value, health, weight, damage = struct.unpack("<IffIIIfH", next(v for t, v, _ in F["fields"](r.body) if t == b"DATA"))
                print(f"{name:26} weight {weight:5.1f}  price {value:5}  damage {damage}")
    at += size
