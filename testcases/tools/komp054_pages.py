"""The pages of launcher 0.5.4 from those of 0.5.3: komp054_pages.py [--write]

Takes the digest and the size of the built EXE, writes docs/releases/launcher-0.5.4{,.ru,.en}.md and leads the README to 0.5.4. The words of the
news stand here once. Without --write it only says what is stale. Run it again after every build: the guide of the pack lies inside the EXE.
Afterwards: komp_defender.ps1 -File <exe> -ExpectedHash <sha>, its report into docs/releases, then komp_launcher_pages.py.
"""
import hashlib
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2] / ".work/launcher054"
OLD, NEW = "0.5.3", "0.5.4"
EXE = ROOT / f"KrinikOblivionLauncher/bin/KrinikOblivionLauncher_{NEW}.exe"
sha = hashlib.sha256(EXE.read_bytes()).hexdigest()
NEWS = {
    "ru": ("**С 20 декабря по 20 января в окне лаунчера идёт снег.** Нажмите «Обновить лаунчер», и он появится сам.",
           ["С 20 декабря по 20 января в окне лаунчера падает снег. Ветер меняет силу и направление, снегопад становится то гуще, то реже.",
            "Снежинки пролетают за логотипом, надписями и кнопками, поэтому весь текст легко прочитать.",
            "Когда окно свёрнуто, снегопад останавливается. Если в Windows отключены анимации, снежинки стоят на месте."]),
    "en": ("**It snows in the launcher window from December 20 to January 20.** Click “Update launcher”, and the snow comes by itself.",
           ["Snow falls in the launcher window from December 20 to January 20. The wind changes its strength and direction, and the snowfall gets thicker and thinner.",
            "The flakes drift behind the logo, the text and the buttons, so everything stays easy to read.",
            "The snowfall stops while the window is minimized. If animations are turned off in Windows, the flakes stand still."]),
}


def page(text, languages):
    text = text.replace(OLD, NEW)
    text = re.sub(r"`[0-9a-f]{64}`", f"`{sha}`", text)
    for language in languages:
        lead, points = NEWS[language]
        head = "### Что нового" if language == "ru" else "### What’s new"
        first = "**Лаунчер открывает" if language == "ru" else "**The launcher opens"
        text, n = re.subn(r"^" + re.escape(first) + r".*$", lambda _: lead, text, flags=re.M)
        assert n == 1, (language, "lead", n)
        text, n = re.subn(re.escape(head) + r"\n\n(?:- .*\n)+", lambda _: head + "\n\n" + "".join(f"- {p}\n" for p in points), text)
        assert n == 1, (language, "points", n)
    return text


out = {f"docs/releases/launcher-{NEW}{end}.md": page((ROOT / f"docs/releases/launcher-{OLD}{end}.md").read_text("utf8"), languages)
       for end, languages in (("", ("ru", "en")), (".ru", ("ru",)), (".en", ("en",)))}
readme = (ROOT / "README.md").read_text("utf8")
out["README.md"] = re.sub(r"(KrinikOblivionLauncher_0\.5\.4\.exe` · SHA-256 `)[0-9a-f]{64}", lambda m: m[1] + sha, readme.replace(OLD, NEW))
stale = [name for name, text in out.items() if not (ROOT / name).exists() or (ROOT / name).read_text("utf8") != text]
if "--write" in sys.argv:
    for name in stale:
        (ROOT / name).write_text(out[name], "utf8", newline="\n")
print("written" if "--write" in sys.argv else "stale", stale, "\nEXE", sha, EXE.stat().st_size, "bytes")
