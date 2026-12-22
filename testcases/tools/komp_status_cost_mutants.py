"""Break KrinikStatus.lua on purpose and see komp_status_cost.lua fail: komp_status_cost_mutants.py <lua> <KrinikStatus.lua> <reference> <scratch folder>."""
import subprocess
import sys
from pathlib import Path

CHECK = Path(__file__).with_name("komp_status_cost.lua")
MUTANTS = {
    "materials are never put back": ("        mesh:SetMaterial(j-1,original)", "        local _=original"),
    "a dead material is overlooked": ("if not alive or (live(mid)", "if (alive and live(mid)"),
    "the model's own material is not asked": ("if list and j<=#list then", "if false then"),
    "any material counts as an effect": ("mid:GetAddress()==worn:GetAddress()", "true"),
    "a creature with old effect data is skipped": ("if c.ApplyMaterialSwitch or #c.PrimitiveData>0 then return false end", ""),
    "the hero is skipped as well": ("    return not hero(pawn,c)", "    return true"),
    "a creature's gear is forgotten": ("            ExecuteInGameThreadAfterFrames(frame,function()", "            local _=(function()"),
    "our own call leaves the handler closed": ("        repairing=false\n", ""),
    "a second event repairs again": ("if pending[id] or (c", "if (c"),
    "the Chameleon stays after its end": ("        chameleon(pawn,0)", "        local _=pawn"),
    "late gear gets no effect": ("local missing=shared and not same(c.Form,shared.StatusEffectForm)", "local missing=false"),
    "materials are asked by calls again": ("                local worn=override[j]\n", "                local worn=mesh:GetMaterial(j-1)\n"),
}


def main(lua, tested, reference, scratch):
    source = Path(tested).read_text(encoding="utf-8").replace(chr(13), "")
    target = Path(scratch) / "mutant.lua"
    survived = []
    mutants = dict(MUTANTS)
    if "marks(pawn)" in source:
        mutants["the marks of the reflections are not renewed"] = ("        marks(pawn)\n", "")
    for name, (old, new) in mutants.items():
        assert source.count(old) == 1, f"{name}: anchor found {source.count(old)} times"
        target.write_text(source.replace(old, new), encoding="utf-8", newline="\n")
        r = subprocess.run([lua, str(CHECK), str(target), reference], capture_output=True, text=True)
        # A mutant that does not even load proves nothing.
        failed = [line for line in r.stdout.splitlines() if line.startswith("FAIL")]
        if not failed:
            survived.append(name)
        print("caught  " if failed else "SURVIVED", name, "|", (failed or [r.stderr.strip()])[0][:150])
    target.unlink()
    print("OK" if not survived else f"{len(survived)} SURVIVED")
    return 1 if survived else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:5]))
