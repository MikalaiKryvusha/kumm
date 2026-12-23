"""Take the private text out of a small dump before a stranger gets it: minidump_clean.py <dump> <clean copy> [--drop-module <name>]... [--show]

What stays byte for byte: every thread with its registers and its stack pointers, the modules, the names of the threads, all numbers and
pointers in the memory ranges. What goes: every run of text (five letters or more, one byte, two byte and UTF-8 Cyrillic) in the memory ranges
that are no stack and no module, the environment of the process lies there. In the stacks and the modules only runs with a telling word go, --show prints what text is left
there, to be read by eye. The zone of the clock goes out of MiscInfo. --drop-module takes one entry out of the module list.
The size of the file and every offset stay. Exit 1 when a telling word is left anywhere outside the paths of the modules.
Trigger: by hand, before a dump leaves this computer. Work: one pass over a file of a few megabytes, a second or two.
[TESTED: 2026-12-23 · testcases/reports/2026-12-23_hang125_clean.md]
"""
import argparse
import os
from pathlib import Path
import re
import struct

BYTE = re.compile(rb"[\x20-\x7e]{5,}")
WIDE = re.compile(rb"(?:[\x20-\x7e]\x00|[\x00-\xff]\x04){5,}")
UTF8 = re.compile(rb"(?:[\xd0\xd1][\x80-\xbf]){4,}")
TELLING = re.compile("|".join(re.escape(w) for w in (
    *(os.environ[n] for n in ("USERNAME", "COMPUTERNAME") if os.environ.get(n)), "users\\", "users/", "ai_sandbox", "kumm", "claude", "anthropic", "openai", "codex",
    "token", "secret", "password", "api_key", "username", "userdomain", "userprofile", "computername", "logonserver", "path=", "appdata", "pm2",
    "remotellm", "tailscale", "parsec", "7656119")), re.I)


def text(run):
    for code in ("utf-16-le", "utf-8", "latin-1"):
        if code == "utf-16-le" and b"\x00" not in run and b"\x04" not in run:
            continue
        try:
            return run.decode(code)
        except UnicodeDecodeError:
            pass
    return ""


def wipe(data, start, end, telling_only):
    gone = 0
    for pattern in (WIDE, UTF8, BYTE):
        for m in list(pattern.finditer(data, start, end)):
            if telling_only and not TELLING.search(text(m.group())):
                continue
            data[m.start():m.end()] = bytes(m.end() - m.start())
            gone += 1
    return gone


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("dump", type=Path)
    parser.add_argument("clean", type=Path)
    parser.add_argument("--drop-module", action="append", default=[])
    parser.add_argument("--show", action="store_true")
    args = parser.parse_args()
    data = bytearray(args.dump.read_bytes())
    signature, _, count, directory = struct.unpack_from("<4sIII", data)
    assert signature == b"MDMP" and not args.clean.exists()
    streams = {}
    for n in range(count):
        kind, size, at = struct.unpack_from("<III", data, directory + 12 * n)
        if kind:
            streams[kind] = (size, at)
    assert not streams.keys() & {9, 10, 11, 12, 18, 19}, "a stream this tool does not know how to clean"

    stacks = {}
    at = streams[3][1]
    for n in range(struct.unpack_from("<I", data, at)[0]):
        fields = struct.unpack_from("<IIIIQQIIII", data, at + 4 + 48 * n)
        stacks[fields[5]] = (fields[7], fields[6])
    at = streams[5][1]
    ranges = [struct.unpack_from("<QII", data, at + 4 + 16 * n) for n in range(struct.unpack_from("<I", data, at)[0])]
    at = streams[4][1]
    images = [struct.unpack_from("<QI", data, at + 4 + 108 * n) for n in range(struct.unpack_from("<I", data, at)[0])]
    # The headers and the code of the modules lie in the ranges too. A debugger recognises a module by them, so there only telling runs go.
    inside = [r for r in ranges if any(base <= r[0] < base + size for base, size in images)]
    other = [(where, size) for start, size, where in ranges if start not in stacks and (start, size, where) not in inside]
    places = {(where, size) for where, size in stacks.values()}
    gone = sum(wipe(data, where, where + size, False) for where, size in other)
    in_stacks = sum(wipe(data, where, where + size, True) for where, size in places)
    in_images = sum(wipe(data, where, where + size, True) for _, size, where in inside)
    size, at = streams.get(15, (0, 0))
    zone = 0
    for m in list(WIDE.finditer(data, at, at + size)):
        # Only the build of Windows and of the debugger core stay, the names of the time zone say the country in the language of the user.
        if not re.match(r"[0-9]|dbgcore", text(m.group())):
            data[m.start():m.end()] = bytes(len(m.group()))
            zone += 1

    at, dropped = streams[4][1], []
    total = struct.unpack_from("<I", data, at)[0]
    n = 0
    while n < total:
        entry = at + 4 + 108 * n
        where = struct.unpack_from("<I", data, entry + 20)[0]
        length = struct.unpack_from("<I", data, where)[0]
        name = data[where + 4:where + 4 + length].decode("utf-16-le")
        if name.rsplit("\\", 1)[-1].lower() in {x.lower() for x in args.drop_module}:
            debug_size, debug = struct.unpack_from("<II", data, entry + 76)
            data[debug:debug + debug_size] = bytes(debug_size)
            data[where + 4:where + 4 + length] = bytes(length)
            last = at + 4 + 108 * (total - 1)
            data[entry:entry + 108] = data[last:last + 108]
            data[last:last + 108] = bytes(108)
            total -= 1
            struct.pack_into("<I", data, at, total)
            # The directory names the size of the stream, a debugger refuses a list whose length does not fit it.
            slot = next(directory + 12 * k for k in range(count) if struct.unpack_from("<I", data, directory + 12 * k)[0] == 4)
            struct.pack_into("<I", data, slot + 4, struct.unpack_from("<I", data, slot + 4)[0] - 108)
            dropped.append(name.rsplit("\\", 1)[-1])
            continue
        n += 1
    assert len(dropped) == len(args.drop_module), dropped

    left = []
    for pattern in (WIDE, UTF8, BYTE):
        for m in pattern.finditer(data):
            line = text(m.group())
            # Paths of modules and of their symbol files name our mods and the folders of other authors, nothing of this computer's user.
            if TELLING.search(line) and not re.search(r"\.(dll|pdb|bin|exe)$", line.strip(), re.I):
                left.append((hex(m.start()), line[:120]))
    args.clean.write_bytes(data)
    print(f"{args.dump.name}: {len(stacks)} threads, {len(ranges)} ranges, text taken out: {gone} runs of the heap, {in_stacks} of the stacks, {in_images} of the modules, {zone} of the clock,",
          "modules dropped", dropped or "none")
    if args.show:
        seen = set()
        for where, size in sorted(places):
            for pattern in (WIDE, UTF8, BYTE):
                seen |= {text(m.group()) for m in pattern.finditer(data, where, where + size)}
        print("text left in the stacks:", len(seen))
        for line in sorted(seen, key=len, reverse=True):
            if len(line) > 6:
                print("   ", line[:200])
    print("telling words left:", left or "none")
    raise SystemExit(1 if left else 0)


main()
