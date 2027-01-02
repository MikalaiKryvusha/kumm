# Idea 58 · A flash of light when an enchanted weapon hits a living thing

**Created:** 2 January 2027, 20:12 Minsk, coordinator 81 · **Status:** ordered by KRINIK, first the question whether the game has it already · **Version:** 0.7.0, «По свету от ударов оружия - делаем в 0.7.0 это тоже», 20:13 · helper help81 reads the files, [hit_light_070]
**Parent:** [his backlog](48_wishes_from_his_words.md) · [how the light of a spell is driven](../../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md)

[OWNER] 2 January 2027 20:11 Minsk · «Запрос на мод (вообще, проверить, может уже такое есть в игре, или если нет - тогда делаем) - если бьют существо мечом, или другим холодным оружием, или луком с каким-нибудь магическим эффект - огонь, лёд, молния так далее - хочется, чтобы при ударе по существу появлялась такая же вспышка света соответствующего магическому эффекту, как мы делали для болтов магии при попадании в стену.»

## Known by the files, not seen in the game

The game map of 20 December 2026: BP_Spell_Projectile_C, BP_Spell_Casting_C and BP_Spell_AreaEffect_C carry a light, BP_Spell_HitEffect_C has none. The hit of an enchanted blade or arrow is likely to use the same HitEffect.

## Goal and acceptance

- Situation. A dark cave, a creature, a sword with fire, a bow with an arrow of frost, a staff of shock.
- Action. One hit with each.
- Result. At the moment of the hit a short light in the colour of the effect falls on the creature and on the walls. A plain sword gives none.
- Check. Two frames, before and at the hit, and the cost of ten hits in a second on the game thread.

Maintain: his rule of 2 January 18:38, the light is born with the effect of the hit itself and nothing is asked in a frame.

## Plan

- [ ] Is it there? Film one hit each with fire, frost and shock in a dark room on the installed build.
- [ ] Who makes the effect of a weapon's enchantment, its class, its event, its colour. By the files first.
- [ ] The way of our light for bolts that hit a wall: reuse its code and its table of colours.
- [ ] His yes to the look, then the code, the cost, the notes.
