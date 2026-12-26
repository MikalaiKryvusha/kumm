"""Launcher 0.6.0 after its first review: every state it left without a way out has one, and the refusals that protect a file stay.

    python -B -X utf8 komp060_ways_back.py <folder of the launcher sources> [case ...]

Made-up games of a few small files, the installer of the built EXE, one process per step. Findings I2, I3, M4, M5 and M7 of KUMM .work/review060/REPORT.md,
kept in plans/84_EPIC_launcher060.md. KOMP_LAUNCHER_EXE names another EXE, on 5a620b6 (SHA-256 bd647c7c) the cases marked «red before» fail.
[TESTED: 2026-12-26 · testcases/reports/2026-12-26_launcher060_repairs.md, red on bd647c7c]
"""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import runpy
import subprocess as sp
import sys
import tempfile

K = Path(__file__).resolve().parents[2]
T = Path(__file__).resolve().parent
ARGS = sys.argv[1:]
sys.argv = [str(T / "komp052_shared.py"), ARGS[0]]
S = runpy.run_path(sys.argv[0])
EXE = Path(os.environ.get("KOMP_LAUNCHER_EXE", S["APP"]))
OLD = K / ".work/updates/exe/0.5.6/KrinikOblivionLauncher_0.5.6.exe"
BIN = "OblivionRemastered/Binaries/Win64/"
INI = BIN + "OBSE/Plugins/Water.ini"
A, B, C = (S["MODS"] + n for n in ("A_P.pak", "B_P.pak", "C_P.pak"))
STOCK = S["DATA"] + "Stock.bsa"
S["FILES"].clear()
S["FILES"].update({A: (4096, False), B: (4096, False), C: (4096, False)})


def host(s, exe, bundle, mode, *more):
    r = sp.run([s.root / "host.exe", exe, s.root, bundle, mode, *more], cwd=s.home, env=s.env, capture_output=True, timeout=60)
    return r.returncode, " / ".join(r.stdout.decode("utf8", "replace").split("\n")).replace("\r", "").strip(" /"), r.stderr.decode("utf8", "replace").strip()


def good(answer, words):
    assert answer[0] == 0 and words in answer[1], answer
    return answer[1]


def stand(root, name):
    s = S["Stand"](root, name)
    s.kill.__globals__["APP"] = EXE
    return s


def undo(s):
    return s.game / ".komp/transaction/undo.json"


def repaired(s, pack):
    """«Проверить» after the way back: whatever is missing or changed comes from the pack."""
    good(host(s, EXE, pack, "repair"), "status installed")
    good(host(s, EXE, pack, "verify"), "clean True")


def removal(root):
    """Red before. A removal is cut off, then the player or an antivirus deletes a file it has not reached."""
    s = stand(root, "removal")
    a = s.pack("0.4.6")
    good(host(s, EXE, a, "install"), "status installed")
    s.kill(a, 1, remove=True)
    left = [p for p in (A, B, C) if (s.game / p).exists()]
    assert len(left) == 2, left
    (s.game / left[-1]).unlink()
    answer = host(s, EXE, a, "recover")
    assert answer[0] == 0 and not undo(s).exists(), answer
    repaired(s, a)
    good(host(s, EXE, a, "remove"), "")
    assert s.state() == s.first
    return answer[1] + ", then verified, repaired and removed"


def twice(root):
    """Red before. An update is cut off, the way back too, a file that was already back changes. The control does not change it."""
    said = []
    for change in (False, True):
        s = stand(root, "twice" + str(change))
        a, b = s.pack("0.4.6"), s.pack("0.4.7", {A, B, C})
        good(host(s, EXE, a, "install"), "status installed")
        s.kill(b, 2)
        rows = json.loads(undo(s).read_bytes())
        i = max(j for j in range(len(rows)) if (undo(s).parent / f"{j}.previous").exists())
        file = s.game / rows[i]["path"]
        file.unlink()
        (undo(s).parent / f"{i}.previous").rename(file)         # what Undo does for its first entry, then the power goes
        if change:
            file.write_bytes(file.read_bytes() + b"mine")
        answer = host(s, EXE, a, "recover")
        assert answer[0] == 0 and not undo(s).exists(), answer
        if change:
            assert file.read_bytes().endswith(b"mine"), "a file of the player was touched"
        repaired(s, a)
        said.append(answer[1])
    return " · ".join(said)


