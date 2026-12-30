"""The compiler of Bethesda as a program: texts of Oblivion scripts in, the bytes the Construction Set makes out. [TESTED: 2026-12-30 · 88 scripts of the game equal, 3 of ours · testcases/reports/2026-12-30_coord063.md]

  with Editor("Oblivion.esm") as cs:            opens the set with the Extender on the screen, about half a minute
      ok, code, refs, variables = cs.compile(text)
  python -B -I -X utf8 cs_compile.py game 60    60 scripts of the game through both compilers, against each other and against the game
  python -B -I -X utf8 cs_compile.py file PLUGIN SCRIPT.txt ...    our texts through both, PLUGIN lies in the Data folder of the set
  python -B -I -X utf8 cs_compile.py plugin PATH.esp [OUT]    every script a plugin carries, its bytes against those the set makes from its text.
                                                        The plugin is copied to the set, its masters have to lie in the Data folder there

Direct3D 9 makes no device on a hidden desktop, the set falls there at 0040615B, and the Extender refuses a d3d9.dll beside it. So it stands on
the screen. The set stands in D:/work/_devtools/oblivion_construction_set/cs, it has its own copy of Oblivion.esm and never sees the folder of the game.
The Extender loads the plugin at the start, settings [BGSEE::Startup] of its ini. Then a script form of the game is lent: SetText and the compile call of the
set, the same two the Extender itself uses (its source, EditorAPI/Script.cpp), are called by a thread in the set, and the form is read back.
Nothing is saved, the set is ended by its process number. Addresses belong to TESConstructionSet.exe 1.2.404 and to nothing else, so its digest is asked."""
import ctypes as ct
import ctypes.wintypes as wt
import hashlib
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import komp_hidden            # its run() starts a program on a desktop named to it, the visible one is called Default
import obscript

HOME = Path("D:/work/_devtools/oblivion_construction_set/cs")
SETS = {"c64f444432fdecfd280dcc4a2990a21c7e56a974ddd7845b297db029a4f16dcb": "Bethesda", "a6d91db74a96d1268a1fc5c4b2efdbe81b0da52fc341b9a7c838557a5a337e30": "Extender"}
INI, LOG = HOME/"Data/OBSE/Plugins/Construction Set Extender.ini", HOME/"Construction Set Extender.log"
LOOKUP, SETTEXT, COMPILE, COMPILER = 0x00495F20, 0x004FC6C0, 0x00503450, 0x00A0B128
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
MINE = Path.home()/"Documents/My Games/oblivion"        # the owner's settings of the old game and its editor, a start deletes and writes there
LENT = "ABCDummyScript"         # any script form will do, the first one found of the names below is taken
kernel, user = ct.WinDLL("kernel32", use_last_error=True), ct.WinDLL("user32", use_last_error=True)
kernel.OpenProcess.restype = kernel.VirtualAllocEx.restype = kernel.CreateRemoteThread.restype = ct.c_void_p
kernel.VirtualAllocEx.argtypes = [ct.c_void_p, ct.c_void_p, ct.c_size_t, wt.DWORD, wt.DWORD]
kernel.WriteProcessMemory.argtypes = kernel.ReadProcessMemory.argtypes = [ct.c_void_p, ct.c_void_p, ct.c_void_p, ct.c_size_t, ct.c_void_p]
kernel.CreateRemoteThread.argtypes = [ct.c_void_p, ct.c_void_p, ct.c_size_t, ct.c_void_p, ct.c_void_p, wt.DWORD, ct.c_void_p]
kernel.WaitForSingleObject.argtypes, kernel.TerminateProcess.argtypes, kernel.CloseHandle.argtypes = [ct.c_void_p, wt.DWORD], [ct.c_void_p, wt.UINT], [ct.c_void_p]
user.EnumWindows.argtypes, user.GetWindowThreadProcessId.argtypes = [ct.c_void_p, wt.LPARAM], [wt.HWND, ct.POINTER(wt.DWORD)]
user.GetWindowTextW.argtypes, user.GetClassNameW.argtypes = [wt.HWND, wt.LPWSTR, ct.c_int], [wt.HWND, wt.LPWSTR, ct.c_int]


class EditorError(RuntimeError):
    """The set does not stand, or it answered something else than expected."""


