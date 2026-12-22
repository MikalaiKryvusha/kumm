"""Live cases of the first-person marks: cases.py <run folder> <case> [arguments]. The run comes from run.py, list in TC_komp_ssr_marks.md.

  first             G1 to G9 in one go, prints what holds and what does not
  control           the start without the plugin: nothing is marked, nothing is hooked
  marks [label]     every model of the hero with its mark, compared with the place where it hangs
  strangers         models with a mark that do not hang on the hero
  view first|third  one notch of the real mouse wheel
  wear <form> ...   put items on, `off <form>` takes one off, `drop <form>` throws it away
  pair <label>      two 4K frames of the held block, the layer on and off, the marks stay
  layer on|off      the switch of the diagnostic plugin
  third <label>     the whole visible hero marked by the remote in the third person, a pair of frames, marks off
  cost              time of one pass over the hero, measured in the remote
  outline           the stencil values of the item outline
  log               lines of the module since the start
The expectation comes from the engine: a model of the hero that hangs under "First Person Root" has to carry the mark, and
nothing else in the world may. [NOT-TESTED]
"""
import mmap
from pathlib import Path
import subprocess as sp
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from komp_live import Live, scene, user  # noqa: E402

BOW, ARROWS, SWORD, SHIELD = "00025231", "00017829", "000229BA", "00023923"
CLAYMORE, STAFF, TORCH, GLOVES, CUIRASS = "000229B8", "00091325", "0002CF9F", "0001C6D8", "000229A2"
CHAMELEON, INVISIBLE = "000A97CB", "000A97BE"
VIEW = "61.99 -5.83"  # the island over the hill, plan 143
SAFE = "local ok,answer=pcall(function()\n%s\nend) return ok and tostring(answer) or 'LUA '..tostring(answer)"

HERO = r"""
 local pc=controller() local h=pc:K2_GetPawn() local id=h:GetAddress()
 local class=StaticFindObject("/Script/Engine.MeshComponent")
 local function under(c)
  for _=1,32 do
   if not valid(c) then return false end
   if c:GetFName():ToString()=="First Person Root" then local o=c:GetOwner() return valid(o) and o:GetAddress()==id end
   c=c:GetAttachParent()
  end
  return false
 end
 local actors={h} local list={} h:GetAttachedActors(list,true,true)
 for _,e in ipairs(list) do actors[#actors+1]=e:get() end
"""
MARKS = HERO + r"""
 local rows,right,wrong={},0,0
 for _,a in ipairs(actors) do if valid(a) then
  for _,e in ipairs(a:K2_GetComponentsByClass(class)) do local c=e:get()
   if valid(c) then
    local want=under(c) and c.bRenderInMainPass
    local is=c.bRenderCustomDepth and c.CustomDepthStencilValue==243
    -- A stencil value alone draws nothing, but it is a leftover and counts as wrong as well.
    local good=want==is and (want or c.CustomDepthStencilValue~=243)
    if want and good then right=right+1 end
    if not good then wrong=wrong+1 end
    rows[#rows+1]=("%s %s/%s want=%s stencil=%d depth=%s visible=%s"):format(good and "ok" or "WRONG",a:GetFName():ToString(),
     c:GetFName():ToString(),tostring(want),c.CustomDepthStencilValue,tostring(c.bRenderCustomDepth),tostring(c:IsVisible()))
   end
  end
 end end
 local w=h.WeaponsPairingComponent local held={}
 for _,s in ipairs({"WeaponActor","ShieldActor","QuiverActor","TorchActor"}) do
  held[#held+1]=s.."="..(valid(w[s]) and w[s]:GetFName():ToString() or "-")
 end
 return ("pov=%d marked=%d wrong=%d %s\n"):format(pc.POV,right,wrong,table.concat(held," "))..table.concat(rows,"\n")
"""
STRANGERS = HERO + r"""
 local mine={} for _,a in ipairs(actors) do if valid(a) then mine[a:GetAddress()]=true end end
 local rows,seen={},0
 for _,name in ipairs({"StaticMeshComponent","SkeletalMeshComponent"}) do
  for _,c in ipairs(FindAllOf(name) or {}) do if valid(c) then
   seen=seen+1
   if c.CustomDepthStencilValue==243 then
    local o=c:GetOwner()
    if not valid(o) or not mine[o:GetAddress()] then rows[#rows+1]=c:GetFullName() end
   end
  end end
 end
 return ("models=%d strangers=%d\n"):format(seen,#rows)..table.concat(rows,"\n")
"""
# An experiment for the third person. The module itself does not mark there.
WHOLE = HERO + r"""
 local n=0
 for _,a in ipairs(actors) do if valid(a) then
  for _,e in ipairs(a:K2_GetComponentsByClass(class)) do local c=e:get()
   if valid(c) and c.bRenderInMainPass and (arg=="off" or c:IsVisible()) and not under(c) then
    c:SetCustomDepthStencilValue(arg=="on" and 243 or 0) c:SetRenderCustomDepth(arg=="on") n=n+1
   end
  end
 end end
 return ("pov=%d %s %d"):format(pc.POV,arg,n)
"""
EFFECT = r"""
 local h=controller():K2_GetPawn() local top=h.HighestPriorityStatusEffect local b=h.StatusEffectComponent
 return ("effect=%s fading=%s switched=%s"):format(valid(top) and valid(top.StatusEffectForm) and top.StatusEffectForm:GetFName():ToString() or "-",
  tostring(b.MaterialSwitchIsFading),tostring(b.ApplyMaterialSwitch))
"""
OUTLINE = r"""
 local h=controller():K2_GetPawn() local out={}
 for _,n in ipairs({"HighlightCustomStencil","CustomStencil_Static","CustomStencil_Skeletal"}) do out[#out+1]=n.."="..tostring(h[n]) end
 for _,n in ipairs({"PostProcessMaterial","PostProcessMaterialFoliage"}) do
  local m=h[n] out[#out+1]=n.." stencil="..(valid(m) and tostring(m:K2_GetScalarParameterValue(FName("stencil"))) or "-")
 end
 out[#out+1]="looked at="..(valid(h.LookAtActor) and h.LookAtActor:GetFullName() or "-")
 return table.concat(out,"\n")
"""


