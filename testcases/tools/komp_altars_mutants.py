"""Nine broken versions of KrinikOblivionMagicAltars, each has to turn komp_altars.py red. komp_altars_mutants.py <feature folder> <game root>

THREAT: a body that spoils a register, a wrong number or a changed price in the shop passes the stand and reaches the game.
PROVED-AGAINST: one broken line each, the list below. GAP: the page of the game itself, what the slider of Unreal does with a longer range.
The source of the feature is copied, never changed. Three builds at a time.
"""
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import shutil
import subprocess
import sys

K = Path(__file__).resolve().parents[2]
feature, game = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
NAME = "KrinikOblivionMagicAltars"
MUTANTS = {
    "a saved register is not given back": ("for (Byte i = 0; i < 6; ++i) c.add({0x0f, 0x10,", "for (Byte i = 0; i < 5; ++i) c.add({0x0f, 0x10,"),
    "the flags are lost": ("0x5a, 0x59, 0x58, 0x9d, 0xc3}", "0x5a, 0x59, 0x58, 0x48, 0x8d, 0x64, 0x24, 0x08, 0xc3}"),
    "the fee falls in a straight line": ("full * lack * lack", "full * lack"),
    "the least fee is 1": ("leastFee = 10", "leastFee = 1"),
    "the limits stop falling at 50": ("std::max<double>(intelligence, 1)", "std::max<double>(intelligence, from)"),
    "another attribute": ("intelligenceNumber = 1", "intelligenceNumber = 2"),
    "an empty altar asks for 10": ("mind < 0 || !(cost > 0)", "mind < 0"),
    "a ring keeps the price of the game": ("if (mind >= 0 && sum > 0) sum =", "if (mind >= 0 && sum < 0) sum ="),
    "the page of a ring reads another number": ("in<float>(effect, 0x10c)", "in<float>(effect, 0x108)"),
}


def one(item):
    number, (name, (old, new)) = item
    tree = K / f".work/helper7/mutants/{number}"
    shutil.copytree(feature / "tools", tree / "tools", dirs_exist_ok=True)
    source = tree / "github/mods" / NAME / "main.cpp"
    source.parent.mkdir(parents=True, exist_ok=True)
    text = (feature / "github/mods" / NAME / "main.cpp").read_bytes().decode("utf8")
    assert text.count(old) == 1, name
    source.write_bytes(text.replace(old, new).encode("utf8"))
    env = {**os.environ, "PYTHONPATH": str(K / ".work/poison255/python")}
    built = subprocess.run([sys.executable, "-B", "-X", "utf8", tree / "tools/pack050/plugin.py", NAME, game, tree / "dll"], capture_output=True)
    if built.returncode:
        return name, "NOT BUILT", built.stdout[-300:]
    ran = subprocess.run([sys.executable, "-B", "-X", "utf8", K / "testcases/tools/komp_altars.py", tree / "dll"], capture_output=True, text=True, encoding="utf8", env=env)
    return name, "green" if ran.returncode == 0 else "red", (ran.stderr.strip().splitlines() or [""])[-1][:150]


with ThreadPoolExecutor(3) as pool:
    results = list(pool.map(one, enumerate(MUTANTS.items())))
for name, verdict, why in results:
    print(f"{verdict:5} {name}: {why}")
raise SystemExit(any(verdict != "red" for _, verdict, _ in results))
