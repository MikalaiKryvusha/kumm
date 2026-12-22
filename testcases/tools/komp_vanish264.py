"""Bug 264: does a creature vanish under a spell because of us? komp_vanish264.py <run folder> <label> [off:<UE4SS mod> ...] [spell:<form>]

One pass: a fresh rat, a trace of its body on every frame, a film, the spell of the hero. "off" unloads a Lua mod of the
pack for the rest of this game process, so the first pass has to be the one with everything loaded.
Prints the changes of the trace: DitherScale, visibility, materials, the state of the status effect component.
Runs inside komp_run.ps1. [TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp042_final.md]
"""
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "komp-combat"), str(HERE / "komp-souls")]
from cases import NEW, Combat  # noqa: E402
from souls import CAST, FIND, NEAR, SAFE  # noqa: E402

RAT = "00025314"
TRACE = FIND + r"""
 local function id(o) return valid(o) and o:GetFName():ToString() or "-" end
 local mesh,body=best.Mesh,best.StatusEffectComponent
 local last,start={},os.clock()
 local function put(key,text,i)
  if last[key]~=text then last[key]=text print(("[T264] f%d %.0fms %s %s"):format(i,(os.clock()-start)*1000,key,text)..string.char(10)) end
 end
 local function step(i)
  local ok,err=pcall(function()
   if not valid(best) then i=9999 return end
   local top=best.HighestPriorityStatusEffect
   put("effect",("top=%s form=%s switch=%s starting=%s fading=%s rows=%d"):format(valid(top) and id(top.StatusEffectForm) or "-",id(body.Form),
    tostring(body.ApplyMaterialSwitch),tostring(body.MaterialSwitch_EffectIsStarting),tostring(body.MaterialSwitchIsFading),#body.PrimitiveData),i)
   put("dither",("%.2f"):format(mesh.DitherScale),i)
   put("shown",("actorHidden=%s mesh=%s hiddenInGame=%s"):format(tostring(best.bHidden),tostring(mesh:IsVisible()),tostring(mesh.bHiddenInGame)),i)
   local m=mesh:GetMaterial(0)
   put("material",id(m)..(valid(m) and m:GetClass():GetFName():ToString()=="MaterialInstanceDynamic" and "<"..id(m.Parent)..">" or "").." over="..id(mesh.OverlayMaterial),i)
  end)
  if not ok then print("[T264] error "..tostring(err)..string.char(10)) return end
  if i<420 then ExecuteInGameThreadAfterFrames(1,function() step(i+1) end) else print("[T264] done"..string.char(10)) end
 end
 step(0)
 return ("tracing from %.0f"):format(d)"""
LOG = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/ue4ss/UE4SS.log")


def main(run, label, *options):
    g = Combat(run)
    speak, g.say = g.say, lambda *a: None

    def lua(body, arg=""):
        answer = g.lua(SAFE % body, arg)
        assert not answer.startswith("OK LUA"), answer
        return answer[3:]

    spell = next((o[6:] for o in options if o.startswith("spell:")), "000AA050")
    for name in (o[4:] for o in options if o.startswith("off:")):
        speak("unload", name, lua(f'UninstallMod("{name}") return "queued"'))
        time.sleep(1.5)
    g.ready()
    lua("controller():SetIgnoreLookInput(true) return 'ignored'")
    for line in ("player.setav mysticism 100", "player.setav magicka 9000", "player.addspell " + spell, "SelectPlayerSpell " + spell):
        g.console(line)
    before = set(lua(NEW).split())
    g.console(f"player.placeatme {RAT} 1 250 0")
    fresh = set()
    for _ in range(12):
        time.sleep(.5)
        fresh = set(lua(NEW).split()) - before
        if fresh:
            break
    assert len(fresh) == 1, fresh
    ref = fresh.pop()
    g.console("prid " + ref)
    g.console("setav health 5000")
    time.sleep(3)
    at = LOG.stat().st_size
    lua(NEAR, ref)
    time.sleep(.6)
    film = g.record("t264_" + label, 9)
    time.sleep(.7)
    speak(label, ref, lua(TRACE, ref))
    lua(CAST, ref)
    film.wait()
    with LOG.open("rb") as f:
        f.seek(at)
        rows = [line.split("[T264] ", 1)[1].rstrip() for line in f.read().decode("utf-8", "replace").splitlines() if "[T264] " in line]
    (g.run / f"t264_{label}.txt").write_text("\n".join(rows), "utf-8")
    print("\n".join(rows), flush=True)


if __name__ == "__main__":
    main(*sys.argv[1:])
