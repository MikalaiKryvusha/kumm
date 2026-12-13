-- Replay the actual mod callbacks with test doubles. Runtime UI is a separate check.
local base=arg[1] or "../OblivionRemastered/_work/plan96_magic"
local fmt=string.format
local function run(mode,intelligence,limited)
    local folder=base.."/"..mode.."/DynamicMagicCrafting/Scripts/"
    local config=dofile(folder.."config.lua")
    config.limitScaling=limited
    local settings,hooks={},{}
    local function record(cmd)
        local k,v=cmd:match("^SetGameSetting (%S+) (%S+)$")
        assert(k and tonumber(v),cmd)
        settings[k]=tonumber(v)
    end
    local actor={IsValid=function()return true end,ActorValuesPairingComponent={
        GetIntModifiedActorValue=function(_,n)assert(n==1);return intelligence end}}
    local env=setmetatable({
        require=function(n)if n=="OBRConsole" then return {ExecuteConsole=record} end assert(n=="config");return config end,
        FindFirstOf=function()return actor end,
        RegisterHook=function(k,cb)hooks[k:match(":(%w+)$")]=cb end,
        ExecuteWithDelay=function(ms,cb)cb() end,
        NotifyOnNewObject=function(k,cb)cb({GetFullName=function()
            return "WidgetBlueprintGeneratedClass /Game/UI/Modern/MenuLayer/EffectSettings/WBP_ModernMenu_EffectsSettings.WBP_ModernMenu_EffectsSettings_C"
        end})end
    },{__index=_G})
    assert(loadfile(folder.."main.lua","t",env))()
    local holder={SetMinMaxSliderValue=function(self,slider,min,max)
        assert(min<=max)
        self[slider:GetFullName()]=max
    end}
    local function wrap(obj)return {get=function()return obj end} end
    for _,name in ipairs({"magnitude","area","duration"})do
        hooks.SetMinMaxSliderValue(wrap(holder),wrap({GetFullName=function()return "spell_making_"..name end}))
    end
    if mode=="spells" then
        for key in pairs(settings) do assert(key:match("^fM%a%aCreated"),key) end
        assert(not hooks.GetIsSoulgemUsable and not hooks.RegisterSendClickedExit)
        assert(holder.spell_making_area==intelligence*2 and holder.spell_making_duration==intelligence*2.4)
    end
    return settings
end
for _,n in ipairs({50,100,150})do
    local raw=run("normal",n,false)
    local cap=run("normal",n,true)
    local trial=run("spells",n,false)
    assert(raw.fEnchantGrandLimit==n*32 and cap.fEnchantGrandLimit==math.min(n*32,3200))
    assert(raw.fSpellmakingGoldMult==math.max(0,6-0.06*n))
    assert(raw.fEnchantmentGoldMult==math.max(0,20-0.2*n))
    assert(cap.fSpellmakingGoldMult==math.max(1.5,raw.fSpellmakingGoldMult))
    assert(cap.fEnchantmentGoldMult==math.max(2,raw.fEnchantmentGoldMult))
    assert(trial.fMaxCreatedMag==n*2 and trial.fMaxCreatedArea==n*2 and trial.fMaxCreatedDur==n*2.4)
    print(fmt("INT %d | raw grand %g prices %g/%g | capped grand %g prices %g/%g | spells-only %g/%g/%g",n,
        raw.fEnchantGrandLimit,raw.fSpellmakingGoldMult,raw.fEnchantmentGoldMult,cap.fEnchantGrandLimit,
        cap.fSpellmakingGoldMult,cap.fEnchantmentGoldMult,trial.fMaxCreatedMag,trial.fMaxCreatedArea,trial.fMaxCreatedDur))
end
