"""The numbers of the old core in the running game: what a mod has written into its game settings, is it what the game counts with? [TESTED: 2026-12-24 09:52, 31 settings of 31 ·
testcases/reports/2026-12-24_komp180_tour.md]

  komp_settings_live.py file <name> ...          without the game: where the setting stands in the game file and the value the file gives it
  komp_settings_live.py live <pid> <name> ...    the value in the running game, read from outside, nothing is written and nothing is asked of the game
  komp_settings_live.py mods [<pid>]             every setting that a plugin of the installed pack brings: the last word of the load order beside the value in the game.
                                                 Exit 1 when one differs

A setting of the core is an object with its value and right behind it a pointer to its name, 8 bytes each. The name decides the kind: f, i, b, s. The file holds
the name once, the objects are found by the pointer to it. A setting the file does not know is one the core never asks for: a plugin may bring it, nothing reads it.
"""
from pathlib import Path
import runpy
import struct
import subprocess
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path.insert(0, str(HERE))
ROOT = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered")
EXE = ROOT / "Binaries/Win64/OblivionRemastered-Win64-Shipping.exe"
DATA = ROOT / "Content/Dev/ObvData/Data"


def number(name, raw):
    kind = name[0].lower()
    if kind == "f":
        return round(struct.unpack("<f", raw[:4])[0], 5)
    if kind == "i":
        return struct.unpack("<i", raw[:4])[0]
    return raw[0] if kind == "b" else raw.hex()


class Names:
    """Where the names stand in the file."""

    def __init__(self, exe):
        self.exe, self.raw = exe, bytes(exe.data)
        pe = struct.unpack_from("<I", self.raw, 0x3c)[0]
        self.image = struct.unpack_from("<Q", self.raw, pe + 24 + 24)[0]

    def rva(self, offset):
        for va, size, raw in self.exe.sections:
            if raw <= offset < raw + size:
                return va + offset - raw
        return None

    def find(self, name):
        """Every place of the name as a whole word, in any case of its letters as the file has it."""
        want, at, out = name.encode() + b"\0", -1, []
        while (at := self.raw.find(want, at + 1)) >= 0:
            if self.raw[at - 1] == 0:
                out.append(self.rva(at))
        return [x for x in out if x]


def pointers(block, begin, wanted):
    """The places of the block that hold one of the wanted numbers, 8 bytes, aligned."""
    a = np.frombuffer(block[:len(block) // 8 * 8], np.uint64)
    hits = np.nonzero(np.isin(a, np.array(sorted(wanted), np.uint64)))[0]
    return [(begin + int(i) * 8, int(a[i])) for i in hits]


def in_file(names, wanted):
    found, places = {}, {n: names.find(n) for n in wanted}
    back = {names.image + r: n for n, rs in places.items() for r in rs}
    for va, size, raw in names.exe.sections:
        for at, value in pointers(names.raw[raw:raw + size], va, back) if back else []:
            offset = raw + at - va
            found.setdefault(back[value], []).append((at, number(back[value], names.raw[offset - 8:offset])))
    return places, found


def limits(game):
    """The five limits of enchanting are built at the start on the heap, the table of six pointers at 9481C80 leads to them, research 200."""
    for at in struct.unpack("<6Q", game.read(game.base + 0x9481C80, 48)):
        raw = game.read(at, 16) if at else b""
        if len(raw) == 16:
            name = game.read(struct.unpack_from("<Q", raw, 8)[0], 64).split(b"\0")[0].decode("ascii", "replace")
            yield name, (at - game.base, number(name or "f", raw[:8]))


def in_game(game, names, wanted):
    places = {n: names.find(n) for n in wanted}
    back, found = {game.base + r: n for n, rs in places.items() for r in rs}, {}
    code = {va for va, _, _ in names.exe.code}
    for va, size, _ in names.exe.sections:
        if va in code or not back:
            continue
        for start in range(0, size, 1 << 24):
            block = game.read(game.base + va + start, min(1 << 24, size - start))
            for at, value in pointers(block, va + start, back):
                found.setdefault(back[value], []).append((at, number(back[value], game.read(game.base + at - 8, 8))))
    for name, row in limits(game):
        if name in wanted and name not in found:
            found[name] = [row]
    return places, found


def settings_of_the_pack():
    """{name: (value, plugin)} by the load order, the last one wins, and what the game's own files say."""
    file = runpy.run_path(str(KUMM / ".work/ft_046/tools/pack050/plugin_file.py"))
    order = [x.strip() for x in (DATA / "Plugins.txt").read_text("utf-8-sig").splitlines() if x.strip() and x[0] != "#"]
    last, own = {}, {}
    for name in order:
        path = DATA / name
        if not path.exists():
            continue
        for r in file["walk"](path.read_bytes(), name):
            if r.tag == b"GMST":
                d = {t: v for t, v, _ in file["fields"](r.body)}
                key = d[b"EDID"].rstrip(b"\0").decode("cp1251")
                if key[0].lower() in "fib":
                    stock = name.lower().startswith(("oblivion.esm", "altar", "dlc", "knights"))
                    (own if stock else last)[key] = (number(key, d[b"DATA"].ljust(4, b"\0")), name)
    return last, own


def running():
    """The number of the only running game."""
    out = subprocess.run(["tasklist", "/NH", "/FO", "CSV", "/FI", "IMAGENAME eq " + EXE.name], capture_output=True, text=True, errors="replace").stdout
    rows = [r.split('","') for r in out.splitlines() if EXE.name in r]
    assert len(rows) == 1, f"{len(rows)} games run"
    return int(rows[0][1])


def main(step, *rest):
    from komp_exe_refs import Exe
    names = Names(Exe(str(EXE)))
    if step == "file":
        places, found = in_file(names, rest)
        for n in rest:
            print(n, "name at", [hex(x) for x in places[n]], "objects", [(hex(a), v) for a, v in found.get(n, [])])
        return 0
    from komp_exe_live import Game
    game = Game(int(rest[0]) if rest else running())
    if step == "live":
        places, found = in_game(game, names, rest[1:])
        for n in rest[1:]:
            print(n, "name at", [hex(x) for x in places[n]], "objects", [(hex(a), v) for a, v in found.get(n, [])])
        return 0
    last, own = settings_of_the_pack()
    places, found = in_game(game, names, last)
    bad = 0
    for n, (value, plugin) in sorted(last.items(), key=lambda x: (x[1][1], x[0])):
        seen = [v for _, v in found.get(n, [])]
        good = bool(seen) and all(v == value for v in seen)
        bad += not good
        why = "" if good else "the game has no such setting" if not places[n] else "no object" if not seen else ""
        print("PASS" if good else "FAIL", plugin, n, "wanted", value, "in the game", seen, "of the game itself", own.get(n, ("-",))[0], why)
    print("SETTINGS", len(last), "of the pack, not as wanted:", bad)
    return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) < (2 if sys.argv[1:] == ["mods"] else 3) or sys.argv[1] not in ("file", "live", "mods"):
        raise SystemExit(__doc__)
    raise SystemExit(main(*sys.argv[1:]))
