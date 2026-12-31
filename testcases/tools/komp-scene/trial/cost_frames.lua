-- The time of so many seconds of frames on the game thread: «start 6», then «read». In a scene the processor holds back the frame is the work of the game thread. [TESTED: 2027-01-01 · d30ruheart55a, d32rubarrel55a, d30rucand55a · testcases/reports/2026-12-31_coord55.md]
if arg == "read" then return KompFrames or "not yet" end
local seconds = tonumber(arg:match("start (%S+)"))
KompFrames = nil
local all, last, began, h = {}, os.clock(), os.clock(), nil
h = LoopInGameThreadAfterFrames(1, function()
  local now = os.clock()
  all[#all + 1] = (now - last) * 1000
  last = now
  if now - began > seconds then
    CancelDelayedAction(h)
    table.sort(all)
    local sum = 0
    for _, v in ipairs(all) do sum = sum + v end
    local med, extra = all[math.floor(#all / 2) + 1], 0 for _, v in ipairs(all) do if v > med + 8 then extra = extra + v - med end end KompFrames = string.format("mean %.2f worst %.0f extra %.0f", sum / #all, all[#all], extra)
  end
end)
return "measuring"
