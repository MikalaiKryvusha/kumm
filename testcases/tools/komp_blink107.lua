-- Test-only, inside the developer remote. Trigger the real Save event during a natural blink.
local cancel=...
local menu=FindFirstOf("WBP_Modern_CharacterCreationMenu_C")
assert(menu and menu:IsValid() and menu:IsVisible())
local hero=menu:GetOwningPlayer():K2_GetPawn()
local components=hero:K2_GetComponentsByClass(StaticFindObject("/Script/Engine.SkeletalMeshComponent"))
for _,item in ipairs(components) do
    local h=item:get()
    if h:IsValid() and h:GetClass():GetFName():ToString()=="VHumanoidHeadComponent" then
        local x=h:GetMorphTarget(FName("Blink"))
        if x<.45 then return "waiting" end
        local root=menu.PageSwitcher:GetParent():GetParent():GetParent()
        local box
        for i=0,root:GetChildrenCount()-1 do
            local w=root:GetChildAt(i)
            if w:GetFName():ToString()=="KCSShade" then box=w:GetChildAt(1) end
        end
        assert(box and box:IsVisible())
        local buttons={}
        local field
        for i=0,box:GetChildrenCount()-1 do
            local w=box:GetChildAt(i)
            if w:GetFName():ToString()=="KCSFileName" then field=w end
            if w:GetFullName():find('IDButtonText_C ') then buttons[#buttons+1]=w end
        end
        local expected=cancel and "KOMP107cancel" or "KOMP107blink"
        assert(field and field:IsVisible() and field:GetText():ToString()==expected)
        assert(#buttons==2 and buttons[1]:GetIsEnabled())
        buttons[1]:BP_OnClicked()
        if cancel then buttons[2]:BP_OnClicked() end
        return ("blink %.3f, cancel=%s"):format(x,tostring(cancel))
    end
end
error("No humanoid head")
