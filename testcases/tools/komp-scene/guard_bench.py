"""Install KOMP's gate safeguards in the local OblvBench command dispatcher."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BENCH = ROOT / ".work/komp_research/quest_actions/mods/ue4ss/OblvBench/Scripts/bench.lua"
BRIDGE = ROOT / ".work/komp_research/quest_actions/tools/BenchBridge.ps1"
ANCHOR = b"    local fn = V[verb]"
GUARD = b'''    -- KOMP #170. Dispatch confirmation does not mean the portal has closed.
    if rest:lower():find("forcecloseobliviongate", 1, true) then
        log("ACK " .. id .. " ERR forced portal closure disabled on KOMP stand")
        return
    end
    if verb == "activate" or verb == "gateactivate" then
        local ok, ready = pcall(function()
            local flags = {}
            for key, value in State(false):gmatch("(%w+)=(%S+)") do flags[key] = value end
            return flags.travel == "0" and flags.subloaded == "1" and flags.pawn == "1"
                and flags.loadscreen == "0" and flags.frozen == "0" and flags.menu == "0"
                and V.menus():match("^open=0 pm=0 flag=0")
        end)
        if not ok or not ready or (M.gateUntil and os.clock() < M.gateUntil) then
            log("ACK " .. id .. " ERR interaction blocked during transition or menu")
            return
        end
        if verb == "gateactivate" then
            M.gateUntil = os.clock() + 5
            verb = "activate"
        end
    end
'''


def install_dispatcher(path=BENCH):
    source = path.read_bytes()
    guard = GUARD.replace(b"\n", b"\r\n") if b"\r\n" in source else GUARD
    if source.count(ANCHOR) != 1 or source.count(b"function M.Run(line)") != 1:
        raise ValueError("Check the installed benchmark dispatcher")
    if guard + ANCHOR in source:
        return
    if b"KOMP #170" in source:
        raise ValueError("Inspect existing gate guard before updating")
    tmp = path.with_suffix(".guard-tmp")
    with tmp.open("xb") as stream:
        stream.write(source.replace(ANCHOR, guard + ANCHOR))
    tmp.replace(path)


def install():
    install_dispatcher()
    # Keep upstream defaults for other games and any explicit override.
    original = b"param([int]$GraceSec = 12)"
    replacement = (b"param([int]$GraceSec = 12)\r\n"
                   b"    if ($env:KOMP_PROFILE -and !$PSBoundParameters.ContainsKey('GraceSec')) { $GraceSec = 45 }")
    source = BRIDGE.read_bytes()
    if source.count(original) != 1 or source.count(b"function Stop-Game {") != 1:
        raise ValueError("Check the installed Stop-Game implementation")
    if replacement in source:
        return
    tmp = BRIDGE.with_suffix(".guard-tmp")
    with tmp.open("xb") as stream:
        stream.write(source.replace(original, replacement))
    tmp.replace(BRIDGE)


if __name__ == "__main__":
    install()
