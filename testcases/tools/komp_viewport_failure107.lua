-- Isolate a failed write from the real presets. All camera and editor calls are native.
local root="ue4ss/Mods/KrinikOblivionCharacterSaver/Scripts/"
local menu=FindFirstOf("WBP_Modern_CharacterCreationMenu_C")
assert(menu and menu:IsValid() and menu:IsVisible())
local faked={loadlib=function() return function() error("simulated failure before viewport write") end end}
local env=setmetatable({package=faked,require=function(name)
    assert(name=="shutter")
    return assert(loadfile(root.."shutter.lua"))()
end},{__index=_G})
local p=assert(loadfile(root.."portrait.lua","t",env))()
local before=menu:GetOwningPlayer():GetViewTarget():GetAddress()
local opacity=menu:GetRenderOpacity()
local ok=menu:GetIsEnabled()
p.take(menu,function()return menu end,function()error("Unexpected screenshot") end,function(message)
    assert(tostring(message):find("simulated failure",1,true))
    assert(menu:GetOwningPlayer():GetViewTarget():GetAddress()==before and menu:GetRenderOpacity()==opacity)
    assert(menu:GetIsEnabled()==ok)
    print("[KOMP viewport test] simulated failure restored target, opacity and enabled state\n")
end)
return "started"
