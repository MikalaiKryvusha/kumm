-- One request. No topic chosen by position alone. The operator binds the full visible state.
local ticket, verb, reference, word, prior = arg:match("^(%x+) talk47 (%a+) (%x+) (%x+) (%S+)$")
assert(ticket and #ticket == 32 and #reference == 8 and #word % 2 == 0, "selector")
local function reply(...)
    return "talk\t"..ticket.."\t"..table.concat({...},"\t").."\tend"
end
local function hex(s)
    return (s:gsub(".",function(c) return ("%02x"):format(c:byte()) end))
end
local expected = word:gsub("..",function(s) return string.char(tonumber(s,16)) end)
local function addr(o)
    assert(valid(o), "invalid object")
    local n = o:GetAddress()
    assert(math.type(n) == "integer" and n > 0, "invalid address")
    return tostring(n)
end
local widget = StaticFindObject("/Script/UMG.Widget")
local user = StaticFindObject("/Script/UMG.UserWidget")
local function shown(o)
    return valid(o) and displayed(o,widget,user) and o:GetRenderOpacity() > 0
end
local function unique(class, visible)
    local found
    for _, o in ipairs(FindAllOf(class) or {}) do
        if valid(o) and (not visible or shown(o)) then
            assert(not found, "duplicate "..class)
            found = o
        end
    end
    return found
end
local entered = false
local function sample()
    local pc = controller()
    local h = pc:K2_GetPawn()
    assert(pc:IsLocalPlayerController() and not h:IsDead() and #pc.HostileAIs == 0
        and h.ActorValuesPairingComponent.ObjectRefComponent.FormIDInstance == 20, "wrong player")
    if verb == "journal" then
        local path, label
        for line in actions.widgets(expected):gmatch("[^\n]+") do
            local name, text = line:match("^(.-)\t(.+)$")
            if text == expected then
                local lower = name:lower()
                assert(not path and not lower:find("questadded",1,true)
                    and (lower:find("quest",1,true) or lower:find("journal",1,true)), "ambiguous journal")
                path, label = name, text
            end
        end
        assert(path, "missing journal text")
        return reply("journal",hex(path),hex(label))
    end
    local actor
    for _, obj in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
        if valid(obj) and obj.FormIDInstance == tonumber(reference,16) then
            assert(not actor and obj.TESForm.m_formID == 0x234B7, "duplicate or wrong Agni")
            actor = obj:GetOwner()
        end
    end
    assert(valid(actor) and actor.bHidden == false and not actor:IsDead()
        and addr(actor:GetWorld()) == addr(h:GetWorld()), "wrong actor")
    local root = unique("WBP_ModernMenu_Dialog_C", true)
    local vm = unique("VDialogueMenuViewModel", false)
    assert(root and root:IsActivated() and vm, "inactive dialogue")
    local identity = table.concat({addr(pc),addr(h),addr(h:GetWorld()),addr(actor),addr(root),addr(vm)}, ".")
    local speaker = vm.SpeakerName:ToString()
    local function line()
        return hex(vm.Subtitle:ToString():gsub("[\r\n\t]+"," "))
    end
    if verb == "listen" then
        assert(prior == identity and speaker == expected, "different speaker")
        return reply("line",identity,hex(speaker),line())
    end
    assert(verb == "review" or verb == "choose", "unknown mode")
    assert(not unique("WBP_ModernMenu_Message_C",true) and not unique("WBP_ModernMenu_QuestAdded_C",true)
        and not unique("WBP_ModernMenu_Container_C",true), "intervening window")
    if vm.bSubtitleVisibility == true and verb == "review" then
        return reply("speaking",identity,hex(speaker),line())
    end
    assert(vm.bSubtitleVisibility == false, "still speaking")
    local path = assert(root:GetFullName():match("^%S+ (.+)$")).."."
    local words, visible = {}, {}
    for row in actions.widgets(path):gmatch("[^\n]+") do
        local name, text = row:match("^%S+ (.-)\t(.+)$")
        if name and name:sub(1,#path) == path then
            words[text] = (words[text] or 0) + 1
            visible[#visible+1] = hex(text)
        end
    end
    assert(words[speaker] == 1, "wrong visible speaker")
    local options, ids, index = {}, {}, nil
    vm.Responses:ForEach(function(_, e)
        local item = e:get()
        local choice = item.ResponseText:ToString()
        local id = item.ResponseID
        assert(math.type(id) == "integer" and id >= 0 and not ids[id] and words[choice] == 1,
               "unconfirmed response")
        ids[id] = true
        if choice == expected then
            assert(index == nil, "ambiguous choice")
            index = #options
        end
        options[#options+1] = id.."="..hex(choice)
    end)
    assert(index ~= nil and #options < 100 and root:IsActivated(), "choice not available")
    local state = table.concat({identity,hex(speaker),line(),index,table.concat(options,","),
                                table.concat(visible,",")}, ";")
    if verb == "review" then return reply("options",state) end
    assert(state == prior, "dialogue changed")
    entered = true
    vm:RegisterSendClickedResponse(index)
    -- Take the first available subtitle in the action callback. A stale line is not a result.
    assert(valid(vm) and vm.SpeakerName:ToString() == speaker, "speaker changed after response")
    return reply("submitted",identity,hex(speaker),line())
end
local ok, result = pcall(sample)
if ok then return result end
if entered then error(result,0) end
return reply("refused",(tostring(result):gsub("[%c]", " ")))
