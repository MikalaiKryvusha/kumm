"""A master teaches a hero above 100, KUMM bug 288: Alawen and Marksman, before and after the repair. [NOT-TESTED in the game]

  komp_teacher.py guest <lock name>   inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed: two starts on the hidden
                                      desktop, `before` with the installed Bashed Patch, `after` with the six bytes of tools/pack050/teachers.py, then the
                                      installed file again, komp_swap.py. A pack that has the repair already gets the start `after` alone. About seven minutes

Each start: the hero gets Marksman 110 and gold, the task of the master is set as done, Alawen is put before him, he asks for a lesson. The window of the lesson is read
from its own widgets and the button is pressed by the widget's own call.
Cases: T1 the lesson opens with an open button · T2 the skill grows by one and gold goes · T3 neighbour, with Marksman 60 she teaches in both starts.
"""
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
import komp_session as session  # noqa: E402
import turn  # noqa: E402
from komp_swap import swapped  # noqa: E402

WORK, WHO = KUMM / ".work/teacher", os.environ.get("KOMP_TEACHER_WHO", "kumm-teacher")
turn.WHO = WHO
STEP = runpy.run_path(str(Path(os.environ.get("KOMP_TEACHER_BRANCH", KUMM / ".work/ft_lua_thread")) / "tools/pack050/teachers.py"))
PATCH = turn.GAME / STEP["PATCH"]
ALAWEN, TASK, MARKSMAN = "0003C15F", "TrainingMarksman", 28
LESSON = """
 local m for _,x in ipairs(FindAllOf("WBP_ModernMenu_Training_C") or {}) do if valid(x) and x:IsVisible() then m=x end end
 if not m then return "no lesson" end
 if arg=="press" then
  m:BndEvt__WBP_LegacyMenu_Skills1_training_button_training_K2Node_ComponentBoundEvent_1_CommonButtonBaseClicked__DelegateSignature(m.TrainingButton) return "pressed"
 end
 local out={}
 for _,n in ipairs({"CurrentSkillValue","TrainerSkillValue","Costs"}) do
  local ok,v=pcall(function() return m[n]:GetText():ToString() end) out[#out+1]=n.."="..(ok and v or "?")
 end
 return table.concat(out," ").." open="..tostring(m.TrainingButton:GetIsEnabled())
"""
# First the window of the lesson, then the talk behind it.
LEAVE = """
 local out={}
 for _,row in ipairs({{"VTrainingMenuViewModel","RegisterSendCloseButtonClicked"},{"VDialogueMenuViewModel","RegisterSendClickedCloseIcon"}}) do
  local vm=FindFirstOf(row[1]) out[#out+1]=row[1].."="..tostring(valid(vm) and pcall(function() vm[row[2]](vm) end))
 end
 return table.concat(out," ")
"""
# The lesson is an icon at the left of the talk and no answer of the list.
ICON = 'local vm=FindFirstOf("VDialogueMenuViewModel") if not valid(vm) then return "no talk" end vm:RegisterSendClickedTrainingIcon() return "asked"'
SKILL = 'return tostring(controller():K2_GetPawn().ActorValuesPairingComponent:GetIntModifiedActorValue(tonumber(arg)))'


def inside(name):
    """On the hidden desktop."""
    from run import POPUP, Run
    folder, language, after = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"], name.startswith("after")
    try:
        session.start(folder, WHO, turn.SAVES["full", language], language)
        run = Run(folder)
        run.g.ready()

        def lesson(skill, label):
            """What the window of the lesson says for this skill, and what one lesson gives."""
            run.g.console(f"player.setav marksman {skill}")
            time.sleep(.5)
            for _ in range(3):                          # in run before_0816 the first press went past her, the second one spoke
                if run.talk("Alawen")[-1] != "none":
                    break
            said = run.g.ask(ICON)
            if said == "asked":
                time.sleep(2)
                said = run.g.ask(LESSON)
            run.g.still(label, 1920)
            grown = 0        # the window of the talk stays behind the one of the lesson
            if "open=true" in said:
                run.g.ask(LESSON, "press")
                time.sleep(2)
                grown = int(run.g.ask(SKILL, str(MARKSMAN))) - skill
            run.say("SEE", f"{name} {label}", folder / f"{label}.webp")
            run.say("INFO", run.g.ask(LEAVE))
            time.sleep(3)
            return said, grown

        # The window of a new quest holds the world until its button is pressed. In run before_0803 it stood there and nobody could be spoken to.
        for line in (f"startquest {TASK}", *(f"setstage {TASK} {stage}" for stage in (10, 20, 100))):
            run.g.console(line)
            for _ in range(4):
                time.sleep(1.2)
                if run.g.ask(POPUP) == "no window":
                    break
        run.g.ready()
        run.g.console("player.additem 0000000F 60000")
        run.g.console(f"player.placeatme {ALAWEN} 1 130 0")
        time.sleep(4)
        said, grown = lesson(110, "above")
        works = "open=true" in said and grown == 1
        run.check(f"{name} T1 T2 a lesson at Marksman 110", works if after else not works and said != "no talk", said, f"the skill grew by {grown}")
        said, grown = lesson(60, "below")
        run.check(f"{name} T3 a lesson at Marksman 60", "open=true" in said and grown == 1, said, f"the skill grew by {grown}")
        session.say("RESULT", name, "FAILED: " + "; ".join(run.bad) if run.bad else "nothing failed")
    finally:
        if folder.exists():
            session.stop(folder)


def guest(who):
    os.environ["KOMP_TEACHER_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%H%M")

    def one(part):
        output = WORK / f"{part}_{stamp}.out"
        code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", f"{part}_{stamp}"]).returncode
        print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE|RESULT|ANSWERS) |Error|GONE", x)), "\nexit", code, flush=True)

    try:
        body = STEP["repaired"](PATCH.read_bytes())
    except ValueError as e:
        assert "255" in str(e), e
        one("after")
        return
    one("before")
    with swapped({PATCH: body}, WORK / "kept"):
        one("after")


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"guest": guest, "inside": inside}
    if step not in steps:
        raise SystemExit(__doc__)
    steps[step](*rest)
