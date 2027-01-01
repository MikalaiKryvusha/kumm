-- Takes the tree of a trial away: the word is clear.
for _, k in ipairs({'KompTree', 'KompGifts'}) do if _G[k] and _G[k]:IsValid() then _G[k]:K2_DestroyActor() end _G[k] = nil end return 'cleared'
