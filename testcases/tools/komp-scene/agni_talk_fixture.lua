-- One response of a simulated dialogue. No desktop, process, or game channel.
local selector, fault = ...
local ref, speaker, subtitle, immediate, journal = io.read("l","l","l","l","l")
local function obj(n)
    return {GetAddress=function() return n end, id=n, GetRenderOpacity=function() return 1 end}
end
function valid(o) return o and o.id end
local function no() return false end
local function text(s) return {ToString=function() return s end} end
local pc, hero, world, actor, root, vm, comp = obj(1),obj(2),obj(3),obj(4),obj(5),obj(6),obj(7)
function controller() return pc end
function pc:IsLocalPlayerController() return true end
pc.HostileAIs = {}
function pc:K2_GetPawn() return hero end
hero.ActorValuesPairingComponent = {ObjectRefComponent={FormIDInstance=20}}
hero.IsDead, actor.IsDead = no, no
function hero:GetWorld() return world end
actor.GetWorld = hero.GetWorld
actor.bHidden = false
function comp:GetOwner() return actor end
comp.FormIDInstance = tonumber(ref,16)
comp.TESForm = {m_formID=fault == "appearance" and 3 or 0x234B7}
function root:IsActivated() return true end
function root:GetFullName() return "Dialog /Example.Dialog_C_5" end
function displayed(o) return o == root end
function StaticFindObject(s) return s end
function FindAllOf(k)
    return ({VTESObjectRefComponent={comp},WBP_ModernMenu_Dialog_C={root},VDialogueMenuViewModel={vm}})[k]
end
vm.bSubtitleVisibility = fault == "speaking"
vm.SpeakerName = text(fault == "other" and "Other" or speaker)
vm.Subtitle = text(subtitle)
local words, answers = {speaker}, {}
for i=1,tonumber(io.read("l")) do
    local name = io.read("l")
    local id = fault == "duplicateID" and 9 or 103-i
    answers[i] = {ResponseID=id,ResponseText=text(name)}
    if fault ~= "hidden" then words[#words+1] = name end
end
vm.Responses = {ForEach=function(_,fn)
    for i,answer in ipairs(answers) do fn(i,{get=function() return answer end}) end
end}
function vm:RegisterSendClickedResponse(position)
    assert(answers[position+1])
    io.stderr:write(answers[position+1].ResponseText:ToString())
    vm.Subtitle = text(immediate)
end
actions = {}
function actions.widgets(path)
    if path == journal then
        local row = "VAltarTextBlock /Example.WBP_ModernMenu_QuestJournal_C_5.Entry\t"..journal
        if fault == "duplicate" then return row.."\n"..row end
        if fault == "popup" then return (row:gsub("QuestJournal", "QuestAdded")) end
        return row
    end
    local rows = {}
    for i,s in ipairs(words) do rows[i] = "VAltarTextBlock "..path.."Item"..i.."\t"..s end
    return table.concat(rows, "\n")
end
arg = selector
io.write(assert(load(io.read("a")))())
