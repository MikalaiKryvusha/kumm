"""Bug 201: put the current chameleon patch (OblivionRemastered tools/pack040/chameleon129.lua + .py call site) into the owner's INSTALLED
StatusEffectFix reconcile.lua the way the builder does: the installed file is adapt(pinned original) with the committed patch, so the
committed block and call site are swapped for the working-tree ones — the same text the 0.4.1 builder will produce. Backup first.
Usage: python -B -I -X utf8 chameleon_install.py [--restore]   [NOT-TESTED]
"""
import shutil
import subprocess
import sys
from pathlib import Path

PACK = Path("D:/work/ai_sandbox/OblivionRemastered")
TARGET = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/ue4ss/Mods/StatusEffectFix/Scripts/reconcile.lua")
BACKUP = Path("D:/work/ai_sandbox/KUMM/.work/komp-editor/reconcile.installed.lua")
OLD_CALL = "        if want.holder or not player_chameleon(comp, effect) then component.apply_effect_materials(comp) end"
NEW_CALL = "        if not player_chameleon(comp, effect) then component.apply_effect_materials(comp) end"


def committed(rel):
    return subprocess.run(["git", "-C", str(PACK), "show", "HEAD:" + rel], capture_output=True, check=True).stdout.decode("utf8")


def main():
    if "--restore" in sys.argv:
        shutil.copyfile(BACKUP, TARGET)
        print("restored", TARGET)
        return
    text = TARGET.read_text("utf8")
    old_block = committed("tools/pack040/chameleon129.lua")
    new_block = (PACK / "tools/pack040/chameleon129.lua").read_text("utf8")
    for key in (old_block, OLD_CALL):
        if text.count(key) != 1:
            raise SystemExit(f"installed reconcile.lua does not hold the committed patch once: {key[:60]!r}")
    if not BACKUP.exists():
        shutil.copyfile(TARGET, BACKUP)
    TARGET.write_text(text.replace(old_block, new_block).replace(OLD_CALL, NEW_CALL), "utf8", newline="")
    print("installed the working-tree chameleon patch into", TARGET)
    # main.lua: the 03:09 start call (chameleon129.py START_ANCHOR / START_CALL), added once.
    main = TARGET.with_name("main.lua")
    anchor = '    log.write("start | %s", component.describe(comp))\n'
    call = '    reconcile.chameleon_early(comp)\n'
    body = main.read_text("utf8")
    if anchor + call not in body:
        if body.count(anchor) != 1:
            raise SystemExit("installed main.lua lacks the start anchor")
        backup = BACKUP.with_name("main.installed.lua")
        if not backup.exists():
            shutil.copyfile(main, backup)
        main.write_text(body.replace(anchor, anchor + call), "utf8", newline="")
        print("added the start call to", main)


if __name__ == "__main__":
    main()
