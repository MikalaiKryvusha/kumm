"""komp_notes_text.py on the pages that were public: test_komp_notes_text.py   reads them out of the history of the public repository, changes nothing."""
from pathlib import Path
import runpy
import subprocess

M = runpy.run_path(str(Path(__file__).with_name("komp_notes_text.py")))
PUBLIC = Path(__file__).resolve().parents[2] / ".work/main_public"
if not PUBLIC.exists():
    PUBLIC = Path("D:/work/ai_sandbox/OblivionRemastered/github")


def page(commit, version):
    return subprocess.run(["git", "-C", str(PUBLIC), "show", f"{commit}:docs/releases/{version}.md"], capture_output=True, check=True).stdout.decode("utf8")


old45, old46, old50 = (page("origin/main", v) for v in ("0.4.5", "0.4.6", "0.5.0"))
bad = M["faults"](page("89734f2", "0.6.0"), [old46, old50])
for kind in ("words, the two releases", "a point of", "of our workshop", "what was not touched"):
    assert any(kind in f for f in bad), "the page KRINIK refused passes the limit: " + kind
assert {f.split(":")[0] for f in bad} == {"Русский", "English"}, "both halves were bad"
for name, text, older in (("0.5.0", old50, [old45, old46]), ("0.6.0 written anew", page("origin/main", "0.6.0"), [old46, old50])):
    assert not M["faults"](text, older), (name, M["faults"](text, older))
new = page("origin/main", "0.6.0")
assert any("frightens" in f for f in M["faults"](new.replace("### Исправления", "Моды меняют города.\n\n### Исправления", 1), [old46, old50]))
once = new.replace("### Исправления", "- Один скрипт.\n\n### Исправления", 1)
assert M["faults"](once, [old46, old50]) and not M["faults"](once + "\n<!-- word ok: скрипт, the name of a thing in the game -->", [old46, old50])
print("the refused page has", len(bad), "faults, 0.5.0 and the new page none, a word can be allowed with its reason")
