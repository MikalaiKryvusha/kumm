-- KOMP editor stand: restart a Lua mod inside the running game (UE4SS global RestartMod, re-ue4ss docs «modmanagement»), so a new
-- version installed by komp_presets_install.py is tried in seconds instead of a full game restart (Nikolai 2026-12-20 00:18: «как ты
-- медленно разрабатываешь»). Usage: call.py kcsrestart [ModName], default KrinikOblivionCharacterSaver. Errors as text.
-- [TESTED: 2026-12-20 00:21 · title screen of the owner's Full RU: UE4SS.log «Reinstalling mod» → «Stopping mod … for uninstall» → the mod's
-- main.lua ran again within 14 ms (its NotifyOnNewObject registered anew) → «Mod … reinstalled»; a trailing «Could not find mod to reinstall»
-- is printed and changes nothing · testcases/reports/2026-12-20_komp_editor_restart38.md]
actions.kcsrestart = function(name)
    local ok, res = pcall(function()
        local mod = (name and name ~= "") and name or "KrinikOblivionCharacterSaver"
        assert(type(RestartMod) == "function", "RestartMod is not a Lua global here")
        RestartMod(mod)
        return "restart queued: " .. mod
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
