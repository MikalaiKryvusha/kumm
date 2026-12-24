"""Is a name a cell or a world of Oblivion.esm? komp_cells.py <name> ...   One pass over the file, once by hand."""
import re
import sys

raw = open("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm", "rb").read()
for name in sys.argv[1:]:
    word = name.encode("ascii") + bytes(1)
    found = []
    for m in re.finditer(re.escape(b"EDID" + len(word).to_bytes(2, "little") + word), raw):
        head = raw[m.start() - 20:m.start()]
        found.append((head[:4].decode("latin1"), hex(int.from_bytes(head[12:16], "little"))))
    print(name, found or "NOT THERE")
