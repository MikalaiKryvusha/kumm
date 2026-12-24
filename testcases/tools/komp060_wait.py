"""Case 304. Use the actual OBSE64 0.2.2 option parser with a harmless Windows timer.
No game, DLL loading or process manipulation. The wait policy is compared to the
checked-out loader source. This test cannot establish that the real menu appears.
"""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess as sp
import tempfile

from komp060_manifest import BIN, BUILD, K, PROBE, S

UPSTREAM = K / ".work/bug304/src/obse64-0.2.2"
SOURCE = UPSTREAM / "obse64_loader"
VSWHERE = Path("C:/Program Files (x86)/Microsoft Visual Studio/Installer/vswhere.exe")


def compile_probe(root):
    vs = sp.check_output([VSWHERE, "-latest", "-products", "*", "-property", "installationPath"], text=True).strip()
    setup = Path(vs) / "VC/Auxiliary/Build/vcvars64.bat"
    assert "g_options.m_noTimeout" in (SOURCE / "main.cpp").read_text("utf8")
    assert "noTimeout ? INFINITE : 1000 * 60" in (SOURCE / "Inject.cpp").read_text("utf8")
    src = Path(__file__).with_suffix(".cpp").resolve()
    sp.run(["cmd.exe", "/d", "/c", "call", str(setup), "&&", "cl.exe", "/nologo", "/EHsc", "/std:c++17",
            "/I" + str(UPSTREAM), src, SOURCE / "Options.cpp", "/Fe:probe.exe"], check=True, cwd=root)
    sp.run([S["BUILD"]["find_csc"](), "-nologo", "-langversion:latest", "-out:" + str(root / "host.exe"),
            src.with_name("komp052_shared.cs")], check=True, cwd=root)


def run(root, flags):
    s = S["Stand"](root, "policy" if flags else "control")
    folder = s.pack("0.4.7")
    catalog = folder / "catalog.json"
    d = json.loads(catalog.read_bytes())
    row = d["profiles"][0]
    row["launch"] = PROBE
    if flags:
        row["launchArguments"] = flags
    probe = root / "probe.exe"
    sha = S["digest"](probe)
    d["artifacts"]["0"].update(size=probe.stat().st_size, sha256=sha, source="payload/" + sha)
    (folder / "payload" / sha).write_bytes(probe.read_bytes())
    catalog.write_text(json.dumps(d), "utf8")
    assert "status installed" in s.run(folder, "install")
    s.run("without-source", "slow-options")
    state, enabled, elapsed = (s.game / BIN / "wait.txt").read_text().split()
    print(flags, state, enabled, elapsed, "ms", flush=True)
    assert (state, enabled) == (("ready", "1") if flags else ("timeout", "0"))
    assert (70000 if flags else 60000) - 100 <= int(elapsed) < (85000 if flags else 69000)


if __name__ == "__main__":
    candidate = K / ".work/komp047/c1/Krinik_Oblivion_Mod_Pack_0_4_7/catalog.json"
    if candidate.exists():
        cat = json.loads(candidate.read_bytes())
    else:
        cat = json.loads(next((K / ".work/komp046/c3").glob("*/catalog.json")).read_bytes())
        BUILD["instructions"](cat)
    flags = next(p["launchArguments"] for p in BUILD["variants"](cat) if p.get("launch") == BIN + "obse64_loader.exe")
    assert flags == ["-notimeout"]
    with tempfile.TemporaryDirectory(dir=K / ".work/tmp") as tmp:
        root = Path(tmp)
        compile_probe(root)
        with ThreadPoolExecutor(2) as pool:
            list(pool.map(lambda value: run(root, value), [[], flags]))
        print("PASS both processes exited")