class Marks(Live):
    def __init__(self, run):
        super().__init__(run)
        self.failed = []
        try:
            self.parts = mmap.mmap(-1, 4096, tagname=f"Local\\KrinikOblivionSSRFix.parts.{self.pid}")
        except OSError:
            self.parts = None

    def ask(self, body, arg="", label=None):
        answer = self.lua(SAFE % body, arg, label)
        assert answer.startswith("OK") and not answer.startswith("OK LUA"), answer
        return answer[2:].lstrip()

    def verdict(self, name, good, text=""):
        self.say("PASS" if good else "FAIL", name, text)
        if not good:
            self.failed.append(name)
        return good

    def marks(self, label="marks"):
        answer = self.ask(MARKS, label=label)
        head = dict(p.split("=", 1) for p in answer.splitlines()[0].split())
        head["rows"] = answer.splitlines()[1:]
        return head

    def holds(self, name, pov, *slots):
        """The mark follows the place of every model, the view is `pov`, the named slots are not empty."""
        m = self.marks(name.split()[0].lower())
        good = m["wrong"] == "0" and (m["pov"] == "0") == (pov == "first") and int(m["marked"]) > 0 and all(m[s] != "-" for s in slots)
        for row in m["rows"]:
            if row.startswith("WRONG"):
                self.say("   ", row)
        # The slot's own models, by the name of its actor: first person means marked, third person not.
        for s in slots:
            own = [r for r in m["rows"] if f" {m[s]}/" in r]
            good = good and bool(own) and all(("stencil=243" in r) == (pov == "first") for r in own if "want=" in r and "depth" in r)
        return self.verdict(name, good, f"pov={m['pov']} marked={m['marked']} wrong={m['wrong']} " + " ".join(f"{s}={m[s]}" for s in slots))

    def strangers(self):
        return self.ask(STRANGERS, label="strangers")

    def view(self, want):
        for _ in range(4):
            pov = int(self.ask("return controller().POV"))
            if (pov == 0) == (want == "first"):
                return
            self.focus()
            user.mouse_event(0x800, 0, 0, (120 if want == "first" else -120) & 0xFFFFFFFF, 0)
            time.sleep(1.2)
        raise AssertionError("the wheel does not change the view")

    def wear(self, *forms):
        for f in forms:
            self.cmd(f"additem {f} {50 if f == ARROWS else 1}")
            self.cmd("equipitem " + f)
        time.sleep(2)

    def off(self, *forms):
        for f in forms:
            self.cmd("unequipitem " + f)
        time.sleep(1.5)

    def drop(self, form):
        self.cmd(f"drop {form} 1")
        time.sleep(2)

    def layer(self, on):
        self.parts[0:4] = (0 if on else 2).to_bytes(4, "little")

    def hold(self, button, action, settle=1.4):
        down, up = {"block": (8, 16), "attack": (2, 4)}[button]
        self.focus()
        user.mouse_event(down, 0, 0, 0, 0)
        try:
            time.sleep(settle)
            return action()
        finally:
            user.mouse_event(up, 0, 0, 0, 0)
            time.sleep(1)

    def frame(self, name):
        path = self.run / (name + ".webp")
        sp.run(["ffmpeg", "-v", "error", "-y", "-filter_complex", f"gfxcapture=hwnd={user.GetForegroundWindow()}:capture_cursor=0:"
                "max_framerate=60,hwdownload,format=bgra", "-frames:v", "1", "-c:v", "libwebp", "-lossless", "1", str(path)],
               check=True, creationflags=sp.CREATE_NO_WINDOW)
        self.say("frame", path.name)

    def pair(self, label):
        """The same held block with the layer and without it. The marks stay, so only the reflection may differ."""
        for name in ("off", "on"):
            self.layer(name == "on")
            assert "turned" in scene.send("bowangle", VIEW)
            time.sleep(1)
            self.hold("block", lambda name=name: self.frame(f"{label}_{name}"))

    def third(self, label="third"):
        self.view("third")
        self.say(self.ask(WHOLE, "on"))
        try:
            self.pair(label)
        finally:
            self.say(self.ask(WHOLE, "off"))

    def log(self):
        text = scene.channel.log.read_text("utf-8", "replace")
        return [s for s in text.splitlines() if "[KrinikFirstPersonMarks]" in s or "[KrinikStatus]" in s and " error " in s]

    def cost(self):
        """The module's own pass in the remote's Lua state: 40 walks over the hero, nothing is written."""
        finder = (scene.SCRIPTS.parents[1] / "KrinikOblivionTweaks/Scripts/KrinikPlayerMeshes.lua").read_text("utf8")
        return self.ask("local collect=(function()\n" + finder + "\nend)() local h=controller():K2_GetPawn() local n=0\n"
                        "local t=os.clock() for _=1,40 do for _,c in ipairs(collect(h,true,true) or {}) do n=n+#c:GetFullName() end end\n"
                        "return ('one pass %.2f ms, %d characters'):format((os.clock()-t)*1000/40,n)", label="cost")

    def effect(self, name, spell, during):
        """Cast, look, run `during`, wait for the natural end, look again."""
        self.cmd(f"cast {spell} player")
        time.sleep(2.5)
        text = self.ask(EFFECT)
        self.verdict(name + " runs", "effect=-" not in text, text)
        during()
        for _ in range(60):
            text = self.ask(EFFECT)
            if "effect=-" in text and "fading=false" in text:
                break
            time.sleep(2)
        time.sleep(1.5)
        self.verdict(name + " has ended", "effect=-" in text, text)

    def control(self):
        self.view("first")
        m = self.marks("control")
        lines = self.log()
        self.verdict("G0 without the plugin nothing is marked", m["marked"] == "0" and not any("stencil=243" in r for r in m["rows"]))
        self.verdict("G0 the log names the reason", any("no reflection plugin" in s for s in lines), " | ".join(s[-80:] for s in lines))
        self.wear(SWORD)
        self.view("third")
        self.view("first")
        self.verdict("G0 still nothing after gear and view", not any("stencil=243" in r for r in self.marks("control2")["rows"]))
        return self.done()

    def done(self):
        for s in self.log():
            self.say("log", s[-150:])
        self.verdict("no error in the log", not any(" error " in s for s in self.log()))
        self.say("FAILED " + " | ".join(self.failed) if self.failed else "ALL PASS")
        return not self.failed

    def first(self):
        self.ready()
        self.cmd("setav health 5000")
        self.verdict("G1 the plugin answers in the game", any("the reflection plugin works" in s for s in self.log()))
        self.view("first")
        self.wear(ARROWS, BOW)
        self.say(scene.send("draw"))
        time.sleep(2)
        self.holds("G1 bow after the load", "first", "WeaponActor", "QuiverActor")
        self.view("third")
        self.holds("G2 bow behind the hero", "third", "WeaponActor", "QuiverActor")
        self.view("first")
        self.holds("G2 bow again in front", "first", "WeaponActor", "QuiverActor")
        nocked = self.hold("attack", lambda: self.marks("g3"))
        arrow = [r for r in nocked["rows"] if "arrow" in r.lower() and "visible=true" in r]
        self.verdict("G3 the arrow on the string", nocked["wrong"] == "0" and bool(arrow), " | ".join(arrow)[:160])
        self.pair("bow")
        for label, forms, slots in (("sword and shield", (SWORD, SHIELD), ("WeaponActor", "ShieldActor")), ("claymore", (CLAYMORE,), ("WeaponActor",)),
                                    ("staff", (STAFF,), ("WeaponActor",)), ("torch and sword", (SWORD, TORCH), ("WeaponActor", "TorchActor"))):
            self.wear(*forms)
            self.holds(f"G4 {label}", "first", *slots)
            self.pair(label.replace(" ", "_"))
            self.view("third")
            self.holds(f"G4 {label} behind the hero", "third", *slots)
            self.view("first")
            self.holds(f"G4 {label} again", "first", *slots)
        self.off(TORCH)
        self.wear(GLOVES, CUIRASS)
        self.holds("G5 gauntlets and cuirass", "first")
        self.off(GLOVES, CUIRASS)
        self.holds("G5 bare arms", "first")
        self.wear(BOW)

        def looks():
            self.holds("G6 during the effect", "first", "WeaponActor")
        self.effect("G6 Chameleon", CHAMELEON, looks)
        self.holds("G6 after the Chameleon", "first", "WeaponActor")

        def turns():
            self.view("third")
            self.holds("G7 behind the hero in the effect", "third", "WeaponActor")
        self.effect("G7 invisibility", INVISIBLE, turns)
        m = self.marks("g7end")
        self.verdict("G7 custom depth is off after the effect", not any("want=false" in r and "BP_Weap" in r and "depth=true" in r for r in m["rows"]))
        self.view("first")
        self.holds("G7 again in front", "first", "WeaponActor")
        self.drop(BOW)
        text = self.strangers()
        self.verdict("G8 a dropped bow and everybody else carry no mark", " strangers=0" in text.splitlines()[0], text.splitlines()[0])
        self.wear(BOW)
        self.verdict("G9 outline values", "243" not in self.ask(OUTLINE, label="outline"), "")
        self.say(self.cost())
        return self.done()


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    g, case, rest = Marks(sys.argv[1]), sys.argv[2], sys.argv[3:]
    if case == "layer":
        g.layer(rest[0] == "on")
        # The mapping lives as long as a process holds it, the plugin does.
    elif case == "wear" and rest[0] in ("off", "drop"):
        getattr(g, rest[0])(*rest[1:])
    elif case == "log":
        print("\n".join(g.log()))
    elif case == "outline":
        print(g.ask(OUTLINE, label="outline"))
    elif case in ("first", "control"):
        raise SystemExit(0 if getattr(g, case)() else 1)
    else:
        answer = getattr(g, case)(*rest)
        print("\n".join(answer["rows"]) if isinstance(answer, dict) else answer)