def running():
    table = subprocess.run(["tasklist", "/NH", "/FO", "CSV", "/FI", "IMAGENAME eq TESConstructionSet.exe"], capture_output=True).stdout
    return [int(row.split(b'","')[1]) for row in table.splitlines() if row.lower().startswith(b'"tesconstr')]


class Editor:
    def __init__(self, plugin="Oblivion.esm", seconds=180):
        self.plugin, self.seconds, self.process = plugin, seconds, None

    def __enter__(self):
        if hashlib.sha256((HOME/"TESConstructionSet.exe").read_bytes()).hexdigest() not in SETS:
            raise EditorError("another TESConstructionSet.exe, the addresses of this tool do not fit it")
        if not (HOME/"Data"/self.plugin).is_file():
            raise EditorError(f"{self.plugin} is not in {HOME/'Data'}")
        if running():
            raise EditorError(f"a Construction Set runs already: {running()}")
        self.settings()
        self.kept = {f.name: (f.read_bytes(), f.stat().st_mtime_ns) for f in MINE.glob("*") if f.is_file()} if MINE.is_dir() else {}
        self.stamp = LOG.stat().st_mtime if LOG.exists() else 0
        here = os.getcwd()
        os.chdir(HOME)
        try:
            code = komp_hidden.run(HOME/"loader.txt", [str(HOME/"obse_loader.exe"), "-editor", "-notimeout"], name="Default")
        finally:
            os.chdir(here)
        end = time.monotonic() + self.seconds
        while not running():
            if time.monotonic() > end:
                raise EditorError(f"the loader ended with {code}, no set: {(HOME/'loader.txt').read_text('utf8', 'replace')[-300:]}")
            time.sleep(0.3)
        self.pid = running()[0]
        try:
            self.process = kernel.OpenProcess(0x1FFFFF, False, self.pid)
            while not self.ready():
                if "The editor crashed" in self.log():
                    raise EditorError(f"the set crashed at its start, log: {self.log()[-700:]}")
                if time.monotonic() > end or kernel.WaitForSingleObject(self.process, 0) == 0:
                    raise EditorError(f"the set did not get ready, windows: {self.windows()}, log: {self.log()[-400:]}")
                time.sleep(0.5)
            self.page = kernel.VirtualAllocEx(self.process, None, 0x20000, 0x3000, 0x40)
            self.form = next((f for f in map(self.lookup, (LENT, "GenericLoreScript", "SE09GardenObeliskScript", "MS14Script")) if f), None)
            self.form = self.form or self.any_script()
        except BaseException:
            self.__exit__(None, None, None)
            raise
        return self

    def __exit__(self, *_):
        if self.process:
            kernel.TerminateProcess(self.process, 0)
            kernel.WaitForSingleObject(self.process, 10000)
            kernel.CloseHandle(self.process)
            self.process = None
        self.put_back()

    def put_back(self):
        """The files of the owner as they were before the start. A file the set has added is his no more than ours, it goes."""
        for f in [f for f in MINE.glob("*") if f.is_file() and f.name not in self.kept]:
            f.unlink()
        for name, (data, when) in self.kept.items():
            f = MINE/name
            if not f.is_file() or f.read_bytes() != data:
                f.write_bytes(data)
            os.utime(f, ns=(when, when))

    def settings(self):
        """Only the section [BGSEE::Startup] is ours, every other line of the file stays."""
        text = INI.read_text("cp1252") if INI.exists() else ""
        text = re.sub(r"(?ms)^\[BGSEE::Startup\].*?(?=^\[|\Z)", "", text)
        INI.write_text(text.rstrip() + f"\n\n[BGSEE::Startup]\nLoadPlugin=1\nPluginName={self.plugin}\nOpenScriptWindow=0\nScriptEditorID=\nSetWorkspace=0\nWorkspacePath=\n", "cp1252")

    def log(self):
        return LOG.read_text("cp1252", "replace") if LOG.exists() and LOG.stat().st_mtime > self.stamp else ""

    def ready(self):
        return "Extender Initialized!" in self.log() or "Set Extender Initialized" in self.log()

    def windows(self):
        """Titles of the windows of the set, a question of it stands among them as #32770."""
        found = []

        def each(window, _):
            owner = wt.DWORD()
            user.GetWindowThreadProcessId(window, ct.byref(owner))
            title, kind = ct.create_unicode_buffer(200), ct.create_unicode_buffer(80)
            user.GetWindowTextW(window, title, 200)
            user.GetClassNameW(window, kind, 80)
            if owner.value == self.pid and user.IsWindowVisible(window) and title.value:
                found.append((kind.value, title.value))
            return True
        call = ct.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)(each)
        user.EnumWindows(call, 0)
        return found

    def read(self, at, size):
        out = ct.create_string_buffer(size)
        if size and not kernel.ReadProcessMemory(self.process, at, out, size, None):
            raise ct.WinError(ct.get_last_error())
        return out.raw

    def number(self, at):
        return struct.unpack("<I", self.read(at, 4))[0]

    def words(self, at):
        """A zero-ended text."""
        out = b""
        while at and b"\0" not in out and len(out) < 0x20000:
            out += self.read(at + len(out), min(256, 0x1000 - (at + len(out)) % 0x1000))
        return out.split(b"\0")[0]

    def put(self, data, at):
        if not kernel.WriteProcessMemory(self.process, self.page + at, data, len(data), None):
            raise ct.WinError(ct.get_last_error())
        return self.page + at

    def call(self, address, *values, this=None):
        """One function of the set by a thread of its own. cdecl without this, thiscall with it."""
        code = b"".join(b"\x68" + struct.pack("<I", v) for v in reversed(values))
        code += b"\xb9" + struct.pack("<I", this) if this is not None else b""
        code += b"\xb8" + struct.pack("<I", address) + b"\xff\xd0"
        code += b"\x83\xc4" + bytes([4 * len(values)]) if this is None else b""
        code += b"\xa3" + struct.pack("<I", self.page + 0x80) + b"\x31\xc0\xc2\x04\x00"      # the answer goes to the page
        self.put(bytes(4), 0x80)
        thread = kernel.CreateRemoteThread(self.process, None, 0, self.put(code, 0), None, 0, None)
        if not thread:
            raise ct.WinError(ct.get_last_error())
        done = kernel.WaitForSingleObject(thread, 20000)
        kernel.CloseHandle(thread)
        if done:
            raise EditorError(f"the call {address:08X} does not end, windows: {self.windows()}")
        return self.number(self.page + 0x80)

    def lookup(self, name):
        return self.call(LOOKUP, self.put(name.encode("cp1252") + b"\0", 0x100))

    def any_script(self):
        for _, fields in records_of(self.plugin if self.plugin == "Oblivion.esm" else "Oblivion.esm"):
            form = self.lookup(dict(fields)[b"EDID"][:-1].decode("cp1252"))
            if form:
                return form
        raise EditorError("no script is loaded")

    def chain(self, at):
        """The items of a list of the set: item and next."""
        while at:
            item, at = struct.unpack("<II", self.read(at, 8))
            if item:
                yield item

    def compile(self, text, kind=0, form=None):
        """(accepted, bytes, forms of the references or their names, {variable: (index, whole number)}). kind: 0 thing or person, 1 quest, 256 magic
        form: the script itself, when it is loaded. Its variables keep their numbers then, as they do when a person edits it."""
        if not form:
            form = self.form
            kernel.WriteProcessMemory(self.process, form + 0x30, struct.pack("<II", 0, kind), 8, None)  # the last number of a variable, the kind
        raw = "\r\n".join(text.replace("\r", "").split("\n")).encode("cp1252") + b"\0"
        self.call(SETTEXT, self.put(raw, 0x200), this=form)
        before = len(self.log())
        answer = self.call(COMPILE, form, 0, this=COMPILER) & 0xFF
        self.said = self.log()[before:]
        head = self.read(form, 0x54)
        length, data = struct.unpack_from("<I", head, 0x2C)[0], struct.unpack_from("<I", head, 0x3C)[0]
        code = self.read(data, length) if answer and data else b""
        refs = []
        for row in self.chain(form + 0x40):
            name, _, thing, number = struct.unpack("<IIII", self.read(row, 16))
            refs.append(self.number(thing + 0x0C) if thing else ("variable", number, self.words(name).decode("cp1252")))
        variables = {}
        for row in self.chain(form + 0x48):
            info = self.read(row, 0x20)
            variables[self.words(struct.unpack_from("<I", info, 0x18)[0]).decode("cp1252").lower()] = (struct.unpack_from("<I", info)[0], info[0x10])
        return bool(answer), code, refs, variables


