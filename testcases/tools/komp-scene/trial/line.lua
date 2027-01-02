-- [TESTED: 2027-01-02 · d54ruride72d · testcases/reports/2027-01-02_coord72.md#rider]
-- One line for the console of the game, arg as it is typed there. For a rider: the read of play.py fails on a horse and locks the channel.
local pc = controller()
StaticFindObject("/Script/Engine.Default__KismetSystemLibrary"):ExecuteConsoleCommand(pc.Player, arg, pc, true)
return "sent " .. arg
