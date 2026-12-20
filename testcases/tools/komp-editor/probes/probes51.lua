-- KOMP stand, run 51 (plan 139, 0.4.1 «more light from spell discharges»; Nikolai 2026-12-20 01:45–01:46: build the proposed brightness,
-- then he compares it with the game's own light in the cave of his save). A probe for that comparison, never shipped: the product is a pak
-- edit of the same blueprint variables once Nikolai has chosen the numbers.
--
-- How the game drives the light (game map, «Spell light»): every spell effect is a `VMagicSpellVFXBlueprint` actor; the projectile, the
-- casting effect in the hand and the area effect at the hit each own one point light, and its brightness is the actor's own blueprint
-- variable `Light Intensity` (unitless, the maximum of a fade curve) with `Light Fade In/Out Duration`; nothing writes it at run time.
-- So the probe sets those variables on each NEW effect actor right after its construction, before its OnStartPlay reads them — the same
-- data a pak edit of the class defaults changes. Event-driven: one callback per spawned effect, no per-frame work.
--
-- `kcsspell <mode>` sets the mode for the effects spawned from now on:
--   stock     — nothing is changed, the effects are only logged (the game's own light);
--   proposed  — hand 750 lm / 10 m, projectile 2500 lm (a tall torch) / 9 m, hit flash 7500 lm / 11 m fading out in 0.4 s;
--   low       — hand 500 lm / 10 m, projectile 1500 lm / 8 m, hit 5000 lm / 10 m, 0.3 s;
--   high      — hand 1000 lm / 10 m, projectile 4000 lm / 10 m, hit 10000 lm / 12 m, 0.5 s;
--   set H P X — hand H lm, projectile P lm, hit X lm (radii and fade of `proposed`).
-- `kcsspell` alone returns the mode and the last effect lines: kind, class, the game's own values, what was set.
-- Every line also goes to UE4SS.log as «[kcsspell] …»: the game's own values per class are the input of the pak edit.
-- Units: a point light's unitless intensity is candela × 625, and lumens = candela × 4π, so unitless = lm × 625 / 4π (UE
-- ULocalLightComponent::GetUnitsConversionFactor). Colours stay the school's, shadows stay as the game has them. [NOT-TESTED]

local LM_TO_UNITLESS = 625 / (4 * math.pi)
local SPELL_NATIVE = "/Script/Altar.VMagicSpellVFXBlueprint"
-- Base blueprint class → kind of light and the name of its light component (game map, «Spell light»).
local KINDS = {
    BP_Spell_Casting_C = {kind = "hand", light = "Casting Light"},
    BP_Spell_Projectile_C = {kind = "proj", light = "Projectile Light"},
    BP_Spell_AreaEffect_C = {kind = "hit", light = "Impact Light"},
    -- 03:04 «полоска здоровья не появляется» (a touch on the sheep): the hit effect has no lamp; it is logged only, to see whether a
    -- touch strikes at all and whom.
    BP_Spell_HitEffect_C = {kind = "struck"},
}
-- {lm, radius cm, fade-out s, light lifetime s}. Nikolai 02:07 «на стенку попавший фаербол долго еще там светится белым? не нужно это» ·
-- «в герое долго светится белый огонек после выпуска? не нужно это»: with `Light Lifetime` 0 the construction script gives the light the
-- whole particle effect's lifetime (seconds); a light we switch on gets its own: the hand until the release (≈ 0.35 s, run 51: casting
-- effect at 0.97 s, projectile at 1.32 s after the key), the hit a 0.1 s flash. The construction script keeps a lifetime above 0.
-- Nikolai 02:09 «в момент выпуска у героя можно сделать тише источник? важно чтобы именно летящий ярко светил. попадание в стену хорошо»:
-- the hand 750 → 250 lm; the projectile 2500 → 4000 lm / 10 m and its fade-in 0.5 → 0.05 s (proj = {lm, radius, fade-in}): a cave
-- flight to the wall lasts under 0.5 s, so with the game's 0.5 s fade-in the projectile never reached its brightness; the hit unchanged.
-- Nikolai 02:11 «а можно делать, чтобы разгорался по мере полета?»: the game's own fade-in curve does exactly that; 0.25 s — from zero at
-- the hand to full brightness a quarter-second into the flight (run 51 flights to the cave wall: 0.24–0.72 s).
local MODES = {
    -- Nikolai 02:13 «и давай яркость фаербола снизим до 2500»: the projectile 4000 → 2500 lm (a tall torch).
    -- Nikolai 2026-12-20 13:11 «не успевает разгореться? плохо»: the hit flash lived 0.1 s with the game's 0.1 s fade-in and peaked at ≈ 6 %
    -- (EXP-0701); now the shock's honest shape {lm, radius, fade-out, lifetime, fade-in}: up in 5 ms, full 7500 lm, out over 0.4 s.
    proposed = {hand = {250, 1000, 0.2, 0.35}, proj = {2500, 1000, 0.25}, hit = {7500, 1100, 0.4, 0.45, 0.005}},
    low = {hand = {150, 1000, 0.2, 0.35}, proj = {2500, 900, 0.25}, hit = {5000, 1000, 0.3, 0.1}},
    high = {hand = {400, 1000, 0.2, 0.35}, proj = {6000, 1200, 0.25}, hit = {10000, 1200, 0.5, 0.1}},
}
-- Per-spell values of the proposed mode, matched by a fragment of the effect's class name. Nikolai 02:17 «при пападании в стену
-- электроболта нужно ярче вспушку короткую, и при выпуске из руки ярче»: shock — hand 750 lm, hit 15 000 lm for 0.05 s + 0.15 s fade.
local SPELL_VALUES = {
    -- 02:19 «радиус вспышки при поадании в стену больше, и ещё ярче»: the shock hit 15 000 → 30 000 lm, 12 → 20 m.
    -- 02:21 the trace (02:20 «словно не становится ярче»): the hit peaked at 62 000 of 1 492 000 unitless (4 %, ≈ 1250 lm) for two
    -- frames, then 0 — `Light Lifetime` is the WHOLE life, fade-in and fade-out inside it, and 0.05 s cut the game's 0.1 s fade-in.
    -- Now hit = {lm, radius, fade-out, lifetime, fade-in}: fade-in 0.02 + hold 0.05 + fade-out 0.15 = 0.22 s at a real 15 000 lm peak.
    -- 02:23 «да, сейчас круто, но затухать нужно быстрее»: fade-out 0.15 → 0.06 s, the whole flash 0.22 → 0.12 s.
    -- 02:23 «давай пик 10 000»: the shock hit peak 15 000 → 10 000 lm.
    -- 02:24 «а можно нарастание вспышки короче?»: fade-in 0.02 → 0.005 s and `Light Delay` 0 (the trace showed the peak only
    -- 36–48 ms after the birth).
    -- Nikolai 2026-12-20 13:11 «давай наши снаряды сделаем ярче» · «Особенно лолния, фаербол, лед, остальные снаряды не трогаем»:
    -- the three projectiles {lm, radius, fade-in}: shock 5000 lm, fire 4000 lm, frost 3500 lm, all 12 m; the other projectiles keep 2500 lm / 10 m.
    ShockDamage = {hand = {750, 1000, 0.2, 0.35}, proj = {5000, 1200, 0.25}, hit = {10000, 2000, 0.06, 0.12, 0.005}},
    FireDamage = {proj = {4000, 1200, 0.25}},
    FrostDamage = {proj = {3500, 1200, 0.25}},
}
-- Nikolai 02:38 «теперь на себя увеличиваем»: a self-cast lights only the hand (run 51 log: WaterBreathing — no hit light on the hero),
-- so a self-cast hand gets its own brighter, longer glow {lm, radius, fade-out, lifetime}. `Casting Type` arrives with OnStartPlay
-- (BP_Spell «Store Spell Form & Gameplay Data»), so it is applied one frame after the birth; the tick reads these values every frame.
-- Trigger: one effect's birth; inputs: its cast type; N = 1 actor; cost: three property writes once.
local SELF_HAND = {1500, 1000, 0.3, 0.6}
-- `EVCastType` (usmap of run 51): Self 0, Touch 1, Target 2. Nikolai 02:46 «правь заклинания на касание»: a touch hand 750 lm, and the
-- touch point an honest flash {lm, radius, fade-out, lifetime, fade-in} reaching its peak (EXP-0701).
-- 03:00 «касание подними до 1500»: the touch hand 750 → 1500 lm (radius stays 10 m, «на себя и касания давай 10 метров» 02:59).
-- 03:01 «словно на овцу не действуют эти касания» · «она никак не загорается»: a touch hit spawns only `BP_Spell_HitEffect`, which has no
-- lamp; the hand is at the target at the contact, so its light lives on past the release (0.35 → 0.9 s, fade-out 0.4 s) to light it.
local TOUCH_HAND = {1500, 1000, 0.4, 0.9}
local TOUCH_HIT = {5000, 800, 0.2, 0.3, 0.005}
local CAST_SELF, CAST_TOUCH = 0, 1
local ROWS_KEPT = 24
-- The world's fire light colour as the game's torches carry it (sRGB 255 / 144 / 105 → linear, as `Light Color` stores it).
local FIRE_LIGHT = {R = 1.0, G = 0.279, B = 0.141, A = 1.0}
-- The shock form's main colour (linear 0.20 / 0.42 / 1.00, run 51 log) halfway to white (13:09). Linear, as `Light Color` stores it.
local SHOCK_LIGHT = {R = 0.60, G = 0.71, B = 1.0, A = 1.0}

