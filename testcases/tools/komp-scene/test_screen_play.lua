-- Run screen.lua at the actual function boundary. No game, input bridge or saved state.
local source, scenario = ...
local function obj(n)
    local self = {n=n}
    function self:GetAddress() return self.n end
    function self:GetRenderOpacity() return self.alpha or 1 end
    function self:IsVisible() return true end
    function self:IsActivated() return true end
    function self:GetFullName() return self.path or "Object /Root" end
    return self
end
local function text(s) return {ToString=function() return s end} end
local function no() return false end
local pc, hero, target, info, ref, ret, sys = obj(1),obj(2),obj(3),obj(4),obj(5),obj(6),obj(7)
local layout=setmetatable({},{__index=function() return {GetActiveWidget=function() end} end})
local classes = {VTESObjectRefComponent={ref},VHUDInfoViewModel={info},VHUDReticleViewModel={ret}}
function valid(o) return o and o.n end
function displayed(o) return valid(o) end
function controller() return pc end
function FindAllOf(k) return classes[k] or {} end
function FindFirstOf(k) return {IsFreezing=no} end
function StaticFindObject(k) return k:find("UMG") and k or sys end
local function tree(class, children)
    local host,branch,box=obj(400),obj(401),obj(402)
    host.WidgetTree=branch
    branch.RootWidget=box
    function host:IsA(k) return k == "/Script/UMG.UserWidget" end
    function box:IsA(k) return k == "/Script/UMG.PanelWidget" end
    function box:GetChildrenCount() return #children end
    function box:GetChildAt(i) return children[i+1] end
    for _,w in ipairs(children) do function w:IsA(k) return k == "/Script/UMG.TextBlock" end end
    classes[class]={host}
    return host
end
pc.HostileAIs={}
pc.MyHUD={GetPrimaryGameLayout=function() return layout end}
pc.IsMoveInputIgnored=no
pc.IsLookInputIgnored=no
pc.PlayerCameraManager={GetCameraLocation=function() return {X=0,Y=100,Z=155} end}
function pc:K2_GetPawn() return hero end
function pc:SetControlRotation(r) assert(r.Pitch) end
hero.ActorValuesPairingComponent={GetIntModifiedActorValue=function() return 80 end}
hero.CapsuleComponent={GetScaledCapsuleRadius=function() return 30 end,GetScaledCapsuleHalfHeight=function() return 90 end}
function hero:GetWorld() return {GetFName=function()return text("L_Tamriel")end} end
function hero:K2_GetActorLocation() return {X=200,Y=0,Z=93} end
hero.IsDead=no
ref.FormIDInstance=16
ref.TESForm=obj(8)
ref.TESForm.m_formID=17
function ref:GetOwner() return target end
function target:GetActorBounds(_,c,e)
    c.X,c.Y,c.Z=0,0,scenario=="body" and 18 or 120
    e.X,e.Y,e.Z=40,40,c.Z
end
function sys:LineTraceSingle(_,a,b,channel,complex,ignore,debug,out)
    if a.X~=b.X or a.Y~=b.Y then return false end
    local roof = scenario=="roof" and a.Z>=205
    out.ImpactNormal={Z=1}
    out.ImpactPoint={Z=roof and 205 or 0}
    assert(b.Z<=0 and a.Z>=100)
    return true
end
local placed, sent = 0,0
function hero:K2_TeleportTo(p)
    assert(p.Z == 93, "placed on overhang")
    placed = placed+1
    return true
end
function hero:K2_GetActorRotation() return {} end
local mode = scenario=="roof" or scenario=="body"
function hero:GetLastHitObjectRefComponent() if not mode then return ref end end
function info:GetTargetedItemName() return text(scenario=="stale" and "Other" or "Chest") end
function info:GetTargetedDoorDestinationName() return text("") end
function ret:GetIsStealing() return scenario=="red" end
classes.TextBlock={}
for n,label in ipairs({"E","Open","Chest"}) do
    local w=obj(10+n)
    w.alpha=scenario=="faded" and 0 or 1
    w.path="TextBlock /Root.WBP_ModernHud_Info.WidgetTree_1.Item"..n
    function w:GetText() return text(label) end
    classes.TextBlock[n]=w
end
tree("WBP_ModernHud_Info_C", classes.TextBlock)
classes.TextBlock=nil
if scenario=="ambiguous" then classes.VHUDReticleViewModel[2]=ret end
local input=obj(15)
function input:InjectInputVectorForAction() sent=sent+1 end
classes.EnhancedInputLocalPlayerSubsystem={input}
-- A rider: the pawn is a horse without the parts of a hero. «riderless» is the same with nobody in the saddle.
if scenario=="rider" or scenario=="riderless" then
    local horse=obj(60)
    function horse:IsDead() error("the horse was asked") end
    function pc:K2_GetPawn() return horse end
    function pc:IsHorseRiding() return true end
    classes.BP_OblivionPlayerCharacter_C={scenario=="rider" and hero or nil}
