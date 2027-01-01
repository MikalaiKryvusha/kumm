-- Takes the tree away that the module itself has planted, in the open game of a run, so that mod_trial.py can show another place alone.
local gone = 0
for _, a in ipairs(FindAllOf("StaticMeshActor") or {}) do
  if valid(a) and valid(a.StaticMeshComponent) and not valid(a.StaticMeshComponent.StaticMesh) then
    if #a:K2_GetComponentsByClass(StaticFindObject("/Script/Engine.InstancedStaticMeshComponent")) > 10 then a:K2_DestroyActor() gone = gone + 1 end
  end
end
return "felled " .. gone
