"""How deep did every thread of a dump ever use its stack? hang_stack_room.py <dump> [<OblivionPerfFix-crash.txt for the thread names>]

Windows moves the limit of a stack down when a thread goes deeper and never moves it back, so base minus limit is the deepest use so far.
A thread with nothing left has run over its stack. Why: a report on the web says the NVIDIA shader compiler runs over the stack of a small worker
thread and the driver then answers «out of memory», and our hang of 23 December has the same answer (bugs/202_komp_load_hang.md).
Reads the thread blocks that tools/hang_dump.py saves (process and thread data), cdb of WinDbg does the reading.
Trigger: by hand on a dump. Work: one line per thread. Read both dumps of that hang, results in the bug. [NOT-TESTED] on a stack that really ran over
"""
import re
import subprocess
import sys

CDB = r"C:\Program Files\WindowsApps\Microsoft.WinDbg_1.2612.1001.0_x64__8wekyb3d8bbwe\amd64\cdb.exe"
WIDE = "PSOPre|D3D Back|Worker|GameThread|RHI|Render"


def main(argv):
    names = {}
    if len(argv) > 2:
        for line in open(argv[2], encoding="utf-8", errors="replace"):
            m = re.match(r"T (\d+) (.*?) p-?\d+ ", line) or re.match(r"(?:game )?thread (\d+) (.*?), priority", line)
            if m:
                names.setdefault(int(m[1]), m[2].strip())
    ask = '~*e .printf "ROOM %x %p %p %p\\n", @$tid, poi(@$teb+8), poi(@$teb+10), poi(@$teb+1478); q'
    text = subprocess.run([CDB, "-z", argv[1], "-c", ask], capture_output=True, text=True, errors="replace").stdout
    rows = []
    for tid, base, limit, bottom in re.findall(r"ROOM (\w+) ([\w`]+) ([\w`]+) ([\w`]+)", text):
        b, l, d = (int(x.replace("`", ""), 16) for x in (base, limit, bottom))
        rows.append((names.get(int(tid, 16), "?"), int(tid, 16), (b - d) // 1024, (b - l) // 1024, (l - d) // 1024))
    print(len(rows), "threads, sizes in KB")
    line = "{:<30} tid {:>6}  reserved {:>6}  deepest {:>6}  left {:>6}"
    print("the least room left")
    for r in sorted(rows, key=lambda r: r[4])[:10]:
        print(line.format(*r))
    print("the engine's workers")
    for r in sorted(rows):
        if re.search(WIDE, r[0]):
            print(line.format(*r))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv)
