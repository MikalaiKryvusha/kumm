# [Spell Light Dynamic Shadows](https://www.nexusmods.com/oblivionremastered/mods/5758)

> **Created:** 2026-12-20 · Nikolai 2026-12-08 01:25 «еще мод был новый, в котором заклинания свет отбразываюют» (KUMM plan 63, phase 5 line: add to the candidates, download, measure the cost) — never done until 2026-12-20; 12:47 «был такой мод на нексусе и я просил брать его в сборку. еще давно»
> **Parent:** OblivionRemastered plan 139 (hotfix 0.4.1, spell light)
> **Status:** downloaded and read 2026-12-20 12:50; installed for a comparison 12:50; **rejected 13:16** — Nikolai «мне моя магия нравится. мод чужой не берем. Наш делаем» (our own spell light, `KrinikOblivionMagicLight`); removed from his install 13:17
> **Outbound:** Nikolai's choice: this mod, our brightness pak (`KrinikOblivionSpellLight_P`), or both

## Page (read 2026-12-20 12:49 through the debug Chrome, `kumm.mjs eval`; description only — the posts and bugs tabs not read yet)

Author iammrmikeman; version 1.0 (the file's own header says `1.1.0-STABLE-LUA-DEV1`); uploaded 2026-11-01, updated 2026-11-04; 39 endorsements,
1 095 unique downloads. Files: `Spell Light Dynamic Shadows 1.0 UE4SS STABLE` (file 24143, 9 KB, in the library as
`Spell Light Dynamic Shadows 1.0 UE4SS STABLE 5758 1.0 2026-11-04T01-33Z EiladLki9.zip`) and a `NEW` build for the newer UE4SS (file 24109).
Requirement: UE4SS. Install: `ue4ss/Mods/MagicProjectileLights/Scripts/main.lua`.
Description, verbatim excerpts: «Coloured, movable lights with dynamic shadow casting to magic effects. Casting glows illuminate your hands, travelling lights follow
projectiles through the world, and brief impact lights bring their bursts into the surrounding scene.» · «An eight-light budget for principal lights, with
travelling projectiles given priority.» · «No ESP/ESM plugin, spell damage changes, or global bloom and exposure edits.» · «Dynamic shadows use GPU time.» ·
«Casting and impact lights use short fades and may finish before the original particles disappear.»

## Code (main.lua, 825 lines, read 2026-12-20 12:50)

- Adds its OWN `PointLightComponent` to each supported spell visual (`AddComponentByClass`), lumens units, inverse-square falloff, dynamic shadows on;
  it does not change the game's own spell lights (the blueprint variables our pak edits). With our pak both would light: double light.
- Brightness per family × phase: projectile 5000 lm (fire 6000, frost 4000, shock 5000), radius 10 m; hand ×0.008 (≈ 40–48 lm, radius ×0.12);
  area hit ×0.15 (≈ 750–900 lm); hit effect ×0.08 (≈ 400 lm). Colours are the author's family palette, not the game's spell colours. Ember accents:
  up to 4 tiny unshadowed lights on spark emitters.
- Hooks: `RegisterCustomEvent` OnStartPlay / OnStopPlay / OnChangeLevel; `RegisterBeginPlayPostHook` and `RegisterEndPlayPreHook` (every actor in the
  game: class name lookup on BeginPlay, an address lookup on EndPlay); the player's `ReceiveTick` (every frame; returns at once with no live light);
  `RegisterLoadMapPreHook`; three controller hooks to find the player. Fades step in 4 steps by the player's tick delta.
- Keys: Ctrl+F8 on/off, Ctrl+F7 debug, Ctrl+F6 status, Ctrl+F10 shadows on/off — check against the pack's other bindings.
- Cost to measure (HOUSE_RULES rule 7): the per-actor BeginPlay/EndPlay hooks in a busy city and the GPU cost of up to 8 shadow-casting point lights in combat.