local function kindOf(obj)
    local cls = obj:GetClass()
    for _ = 1, 8 do
        if not (cls and cls:IsValid()) then return nil end
        local k = KINDS[cls:GetFName():ToString()]
        if k then return k end
        cls = cls:GetSuperStruct()
    end
end

-- Nikolai 02:06 «а чего от фаербола белый свет???» (run 51): every light takes its colour from `Light Color Overide` (0–2 the spell
-- form's colours, 3 the `Light Color` variable). The fire projectile uses 3 with an orange `Light Color` (1, 0.35, 0.1); the hand and hit
-- lights the game ships switched off still carry the default white. A light we switch on takes the colour source of the same spell's
-- projectile (class default, never changed by this probe); a spell with no lit projectile falls back to the form's main colour.
local function projectileColour(obj, suffix)
    local path = obj:GetClass():GetFullName():match("%s(%S+)$") or ""
    local pkg, name = path:match("^(.-)%.(.+)_C$")
    if not name or name:sub(-#suffix) ~= suffix then return nil end
    local base = name:sub(1, #name - #suffix)
    local cdo = StaticFindObject(pkg:sub(1, #pkg - #suffix) .. "_Projectile.Default__" .. base .. "_Projectile_C")
    if not (cdo and cdo:IsValid() and cdo["Use Point Light"]) then return nil end
    local c = cdo["Light Color"]
    return {ovr = cdo["Light Color Overide"], colour = {R = c.R, G = c.G, B = c.B, A = c.A}}
end

local function remember(line)
    local S = KompSpellState
    S.rows[#S.rows + 1] = line
    if #S.rows > ROWS_KEPT then table.remove(S.rows, 1) end
    print("[kcsspell] " .. line .. "\n")
end

-- Runs inside the construction of a new effect actor (UE4SS post-hook of StaticConstructObject): the class defaults are already copied,
-- the construction script and OnStartPlay have not run yet.
local function onNewEffect(obj)
    local S = KompSpellState
    if not S or obj:GetFName():ToString():sub(1, 9) == "Default__" then return end
    local k = kindOf(obj)
    if not k then return end
    local cls = obj:GetClass():GetFName():ToString()
    if k.kind == "struck" then
        ExecuteInGameThreadAfterFrames(2, function()
            if not obj:IsValid() then return end
            local target = obj["CollidedActor"]
            remember(string.format("struck %s cast=%s onActor=%s target=%s", cls, tostring(obj["Casting Type"]),
                tostring(obj["Is Target An Actor"]), (target and target:IsValid()) and target:GetFName():ToString() or "none"))
        end)
        return
    end
    local stock = string.format("use=%s I=%.1f in=%.2f out=%.2f life=%s", tostring(obj["Use Point Light"]), obj["Light Intensity"],
        obj["Light Fade In Duration"], obj["Light Fade Out Duration"], k.kind == "proj" and "-" or string.format("%.2f", obj["Light Lifetime"]))
    local want = S.values and S.values[k.kind]
    if want and S.mode == "proposed" then
        for fragment, v in pairs(SPELL_VALUES) do
            if cls:find(fragment, 1, true) and v[k.kind] then want = v[k.kind] end
        end
    end
    local set = "stock"
    if want then
        -- Run 51 (02:05): the game ships the fire spell's hand and hit lights switched off (`Use Point Light` false), only the
        -- projectile lights (3000 unitless ≈ 60 lm). The proposal turns both on.
        -- Nikolai 02:16 «жлектрический болт не светит при полете - плохо»: the shock projectile ships with its light off and a black
        -- `Light Color` (0, 0, 0); switched on, it gave no light. A projectile light the game had off takes the form's main colour.
        if k.kind == "proj" and not obj["Use Point Light"] then
            obj["Light Color Overide"] = 0
            stock = stock .. " colour<-form main (light was off)"
        end
        obj["Use Point Light"] = true
        obj["Light Intensity"] = want[1] * LM_TO_UNITLESS
        if k.kind ~= "proj" then
            local p = projectileColour(obj, k.kind == "hand" and "_Casting" or "_AreaEffect")
            if p then
                obj["Light Color Overide"] = p.ovr
                obj["Light Color"] = p.colour
            else
                obj["Light Color Overide"] = 0
            end
            stock = stock .. (p and string.format(" colour<-projectile ovr=%s %.2f,%.2f,%.2f", tostring(p.ovr), p.colour.R, p.colour.G,
                p.colour.B) or " colour<-form main (no lit projectile)")
        end
        -- Nikolai 02:11 «словно цвет фаербола отличается от цвета костров и факелов»: run 51 `kcsnear` — tall torches 254–255 / 144–145 /
        -- 104–107, burning rubble 255 / 143 / 102, the fire spell 255 / 160 / 89. Fire spells take the world's fire colour (linear of
        -- 255 / 144 / 105) for all three lights; other schools keep their projectile's colour.
        if cls:find("Fire", 1, true) then
            obj["Light Color Overide"] = 3
            obj["Light Color"] = FIRE_LIGHT
            stock = stock .. " colour<-world fire 255,144,105"
        end
        -- Nikolai 2026-12-20 13:09 «для наших заклинаний, связанных с электро, можно синий сместить чуть больше в белый?»: shock spells
        -- (damage and shield) take their form's blue halfway to white, in all three lights.
        if cls:find("Shock", 1, true) then
            obj["Light Color Overide"] = 3
            obj["Light Color"] = SHOCK_LIGHT
            stock = stock .. string.format(" colour<-shock %.2f,%.2f,%.2f", SHOCK_LIGHT.R, SHOCK_LIGHT.G, SHOCK_LIGHT.B)
        end
        if k.kind ~= "proj" then
            obj["Light Fade Out Duration"] = want[3]
            obj["Light Lifetime"] = want[4]
        end
        if k.kind == "hit" then obj["Attenuation Radius"] = want[2] end
        if k.kind == "hit" and want[5] then
            stock = stock .. string.format(" delay=%.3f", obj["Light Delay"])
            obj["Light Fade In Duration"] = want[5]
            obj["Light Delay"] = 0
        end
        if k.kind == "proj" and want[3] then obj["Light Fade In Duration"] = want[3] end
        set = string.format("set %d lm = %.0f unitless, radius %d", want[1], want[1] * LM_TO_UNITLESS, want[2])
    end
    -- The light component exists only after the construction script: read it (and set the radius) one frame later.
    ExecuteInGameThreadAfterFrames(1, function()
        if not obj:IsValid() then remember(k.kind .. " " .. cls .. " " .. stock .. " | " .. set .. " | gone"); return end
        local c = obj[k.light]
        local comp = "no light"
        -- Nikolai 02:06 «а чего от фаербола белый свет???»: where each light takes its colour (override 0–2 the form's colours, 3 `Light Color`).
        local function rgb(v) return v and string.format("%.2f,%.2f,%.2f", v.R or -1, v.G or -1, v.B or -1) or "nil" end
        local colours = string.format("ovr=%s lc=%s main=%s second=%s life=%s", tostring(obj["Light Color Overide"]), rgb(obj["Light Color"]),
            rgb(obj["Form MainColor"]), rgb(obj["Form SecondColor"]), k.kind == "proj" and "-" or string.format("%.2f", obj["Light Lifetime"]))
        -- Nikolai 02:28 «лед, слишком долго на стене светится»: a frost spell with an area leaves a cold fog (`IsFogProjectile`, set in
        -- OnStartPlay: area ≠ 0 and the target is not a shambles); its tick then keeps the light at full until the fog ends and ignores
        -- `Light Lifetime` (BPCI_Spell_FrostDamage_AreaEffect ubergraph). After OnStartPlay has chosen the fog visuals, the flag is cleared,
        -- so the light takes the ordinary flash path; the fog itself stays.
        local castType = obj["Casting Type"]
        if want and k.kind == "hand" and castType == CAST_SELF then
            obj["Light Intensity"] = SELF_HAND[1] * LM_TO_UNITLESS
            obj["Light Fade Out Duration"] = SELF_HAND[3]
            obj["Light Lifetime"] = SELF_HAND[4]
            set = set .. string.format(" | self-cast: %d lm %.1f s", SELF_HAND[1], SELF_HAND[4])
        end
        if want and castType == CAST_TOUCH and k.kind ~= "proj" then
            local v = k.kind == "hand" and TOUCH_HAND or TOUCH_HIT
            obj["Light Intensity"] = v[1] * LM_TO_UNITLESS
            obj["Light Fade Out Duration"] = v[3]
            obj["Light Lifetime"] = v[4]
            if v[5] then obj["Light Fade In Duration"] = v[5] end
            if c and c:IsValid() then c:SetAttenuationRadius(v[2]) end
            set = set .. string.format(" | touch: %d lm %.2f s", v[1], v[4])
        end
        set = set .. " cast=" .. tostring(castType)
        if want and k.kind == "hit" and obj["IsFogProjectile"] then
            obj["IsFogProjectile"] = false
            set = set .. " fog light -> flash"
        end
        if c and c:IsValid() then
            comp = string.format("radius=%.0f shadows=%s units=%s comp=%d,%d,%d %s", c.AttenuationRadius, tostring(c.CastShadows),
                tostring(c.IntensityUnits), c.LightColor.R, c.LightColor.G, c.LightColor.B, colours)
            if want and k.kind ~= "hit" then c:SetAttenuationRadius(want[2]) end
        end
        remember(k.kind .. " " .. cls .. " " .. stock .. " " .. comp .. " | " .. set)
    end)
    -- Nikolai 02:20 «словно не становится ярче … или ты не то крутишь, или мало крутим»: the hit light's real intensity frame by frame
    -- (one sample per frame for 60 frames), to see the peak it actually reaches with its fade-in, lifetime and fade-out.
    if k.kind == "hit" then
        local samples, t0 = {}, os.clock()
        local function sample(n)
            if not obj:IsValid() or n > 60 then
                local peak = 0
                for _, s in ipairs(samples) do if s[2] > peak then peak = s[2] end end
                local parts = {}
                -- Every frame for the first 12 (the onset), then every third.
                for i = 1, #samples do
                    if i <= 12 or i % 3 == 0 then parts[#parts + 1] = string.format("%.0fms:%.0f", samples[i][1], samples[i][2]) end
                end
                remember(string.format("hit curve %s: peak %.0f of %.0f set | %s", cls, peak, want and want[1] * LM_TO_UNITLESS or -1,
                    table.concat(parts, " ")))
                return
            end
            local c = obj[k.light]
            if c and c:IsValid() then samples[#samples + 1] = {(os.clock() - t0) * 1000, c.Intensity} end
            ExecuteInGameThreadAfterFrames(1, function() sample(n + 1) end)
        end
        ExecuteInGameThreadAfterFrames(1, function() sample(1) end)
    end
    -- The form's colours arrive with OnStartPlay: read the colour sources again a little later.
    ExecuteInGameThreadAfterFrames(20, function()
        if not obj:IsValid() then return end
        local function rgb(v) return v and string.format("%.2f,%.2f,%.2f", v.R or -1, v.G or -1, v.B or -1) or "nil" end
        local c = obj[k.light]
        local now = (c and c:IsValid()) and string.format("%d,%d,%d", c.LightColor.R, c.LightColor.G, c.LightColor.B) or "no light"
        remember(string.format("%s colour 20f: comp=%s ovr=%s lc=%s main=%s second=%s third=%s", k.kind, now, tostring(obj["Light Color Overide"]),
            rgb(obj["Light Color"]), rgb(obj["Form MainColor"]), rgb(obj["Form SecondColor"]), rgb(obj["Form ThirdColor"])))
    end)
end

-- The remote re-reads this file on every call, but the hook is registered once: it calls the global, which each read replaces, so an
-- edited probe takes effect on the next call without a game restart.
KompSpellOnNew = onNewEffect
KompSpell = nil -- the first hook of run 51 (02:04) called its own copy of the function, which reads this name: now it does nothing

-- Nikolai 03:21 «а почему свет магии блять пропал?!»: after a game restart I did not arm the switch. The switch now arms itself, in the
-- proposed mode, on the first remote call of a game session (this file is read on every call); `kcsspell stock` still turns it off.
if not KompSpellHook2 then
    KompSpellState = KompSpellState or {mode = "proposed", values = MODES.proposed, rows = {}}
    KompSpellHook2 = true
    NotifyOnNewObject(SPELL_NATIVE, function(obj)
        local fine, err = pcall(KompSpellOnNew, obj)
        if not fine then print("[kcsspell] ERROR " .. tostring(err) .. "\n") end
    end)
end

actions.kcsspell = function(arg)
    local ok, res = pcall(function()
        KompSpellState = KompSpellState or {mode = "stock", rows = {}}
        local S = KompSpellState
        if not KompSpellHook2 then
            KompSpellHook2 = true
            NotifyOnNewObject(SPELL_NATIVE, function(obj)
                local fine, err = pcall(KompSpellOnNew, obj)
                if not fine then print("[kcsspell] ERROR " .. tostring(err) .. "\n") end
            end)
        end
        local words = {}
        for w in tostring(arg or ""):gmatch("%S+") do words[#words + 1] = w end
        if words[1] == "stock" then
            S.mode, S.values = "stock", nil
        elseif MODES[words[1] or ""] then
            S.mode, S.values = words[1], MODES[words[1]]
        elseif words[1] == "set" then
            local h, p, x = tonumber(words[2]), tonumber(words[3]), tonumber(words[4])
            assert(h and p and x, "usage: kcsspell set <hand lm> <projectile lm> <hit lm>")
            local base = MODES.proposed
            S.mode = string.format("set %d/%d/%d", h, p, x)
            S.values = {hand = {h, base.hand[2], base.hand[3], base.hand[4]}, proj = {p, base.proj[2], base.proj[3]},
                hit = {x, base.hit[2], base.hit[3], base.hit[4]}}
        elseif words[1] then
            error("unknown mode " .. words[1])
        end
        return "mode=" .. S.mode .. " | " .. table.concat(S.rows, " | ")
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
