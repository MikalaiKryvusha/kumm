-- The chest under the tree as the engine has it: where it stands, how it leans, hidden or not, and whether the tree of the module stands. arg: the number of the
-- plugin in the load order, two hexadecimal digits. One walk over the placed things for one question.
local out = {}
for _, r in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
  if valid(r) then
    local a, id = r:GetOwner(), tonumber(r.FormIDInstance) or 0
    if valid(a) and math.floor(id / 16777216) % 256 == tonumber(arg, 16) then
      local p, q, up = a:K2_GetActorLocation(), a:K2_GetActorRotation(), a:GetActorUpVector()
      out[#out + 1] = ("%08X %s at %.0f %.0f %.0f yaw %.1f pitch %.1f roll %.1f up %.3f %.3f %.3f scale %.2f %s"):format(id, a:GetClass():GetFName():ToString(),
        p.X, p.Y, p.Z, q.Yaw, q.Pitch, q.Roll, up.X, up.Y, up.Z, a:GetActorScale3D().X, a.bHidden and "HIDDEN" or "shown")
    end
  end
end
local trees = 0
for _, a in ipairs(FindAllOf("StaticMeshActor") or {}) do
  if valid(a) and valid(a.StaticMeshComponent) and not valid(a.StaticMeshComponent.StaticMesh) then
    local many = a:K2_GetComponentsByClass(StaticFindObject("/Script/Engine.InstancedStaticMeshComponent"))
    if #many > 10 then
      local p = a:K2_GetActorLocation()
      trees = trees + 1
      out[#out + 1] = ("tree at %.0f %.0f %.0f"):format(p.X, p.Y, p.Z)
    end
  end
end
return #out .. " trees " .. trees .. " | " .. table.concat(out, " | ")