def records_of(name):
    import test_obscript
    return test_obscript.records(name, (b"SCPT",))


def game(count):
    """Scripts our compiler reads, spread over the whole game: the set and our compiler have to agree on a text alone.

    A record of the game may number its variables otherwise, a script that was edited for years keeps the old numbers. That is told apart."""
    import test_obscript
    same, different, refused = test_obscript.compared()
    print(f"ours against the game: {len(same)} same, {len(different)} different, {sum(refused.values())} not read")
    keys = {row[0] for row in same}
    chosen = set(sorted(keys)[::max(1, len(keys) // count)][:count])
    names = test_obscript.editors("Oblivion.esm") | {"player": 0x14}
    rows = [(key, dict(fields)) for key, fields in records_of("Oblivion.esm") if key in chosen]
    bad, old, start = 0, 0, time.monotonic()
    with Editor() as cs:
        print(f"the set stands after {time.monotonic() - start:.0f} s")
        for key, d in rows:
            text = d[b"SCTX"].decode("cp1252")
            accepted, code, refs, variables = cs.compile(text, struct.unpack_from("<I", d[b"SCHR"], 16)[0])
            _, ours, _, lines, used = obscript.compile_script(text, names)
            old += code != d[b"SCDA"]
            if not (accepted and code == ours and refs == used):
                bad += 1
                at = next((i for i, (a, b) in enumerate(zip(code, ours)) if a != b), min(len(code), len(ours)))
                print(f"DIFFERENT {key:08X} {d[b'EDID'][:-1].decode()}: accepted {accepted}, at {at} of {len(code)}/{len(ours)}, {code[max(0, at-8):at+8]} against "
                      f"{ours[max(0, at-8):at+8]}, {refs} against {used}, {variables} against {lines}, {cs.said.strip()[-300:]}")
    print(f"{len(rows)} scripts through the set, {len(rows) - bad} equal to ours, {bad} different, {old} the game itself keeps otherwise, {time.monotonic() - start:.0f} s")
    return bad


def test_same_meaning():
    """The check itself has to say no: another thing behind the number, a byte that is no reference, another length."""
    a, b = b" r\x01\0 1 ==", b" r\x02\0 1 =="
    assert same_meaning(a, [7, 9], b, [9, 7]) and same_meaning(a, [7], a, [7])
    assert not same_meaning(a, [7, 9], b, [7, 9]) and not same_meaning(a, [7, 9], b" r\x02\0 2 ==", [9, 7]) and not same_meaning(a, [7], a + b" ", [7])


def files(plugin, paths):
    import test_obscript
    names = test_obscript.editors("Oblivion.esm") | {"player": 0x14}
    if plugin != "Oblivion.esm":
        test_obscript.DATA = HOME/"Data"
        names |= test_obscript.editors(plugin)
    bad = 0
    with Editor(plugin) as cs:
        for path in map(Path, paths):
            text = path.read_text("cp1252")
            accepted, code, refs, variables = cs.compile(text)
            try:
                _, ours, _, _, used = obscript.compile_script(text, names)
            except obscript.ScriptError as why:
                ours, used = b"", [str(why)]
            good = accepted and code == ours and refs == used
            bad += not good
            print(f"{'same' if good else 'DIFFERENT'} {path.name}: set {accepted} {len(code)} bytes {refs}, ours {len(ours)} bytes {used}")
            if not good:
                at = next((i for i, (a, b) in enumerate(zip(code, ours)) if a != b), min(len(code), len(ours)))
                print("  first difference at", at, code[max(0, at-12):at+16], ours[max(0, at-12):at+16], cs.said.strip()[-400:])
            path.with_suffix(".scda").write_bytes(code)
    return bad


def masters(path):
    raw = Path(path).read_bytes()
    size = struct.unpack_from("<I", raw, 4)[0]
    return [name.decode("cp1252") for name in re.findall(rb"MAST..([^\0]+)\0", raw[20:20+size], re.S)]


def same_meaning(one, refs, two, others):
    """Every byte that differs is the number of a reference, behind r, G or the opcode 1C, and both tables name the same thing for it."""
    if len(one) != len(two) or sorted(map(str, refs)) != sorted(map(str, others)):
        return False
    for i, (a, b) in enumerate(zip(one, two)):
        if a != b and not (i > 1 and (one[i-1:i] in (b"r", b"G") or one[i-2:i] == b"\x1c\0") and one[i+1] == two[i+1] == 0
                           and 0 < a <= len(refs) and 0 < b <= len(others) and refs[a-1] == others[b-1]):
            return False
    return True


def shown(reference):
    return f"{reference:08X}" if isinstance(reference, int) else f"variable {reference[1]}"


def plugin(path, out=None):
    """A number of a form in the file counts the masters of the file, a number in the set counts what is loaded there. With one row of masters they agree."""
    import shutil
    import test_obscript
    path = Path(path)
    for name in masters(path):
        if not (HOME/"Data"/name).is_file() and (GAME/name).is_file():
            shutil.copyfile(GAME/name, HOME/"Data"/name)            # the game is only read here
    missing = [name for name in masters(path) if not (HOME/"Data"/name).is_file()]
    if missing:
        raise EditorError(f"masters are missing in {HOME/'Data'}: {missing}")
    shutil.copyfile(path, HOME/"Data"/path.name)
    test_obscript.DATA = HOME/"Data"
    bad = done = 0
    try:
        with Editor(path.name) as cs:
            for key, fields in test_obscript.records(path.name, (b"SCPT",)):
                d = dict(fields)
                if b"SCTX" not in d:
                    continue
                name = d[b"EDID"][:-1].decode("cp1252")
                itself = cs.lookup(name)
                accepted, code, refs, variables = cs.compile(d[b"SCTX"].decode("cp1252"), struct.unpack_from("<I", d[b"SCHR"], 16)[0], itself)
                forms = [struct.unpack("<I", v)[0] if tag == b"SCRO" else ("variable", struct.unpack("<I", v)[0]) for tag, v in fields if tag in (b"SCRO", b"SCRV")]
                numbers = [struct.unpack_from("<I", v)[0] for tag, v in fields if tag == b"SLSD"]
                refs = [r if isinstance(r, int) else r[:2] for r in refs]
                old = d.get(b"SCDA", b"")
                exact = code == old and refs == forms
                good = accepted and same_meaning(code, refs, old, forms) and sorted(numbers) == sorted(n for n, _ in variables.values())
                if out:
                    Path(out).mkdir(parents=True, exist_ok=True)
                    (Path(out)/f"{name}.set.scda").write_bytes(code)
                    (Path(out)/f"{name}.plugin.scda").write_bytes(d.get(b"SCDA", b""))
                done, bad = done + 1, bad + (not good)
                print(f"{('same' if exact else 'same, other order of references') if good else 'DIFFERENT'} {key:08X} {name}: {len(code)} bytes, {len(refs)} references, {len(variables)} variables")
                if not good:
                    at = next((i for i, (a, b) in enumerate(zip(code, old)) if a != b), min(len(code), len(old)))
                    print(f"  accepted {accepted}, first difference at {at} of {len(code)}/{len(old)}: set {code[max(0, at-12):at+16]} plugin {old[max(0, at-12):at+16]}")
                    print(f"  references set {[shown(r) for r in refs]}\n    plugin {[shown(r) for r in forms]}")
                    print(f"  numbers of variables set {sorted((n, k) for k, (n, _) in variables.items())} plugin {numbers}")
                    print("  the set says:", cs.said.strip()[-500:])
    finally:
        (HOME/"Data"/path.name).unlink(missing_ok=True)
    print(f"{path.name}: {done} scripts, {bad} different")
    return bad


if __name__ == "__main__":
    test_same_meaning()
    if len(sys.argv) in (3, 4) and sys.argv[1] == "plugin":
        raise SystemExit(bool(plugin(*sys.argv[2:])))
    if len(sys.argv) == 3 and sys.argv[1] == "game":
        raise SystemExit(bool(game(int(sys.argv[2]))))
    if len(sys.argv) > 3 and sys.argv[1] == "file":
        raise SystemExit(bool(files(sys.argv[2], sys.argv[3:])))
    raise SystemExit(__doc__)