def lost(root):
    """The new file stands and the old one is gone from the workspace: the saved original comes back. That one is broken too: refused by name."""
    S["FILES"][STOCK] = (4096, True)
    try:
        s = stand(root, "lost")
        a = s.pack("0.4.6")
    finally:
        del S["FILES"][STOCK]
    s.kill(a, 5)
    rows = json.loads(undo(s).read_bytes())
    i = next(j for j, r in enumerate(rows) if r["path"] == STOCK)
    before = undo(s).parent / f"{i}.previous"
    assert before.exists(), [r["path"] for r in rows]
    before.unlink()
    saved = s.game / ".komp/originals" / STOCK
    assert saved.exists()
    saved.write_bytes(b"broken")
    answer = host(s, EXE, a, "recover")
    assert answer[0] == 42 and "Stock.bsa" in answer[2] and undo(s).exists(), answer
    saved.write_bytes(S["STOCK"])
    answer = host(s, EXE, a, "recover")
    assert answer[0] == 0 and not undo(s).exists(), answer
    assert (s.game / STOCK).read_bytes() == S["STOCK"], "the original of the game is not back"
    return "refused by name while both are lost, with its saved original the file of the game is back"


def edits(folder, action):
    p = folder / "catalog.json"
    d = json.loads(p.read_bytes())
    d["configEdits"] = [dict(id="one", edition="full", operation=action, config=INI, section="Options", key="User", value="9"),
                        dict(id="two", edition="full", operation="defaultIni", config=INI, section="Options", key="Added", value="1")]
    p.write_text(json.dumps(d), "utf8")


# what: (the file of the player, its bytes after defaultIni, after setIniOnce, None is a refusal that names the file)
HEAD, NEW = b"[Options]\r\n", b"[Options]\r\nAdded=1\r\n"
FILES = {
    "plain": (HEAD + b"User=5\r\n", NEW + b"User=5\r\n", NEW + b"User=9\r\n"),
    "empty value": (HEAD + b"User=\r\n", NEW + b"User=\r\n", NEW + b"User=9\r\n"),
    "a remark behind the value": (HEAD + b"User= 5 ; mine\r\n", NEW + b"User= 5 ; mine\r\n", NEW + b"User= 9 ; mine\r\n"),
    "quoted words": (HEAD + b'User="big; waves"\r\n', NEW + b'User="big; waves"\r\n', None),
    "two numbers": (HEAD + b"User=0.5 0.7\r\n", NEW + b"User=0.5 0.7\r\n", None),
    "a line without = elsewhere": (HEAD + b"User=5\r\n[Keys]\r\nF10\r\n", NEW + b"User=5\r\n[Keys]\r\nF10\r\n", NEW + b"User=9\r\n[Keys]\r\nF10\r\n"),
    "a remark behind the header": (b"[Options] ; mine\r\nUser=5\r\n", b"[Options] ; mine\r\nAdded=1\r\nUser=5\r\n", b"[Options] ; mine\r\nAdded=1\r\nUser=9\r\n"),
    "a broken header elsewhere": (b"[Keys\r\nUser=7\r\n" + HEAD + b"User=5\r\n", b"[Keys\r\nUser=7\r\n" + NEW + b"User=5\r\n", b"[Keys\r\nUser=7\r\n" + NEW + b"User=9\r\n"),
    "Russian in the code page of Windows": ("; волны\r\n".encode("cp1251") + HEAD + b"User=5\r\n", "; волны\r\n".encode("cp1251") + NEW + b"User=5\r\n",
                                             "; волны\r\n".encode("cp1251") + NEW + b"User=9\r\n"),
    "Russian in UTF-8 with its mark": ("\ufeff; Рябь\r\n".encode() + HEAD + b"User=5\r\n", "\ufeff; Рябь\r\n".encode() + NEW + b"User=5\r\n",
                                        "\ufeff; Рябь\r\n".encode() + NEW + b"User=9\r\n"),
    "the section twice": (HEAD + b"User=5\r\n" + HEAD, None, None),
    "the key twice": (HEAD + b"User=5\r\nuser=6\r\n", None, None),
    "two bytes a letter": ((HEAD + b"User=5\r\n").decode().encode("utf-16"), None, None),
}


def inis(root):
    """Red before in nine rows. What an edit does not touch never stops the installation, a refusal names the file and changes nothing."""
    def one(job):
        n, what, action = job
        text, *after = FILES[what]
        s = stand(root, f"ini{n}{action}")
        a, b = s.pack("0.4.6"), s.pack("0.4.7", {A})
        edits(b, action)
        good(host(s, EXE, a, "install"), "status installed")
        s.put(INI, text)
        receipt = (s.game / ".komp/installation.json").read_bytes()
        answer, wanted = host(s, EXE, b, "install"), after[action == "setIniOnce"]
        got = (s.game / INI).read_bytes()
        if wanted is None:
            assert answer[0] == 42 and "Water.ini" in answer[2] and got == text, (what, action, answer, got)
            assert (s.game / ".komp/installation.json").read_bytes() == receipt and not undo(s).exists(), (what, action)
        else:
            assert answer[0] == 0 and got == wanted, (what, action, answer, got, wanted)
        return wanted is None
    with ThreadPoolExecutor(6) as pool:
        refused = list(pool.map(one, [(n, w, a) for n, w in enumerate(FILES) for a in ("defaultIni", "setIniOnce")]))
    return f"{len(refused)} files, {sum(refused)} refused by name, the rest byte for byte as wanted"


