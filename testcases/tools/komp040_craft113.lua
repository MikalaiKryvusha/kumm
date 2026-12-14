-- Run the packaged script against controlled menu events before the real-game test.
local module, config, console = ...
local int, writes, hooks, result = 50, {}, {}, {}
local player={ActorValuesPairingComponent={GetIntModifiedActorValue=function(_,n) assert(n==1);return int end},
              IsValid=function() return true end}
local ctrl={Player={},IsValid=player.IsValid}
local library={IsValid=player.IsValid,ExecuteConsoleCommand=function(_,object,cmd,controller,hidden)
    assert(object==ctrl.Player and controller==ctrl and hidden==true)
    local setting, value=cmd:match("^SetGameSetting (%w+) (%d+)$")
    assert(setting,cmd)
    writes[setting]=tonumber(value)
end}
function FindFirstOf() return player end
function StaticFindObject() return library end
function ExecuteInGameThread(fn) fn() end
function ExecuteWithDelay(_,fn) fn() end
function RegisterHook(name,fn) assert(not hooks[name]);hooks[name]=fn end
function NotifyOnNewObject(_,fn) _G.notify=fn end
package.preload.config=assert(loadfile(config))
package.preload.OBRConsole=assert(loadfile(console))
package.preload.UEHelpers=function() return {GetPlayerController=function()return ctrl end} end
assert(loadfile(module))()
local cfg=require("config")
notify({GetFullName=function()return "WidgetBlueprintGeneratedClass "..cfg.class end})
local function slider(kind)
    local widget={IsValid=player.IsValid, GetFullName=function() return "spell_making_"..kind end}
    local view={IsValid=player.IsValid,SetMinMaxSliderValue=function(self,w,low,high)
        assert(widget==w)
        assert(low==(kind=="magnitude" and 1 or 0))
        result[kind]=high
        hooks[cfg.slider]({get=function()return self end},{get=function()return w end})
    end}
    hooks[cfg.slider]({get=function()return view end},{get=function()return widget end})
end
ctrl.IsValid=function()return false end
hooks["/Script/Altar.VLevelChangeData:OnFadeToGameBeginEventReceived"]()
assert(next(writes)==nil)
ctrl.IsValid=player.IsValid
hooks["/Script/Altar.VEnchantmentMenuViewModel:RegisterSendClickOnSoulGemButton"]()
assert(writes.fEnchantGrandLimit==523)
for _,case in ipairs({{50,523,100,120},{100,800,200,240},{150,1077,269,323},{200,1239,310,372},{50,523,100,120}}) do
    int=case[1]
    hooks["/Script/Altar.VLevelChangeData:OnFadeToGameBeginEventReceived"]()
    slider("area");slider("duration");slider("magnitude")
    assert(result.magnitude==case[3] and result.area==case[3] and result.duration==case[4])
    assert(writes.fEnchantGrandLimit==case[2] and writes.fMaxCreatedDur==case[4])
    local strength=100+(int<100 and -1 or 1)*50*math.log(1+math.abs(int-100)/50)
    for k,n in pairs({Petty=120,Lesser=160,Common=240,Greater=400,Grand=800}) do
        assert(writes["fEnchant"..k.."Limit"]==math.floor(n*strength/100+.5))
    end
    for setting,_ in pairs(writes) do
        assert(not setting:find("Gold") and not setting:find("SoulLevel") and not setting:find("TimeScale"))
    end
end
print("PASS altar formula and callback fixtures")
