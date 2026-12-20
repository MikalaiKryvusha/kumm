# KrinikOblivionMagicLight — brighter spell light, on by default (0.4.1)

> **Created:** 2026-12-20 · Nikolai 03:22 «замедление ок, свет ок. Это будет поставкой 0.4.1, поэтому оно должно быть по умолчанию включенным» · 12:40 «и свет заклинаний в пак оформляй» · 13:16 «мне моя магия нравится. мод чужой не берем. Наш делаем» · «KrinikOblivionMagicLight» (the name is his) <!-- ru-ok: the owner's verbatim words -->
> **Parent:** OblivionRemastered plan 139 (hotfix 0.4.1), the approved probe `KUMM/testcases/tools/komp-editor/probes/probes51.lua`
> **Status:** inventory 2026-12-20 12:42 +03:00; mod 5758 rejected 13:16; the pak tool `OblivionRemastered/tools/pack050/spell_light_pak.py` builds `KrinikOblivionMagicLight_P` with every number accepted up to 13:16 (build 2026-12-20 13:17 +03:00)
> **Outbound:** the pak into the 0.4.1 build (both Full variants)

## What it does

Spells light their surroundings the way Nikolai approved in the run-51 probe (02:06–03:22): the projectile like a tall torch (2500 lm, fading in over 0.25 s),
a short bright flash where it hits (fire 7500 lm, shock 10 000 lm), a soft glow in the hand at the release, a brighter and longer hand glow for spells cast on
oneself or by touch, fire spells in the colour of the world's fire. The numbers are the probe's `MODES.proposed`, `SPELL_VALUES`, `SELF_HAND`, `TOUCH_HAND`,
`TOUCH_HIT`, `FIRE_LIGHT`.

## How the game makes the light (the base the mod changes)

KUMM game map, «Spell light»: the light is blueprint VARIABLES of the effect actors (`Use Point Light`, `Light Intensity` unitless = lm × 625 / 4π,
`Light Fade In/Out Duration`, `Light Lifetime` = the whole life, `Light Color Overide` / `Light Color`, `Attenuation Radius`), read by the bases
`BP_Spell_Casting` / `BP_Spell_Projectile` / `BP_Spell_AreaEffect`; a child class default (CDO) stores only what differs from its base.

## Architecture (rule 55)

- Values: a pak edit of the class defaults (the game's own data), built by a script from the game's paks so it can be re-applied after a game update
  (HOUSE_RULES rule 8). Values every class shares go into the three bases; per-spell values (colour, shock) into the child.
- What depends on the cast type at run time (self / touch hand light) and the frost fog branch cannot be a class default: decision pending (see Open).

## Open

- The run-time part: cast type and frost fog.
- The pak's name in the game's mod list is technical; Nikolai may rename it.
