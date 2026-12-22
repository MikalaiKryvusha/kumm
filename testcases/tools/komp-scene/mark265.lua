-- Single-shot D3D12 correlation at a still, unarmed-by-default developer stand.
-- Keep only identity strings and primitive properties across the capture.
return function(pc,list,mode)
    if pc.POV~=0 or #list>20 then return "wrong view or count" end
    local function key(c) return c:GetFullName().."@"..tostring(c:GetAddress()) end
    local function description(c) return c:GetOwner():GetFName():ToString().."/"..c:GetFName():ToString() end
    if mode=="untag" then
        if not KTags265 then return "empty" end
        for _,c in ipairs(list) do
            local t=KTags265[key(c)]
            if t and c.CustomDepthStencilValue==t.tag then
                c:SetRenderCustomDepth(t.enabled)
                c:SetCustomDepthStencilValue(t.value)
                if c.CustomDepthStencilValue==t.value and c.bRenderCustomDepth==t.enabled then
                    KTags265[key(c)]=nil
                end
            end
        end
        if next(KTags265) then return "not restored" end
        KTags265=nil
        return "restored"
    end
    local rows={}
    for _,c in ipairs(list) do
        rows[#rows+1]=description(c).."="..c.CustomDepthStencilValue.."/"..tostring(c.bRenderCustomDepth)
    end
    if mode=="peek" then return table.concat(rows," | ") end
    if KTags265 then return "pending" end
    local tags={}
    for i,c in ipairs(list) do
        if c.bRenderCustomDepth or c.CustomDepthStencilValue~=0 then return "in use "..rows[i] end
        tags[key(c)]={enabled=c.bRenderCustomDepth,value=c.CustomDepthStencilValue,tag=220+i}
    end
    KTags265=tags
    for i,c in ipairs(list) do
        c:SetCustomDepthStencilValue(tags[key(c)].tag)
        c:SetRenderCustomDepth(true)
        rows[i]=description(c).."="..c.CustomDepthStencilValue.."/"..tostring(c.bRenderCustomDepth)
    end
    return table.concat(rows," | ")
end
