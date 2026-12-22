"""The same slow turn with a drawn bow over the water, once per variant of rays.py. For Nikolai's eye, plan 143.

    bow_turn.py <run folder> <label> <variant>...

The view swings 14 degrees to the right and back in 8 s, by the control rotation and not by the mouse, so every clip has the
same movement. The bow is drawn by the player's own attack action, held for the whole turn, and is let down by a sheathing
at the end. 4K, 60 frames per second, <run>/<label>_<variant>_turn.mp4.
"""
from pathlib import Path
import sys
import time

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1])]
from rays import Water  # noqa: E402

FRAMES = 480
TURN = """
 local pc=controller() local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_Attack.IA_Game_Combat_Attack")
 if not valid(pc) or not valid(input) or not valid(ia) then return "no input" end
 local pitch,yaw=arg:match("([%-%d.]+) ([%-%d.]+)") pitch,yaw=tonumber(pitch),tonumber(yaw)
 pc:SetIgnoreLookInput(true) local start=os.clock()
 local function frame()
  local t=os.clock()-start
  if t>9.6 or not valid(pc) then return end
  input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{})
  local s=t<1.2 and 0 or math.sin(math.min(1,(t-1.2)/8)*math.pi)
  pc:SetControlRotation({Pitch=pitch,Yaw=yaw+14*s,Roll=0})
  ExecuteInGameThreadAfterFrames(1,frame)
 end
 frame() return "turning"
"""


def main(folder, label, *variants):
    w = Water(folder)
    x, y, z, yaw, pitch = w.view
    try:
        for v in variants:
            w.use(v)
            film = w.record(f"{label}_{v}_turn", 10)
            time.sleep(.6)
            answer = w.lua(TURN, f"{pitch:.2f} {yaw:.2f}")
            assert answer == "OK turning", answer
            film.wait(40)
            time.sleep(3)
    finally:
        w.view = None  # the arrow has left, the view may differ by its recoil
        w.use("stock")


if __name__ == "__main__":
    main(*sys.argv[1:])