def dead(root):
    """Red before. Removed by 0.5.6, which leaves the copy, then one file with the bytes of the pack comes from elsewhere. Lost receipt: control."""
    s = stand(root, "dead")
    a = s.pack("0.4.6")
    good(host(s, EXE, a, "install"), "status installed")
    good(host(s, OLD, a, "remove"), "")
    s.put(A, S["blob"](A, 4096))
    view = good(host(s, EXE, a, "recognize"), "view OtherMods planner ready play False")
    (s.game / A).unlink()
    good(host(s, EXE, a, "install"), "status installed")
    (s.game / ".komp/installation.json").unlink()
    (s.game / C).unlink()
    control = good(host(s, EXE, a, "recognize"), "view Krinik")
    return view + " · control, lost receipt and one lost file: " + control


def copy(root):
    """Red before. A pack installed by 0.5.6 has no copy of its receipt. The first «Играть» writes one, a damaged receipt has a way out then."""
    probe = BIN + "argument_probe.exe"
    s = stand(root, "copy")
    a = s.pack("0.4.6")
    data = (root / "probe.exe").read_bytes()
    sha = S["hashlib"].sha256(data).hexdigest()
    d = json.loads((a / "catalog.json").read_bytes())
    d["artifacts"]["probe"] = dict(source="payload/" + sha, path=probe, sha256=sha, size=len(data))
    d["profiles"][0]["artifacts"].append("probe")
    d["profiles"][0]["launch"] = probe
    (a / "payload" / sha).write_bytes(data)
    (a / "catalog.json").write_text(json.dumps(d), "utf8")
    good(host(s, OLD, a, "install"), "status installed")
    receipt, beside = s.game / ".komp/installation.json", s.game / ".komp/installation.copy.json"
    assert not beside.exists()
    whole = receipt.read_bytes()
    good(host(s, EXE, a, "switches"), "")
    assert beside.exists() and beside.read_bytes() == receipt.read_bytes() == whole and not list(beside.parent.glob("*.new"))
    stamp = beside.stat().st_mtime_ns
    good(host(s, EXE, a, "switches"), "")
    assert beside.stat().st_mtime_ns == stamp, "written at every start"
    receipt.write_bytes(bytes(len(whole)))
    good(host(s, EXE, a, "switches"), "")
    assert beside.read_bytes() == whole, "a damaged receipt has gone over its whole copy"
    good(host(s, EXE, a, "recognize"), "play True")
    good(host(s, EXE, a, "install"), "status installed")
    return "one copy at the first start, then a receipt of zeros is no dead end"


def waiting(root):
    """Red before. An installation is cut off before it has reached a file of the player, then that file goes or changes. Its copy waits in the workspace."""
    mine, said = b"a mod of the player that stood here before the pack" + bytes(900), []
    for name in ("nothing", "gone", "changed"):
        s = stand(root, "waiting" + name)
        s.put(B, mine)
        a = s.pack("0.4.6")
        s.kill(a, 1)
        file = s.game / B
        if name == "gone":
            file.unlink()
        elif name == "changed":
            file.write_bytes(b"something else")
        answer = host(s, EXE, a, "recover")
        assert answer[0] == 0 and not undo(s).exists(), answer
        lies = [p.relative_to(s.game).as_posix() for p in s.game.rglob("*") if p.is_file() and p.read_bytes() == mine]
        assert lies, name + ": the last copy of his file is gone"
        assert (lies == [B]) == (name != "changed"), (name, lies)
        assert name != "changed" or file.read_bytes() == b"something else", "his newer file is touched"
        said.append(name + ": " + lies[0].split("/")[1 if lies[0].startswith(".komp") else 0])
    return " · ".join(said)


CASES = dict(removal=removal, twice=twice, lost=lost, inis=inis, dead=dead, copy=copy, waiting=waiting)

if __name__ == "__main__":
    failed = 0
    with tempfile.TemporaryDirectory(dir=K / ".work/tmp", ignore_cleanup_errors=True) as tmp:
        root = Path(tmp).resolve()
        (root / "probe.cs").write_text('class Probe { static void Main(string[] a) { System.IO.File.WriteAllLines("args.txt", a); } }')
        for source, name in ((T / "komp052_shared.cs", "host"), (root / "probe.cs", "probe")):
            sp.run([S["BUILD"]["find_csc"](), "-nologo", "-langversion:latest", "-out:" + str(root / (name + ".exe")), source], check=True)
        for name in ARGS[1:] or CASES:
            try:
                print("PASS", name, "·", CASES[name](root), flush=True)
            except Exception as error:  # noqa: BLE001 - every failure is printed with its case
                failed += 1
                print("FAIL", name, "·", type(error).__name__, str(error)[:900], flush=True)
    print("launcher", S["digest"](EXE)[:12], "failed", failed)
    sys.exit(bool(failed))
