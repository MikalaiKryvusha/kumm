# Bug 314 — The English edition shows Russian words on inventory pictures

**Status:** 🔴 OPEN, seen in the art and in the catalogue, 2026-12-26 21:41 Minsk · found by Nikolai
**Severity:** S2, player-visible in every English Full of 0.5.0, not published yet
**Version/build:** Full 0.5.0, candidate b1866ce84ae0, private 53ff86b
**When/context:** [OWNER] 26 December 2026 21:41 Minsk · «Иконки Мука и Пиво в англ и в ру версию разные станут?»
**Fixing:** before the pack 0.5.0, the shots in the first English start, plan 187 of OblivionRemastered, line F

## Symptom

- **Steps:** English Full, a sack of flour or a bottle of ale lies in the bag.
- **Expected:** the picture has the words of the English texture of the game.
- **Actual:** the sack says «МУКА», the bottle «Пиво».

## Forensics

The pictures were taken in the Russian game. `own_icons/clutter/t_iconflour.webp` and `t_iconbeer.webp` have one version each, and the three archives of pictures are byte for byte the same in all four Full variants (1bce62dae1, 8839958ab6, 9a589434c9 in the candidate). The Russian words come from SFRusTranslationTextures_P, 256 textures. Of these the ones on things a hero carries: T_ingredflour_A · T_beerbottle_D · T_alebottle_D · T_meadbottle_D · T_brandybottle_D · T_winebottle01_D, 02 and 03 · T_broadsheet01_D · T_goldcoin01_D. Signs, posters and walls are no items.

## Fix plan

✅ **Decided.** [OWNER] 26 December 2026 21:45 Minsk · «Все русские иконки переснять в англ вариантом с точно таким же светом, и в англ сборку ставятся англ наборы иконок, а ру версию сборки (текст) ставятся ру иконки». [AI] The language of the text decides, not the voice: both voices with English text take the English set, both with Russian text the Russian one. [/AI]

- [ ] Look at the picture of every thing with one of these textures: flour 649, ale 584, wine 772, the coin, the newspapers, mead, brandy, both vintages. Name those with Russian words. Card 584 is called «Эль» and its bottle says «Пиво»: is the model that of this very item?
- [ ] In the English start shoot them with the light, the view and the exposure of the Russian picture he has accepted, so that the word alone differs. Compare the two outlines.
- [ ] The composer gets a second set for the English text, both voices: the row that is Russian alone, `RUSSIAN` in build.py, shows the way. The Russian archive stays byte for byte as it is.
- [ ] Guard: a thing whose texture lies in SFRusTranslationTextures has a picture for each language, else the composer refuses. Proved on the build of today, which has to be red.
- [ ] The English gallery of pictures and the English half of the notes take the English ones.
- [ ] English start: flour and ale in the bag, read by eye.