end
local function hex(s) return (s:gsub(".",function(c)return ("%02x"):format(c:byte())end)) end
arg=("a"):rep(32).." "..(mode and "near" or "use").." "..hex("00000010").." "..hex("Chest\tE\tOpen")
local message=scenario=="buy" or scenario=="unnamed" or scenario=="single"
if message then
    local vm=obj(40)
    local prices=scenario=="single" and {"OK"} or {"Buy","Cancel"}
    vm.ButtonsText={ForEach=function(_,fn)
        for i,s in ipairs(prices) do fn(i,{get=function() return text(s) end}) end
    end}
    local labels={}
    for i,v in ipairs(prices) do
        labels[i]=obj(200+i)
        labels[i].GetText=function() return text(v) end
    end
    tree("WBP_ModernMenu_Message_C",labels)
    classes.VMessageMenuViewModel={vm}
    function vm:RegisterSendClickedButton(i)
        assert(i==(scenario=="buy" and 1 or 0))
        sent=sent+1
    end
    arg=("a"):rep(32).." press "..(scenario=="buy" and hex("Cancel") or "-").." -"
end
if scenario=="transfer" then
    local root=tree("WBP_ModernMenu_Container_C",{})
    local vm=obj(30)
    classes.VContainerMenuViewModel={vm}
    root.cont_take_maincontent=obj(31)
    local desk=true
    function vm:GetMenuType() return 1 end
    function vm:IsContainerTab() return desk end
    function vm:GetInventory() return {} end
    function vm:GetContainerItems() return {} end
    local inputNames={}
    function StaticFindObject(k)
        if k:find("IA_UI_Specific_ContainerMenu_") then
            local action=obj(32)
            action.name=k:match("%.IA_UI_Specific_ContainerMenu_(%a+)$")
            return action
        end
        return k
    end
    function input:InjectInputVectorForAction(ia) inputNames[#inputNames+1]=ia.name end
    local function step(verb,side)
        arg=("a"):rep(32).." "..verb.." "..hex(side).." "..hex("400.30")
        return assert(loadfile(source))()
    end
    assert(step("tab","hero"):find('"state":"refused"'))
    assert(step("expand","hero"):find('"state":"sent"'))
    root.cont_give_maincontent=obj(33)
    assert(step("expand","hero"):find('"state":"ok"'))
    assert(step("tab","hero"):find('"state":"sent"'))
    desk=false
    assert(step("tab","container"):find('"state":"sent"'))
    assert(table.concat(inputNames,",")=="Search,FocusInventory,FocusContainer")
    return
end
local menus = scenario=="magic" or scenario=="inventory" or scenario=="duplicate" or scenario=="back"
if menus then
    local menu, magic, list, selected, book = obj(50), obj(51), obj(52), obj(53), obj(54)
    local isMagic=scenario~="inventory"
    classes.WBP_ModernMenu_Player_C={menu}
    classes.WBP_ModernMenu_ContainerInventory_MainContent_C={magic}
    classes.WBP_ModernMenu_MagicMenu_C={magic}
    layout.GameMenuStack={GetActiveWidget=function()return menu end}
    function menu:GetClass() return {GetFName=function()return text("WBP_ModernMenu_Player_C")end} end
    function menu:GetViewModelRef() return menu end
    function menu:GetCurrentPage() return isMagic and 2 or 1 end
    function menu:RegisterCloseMenuHandler() sent=sent+1 end
    magic.Magic_Spell_List,magic.inv_cont_listview=list,list
    list.ListView=obj(55)
    function list.ListView:BP_GetSelectedItem() return selected end
    function list:GetSize() return 2 end
    function list:GetCurrentElementIndex() return 1 end
    function list:GetItemAt(i) return i==0 and book or selected end
    function list:NavigateToIndex(i) assert(i==1) sent=sent+1 end
    function book:GetProperties()return {InventoryIndex=23,Name=text(scenario=="duplicate" and "Target" or "Other")}end
    function selected:GetProperties()return {InventoryIndex=97,Name=text("Target")}end
    local function perform(action, word)
        arg=("a"):rep(32).." "..action.." "..hex(word).." "..hex("50")
        return assert(loadfile(source))()
    end
    if scenario=="back" then
        assert(perform("back","Magic"):find('"state":"sent"') and sent==1)
    elseif scenario=="duplicate" then
        assert(perform("pick","Target"):find('"state":"refused"') and sent==0)
    else
        assert(perform("pick","Target"):find('"state":"sent"') and sent==1)
        assert(perform("picked","Target"):find('"selected":true') and sent==1)
    end
    return
end
local ok,result=pcall(assert(loadfile(source)))
if mode then
    assert(ok and placed==1 and result:find('"state":"ok"'),result)
elseif scenario=="ambiguous" then
    assert(not ok and sent==0 and tostring(result):find("two models"),result)
elseif scenario=="riderless" then
    assert(not ok and sent==0 and tostring(result):find("without its rider"),result)
elseif scenario=="clean" or scenario=="buy" or scenario=="single" or scenario=="rider" then
    assert(ok and sent==1 and result:find('"state":"sent"'),result)
    assert((scenario=="rider") == (result:find('"riding":true')~=nil),result)
else
    assert(ok and sent==0 and result:find('"state":"refused"'),result)
end
