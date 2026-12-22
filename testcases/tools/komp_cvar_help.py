"""Console variables of the installed game with the help text of its own executable. Reads only.

    python -B -X utf8 testcases/tools/komp_cvar_help.py <part of a name>... [--names]

A variable stands in the executable as UTF-16 text. So this answers without memory and without another engine version:
does this name exist here, and what does the developer say about its values. In this executable the help stands BEFORE
its name (seen on LightingMode, 23 December 2026), so the texts between the name before and this one are printed. A wrong
neighbour is possible: read it, do not parse it.
"""
import mmap
import re
import sys

EXE = "D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe"
TEXT = re.compile(rb"(?:[\x20-\x7e\n\r\t]\x00){4,}")
NAME = re.compile(r"[A-Za-z0-9_.]+")


def main(argv):
    names_only = "--names" in argv
    parts = [a for a in argv if a != "--names"]
    with open(EXE, "rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as m:
        seen = set()
        for part in parts:
            needle, at = part.encode("utf-16-le"), -1
            while (at := m.find(needle, at + 1)) >= 0:
                start = at
                while start >= 2 and 0x20 <= m[start - 2] < 0x7f and m[start - 1] == 0:
                    start -= 2
                name = TEXT.match(m, start)
                word = name.group().decode("utf-16-le") if name else ""
                if start in seen or not NAME.fullmatch(word):
                    continue
                seen.add(start)
                print(word)
                if names_only:
                    continue
                found = []
                for near in TEXT.finditer(m, max(0, start - 3000), start):
                    line = near.group().decode("utf-16-le")
                    if NAME.fullmatch(line):
                        found.clear()
                    elif " " in line:
                        found.append(line.strip())
                for line in found:
                    for row in line.splitlines():
                        print("   ", row)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv[1:])
