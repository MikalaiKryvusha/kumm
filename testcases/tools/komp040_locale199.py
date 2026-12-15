"""Verify Full profile labels and replay the installed UMG traces. See report english199."""
import hashlib
import json
from pathlib import Path
import sys

KUMM = Path(__file__).resolve().parents[2]
ROOT = KUMM.parent / "OblivionRemastered/_work"
RUNS = KUMM / ".work/komp112"
sys.path.insert(0, str(RUNS / "prequip130/lua-test"))
from lupa.lua54 import LuaRuntime


def read(prefix):
    bundle = ROOT / ("menu125-" + prefix) / "Krinik_Oblivion_Mod_Pack_0_4_0"
    data = (bundle / "catalog.json").read_bytes()
    assert hashlib.sha256(data).hexdigest().startswith(prefix)
    cat = json.loads(data)
    profiles = {}
    for profile in cat["profiles"]:
        rows = [cat["artifacts"][key] for key in profile["artifacts"]]
        table = {row["path"]: row["sha256"] for row in rows}
        assert len(table) == len(rows)
        profiles[profile["id"], profile["language"]] = table
    assert set(profiles) == {(e, lang) for e in ("fixed", "full") for lang in ("en", "ru")}
    return profiles, cat, bundle


def verify_packages():
    compile_lua = LuaRuntime().eval("function(s) return assert(load(s)) end")
    old, _, _ = read("a14692e4617e")
    for pin in ("de7c571d7841", "b917cbe9742a"):
        profiles, cat, bundle = read(pin)
        for (edition, lang), table in profiles.items():
            previous = old[edition, lang]
            if edition == "fixed":
                assert table == previous
                continue
            changed = {path for path, digest in table.items() if previous.get(path) != digest}
            patterns = {
                "KrinikOblivionManager": "local function english() return %s end" % str(lang == "en").lower(),
                "KrinikOblivionCharacterSaver": "local ru=" + str(lang == "ru").lower(),
            }
            for module, pattern in patterns.items():
                path = f"OblivionRemastered/Binaries/Win64/ue4ss/Mods/{module}/Scripts/main.lua"
                data = (bundle / "payload" / table[path]).read_bytes()
                assert hashlib.sha256(data).hexdigest() == table[path]
                body = data.decode("utf-8-sig")
                assert pattern in body and "GetCurrentLanguage" not in body
                compile_lua(body)
                changed.remove(path)
            if pin == "b917cbe9742a":
                assert not changed and set(table) == set(previous)
                assert set(cat["artifacts"]) == {k for p in cat["profiles"] for k in p["artifacts"]}
            print(pin, edition, lang, "feedback and editor compiled")


def verify_menus():
    baseline = (RUNS / "english199/weather.log").read_text("utf8")
    assert " locale  OK ru/ru" in baseline and "\tContinue\n" in baseline and "\tОтзыв\n" in baseline
    labels = {"english199b": ("Feedback", "Presets"), "russian199": ("Отзыв", "Облики")}
    for label, pair in labels.items():
        log = (RUNS / label / "weather.log").read_text("utf8")
        assert "tabs=6" in log and "quit  OK" in log
        for words in labels.values():
            for word in words:
                assert ("\t" + word + "\n" in log) == (words == pair)
        print(label, *pair)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    verify_packages()
    verify_menus()
