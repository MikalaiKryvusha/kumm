"""Who names an asset of Oblivion Remastered, and what an asset itself needs, out of the header of the game's archive. Reads only.

komp_who_names.py <path below Content, or its beginning> ...      who imports it
komp_who_names.py "<<path>" ...                                   with a < before the path: what it imports itself

The header of the archive holds the list of imports of all 433666 packages, so the answer takes seconds and no unpacking. The first run asks retoc for the header and
for the list of paths, about 110 MB in .work/who_names, delete the folder when done.
GAP: soft references are not in it. The forms name their blueprint, mesh and physics that way: a form «names 0». [NOT-TESTED] by a case set. Its answers about the skeletons stand in ideas/oblivion/nexus-5672.md.
"""
from pathlib import Path
import struct
import subprocess as sp
import sys

RETOC = "D:/work/ai_sandbox/_tools/retoc-5.8/retoc.exe"
UTOC = "D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Paks/OblivionRemastered-Windows.utoc"
CACHE = Path(__file__).resolve().parents[2] / ".work/who_names"
VERSION, ENTRY = 3, 16                  # of the header, UE 5.3: an entry is two views of 8 bytes, the imports first


def prepare():
    CACHE.mkdir(parents=True, exist_ok=True)
    names, head = CACHE / "list.txt", CACHE / "header.bin"
    if not names.exists():
        with names.open("wb") as f:
            sp.run([RETOC, "list", "--path", UTOC], check=True, stdout=f)
    paths, chunk = {}, None
    for line in names.open(encoding="utf8"):
        cells = line.split(None, 3)
        if len(cells) == 4 and cells[2] == "ExportBundleData":
            paths[int.from_bytes(bytes.fromhex(cells[1][:16]), "little")] = cells[3].split("/Content/")[-1].strip()
        elif len(cells) > 2 and cells[2] == "ContainerHeader":
            chunk = cells[1]
    if not head.exists():
        sp.run([RETOC, "get", UTOC, chunk, head], check=True)
    return paths, head.read_bytes()


def store(data):
    """{number of a package: the numbers it imports}"""
    _, version, _ = struct.unpack_from("<IIQ", data, 0)
    if version != VERSION:
        raise SystemExit(f"the header has version {version}, this reader knows {VERSION}")
    count, = struct.unpack_from("<I", data, 16)
    ids = struct.unpack_from(f"<{count}Q", data, 20)
    base, out = 24 + 8 * count, {}
    for i, number in enumerate(ids):
        at = base + ENTRY * i
        n, off = struct.unpack_from("<II", data, at)
        out[number] = struct.unpack_from(f"<{n}Q", data, at + off) if n else ()
    return out


def main(*wanted):
    paths, data = prepare()
    imports, users = store(data), {}
    for number, needs in imports.items():
        for x in needs:
            users.setdefault(x, []).append(number)
    for want in wanted:
        own, start = want.startswith("<"), want.lstrip("<").lower()
        for number, path in sorted(paths.items(), key=lambda p: p[1]):
            if path.lower().startswith(start):
                found = sorted(paths.get(x, hex(x)) for x in (imports.get(number, ()) if own else users.get(number, ())))
                print("##", path, "needs" if own else "is named by", len(found))
                print("".join(f"   {x}\n" for x in found[:40]), end="")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
