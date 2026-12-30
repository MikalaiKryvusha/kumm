# Bug 314 — The English edition shows Russian words on inventory pictures

## Static gallery correction · 30 December

INTENT: the existing export selects one set of pictures before translating the captions. English text requires the English art at either voice setting. [The static gallery contract](../plans/komp050_icons.md#full-gallery-review-25-december-2026) keeps decisions in the browser. The current private template also fails the old public export with "Public build still includes a network save path".

- [x] Both voices checked from files, both languages exercised on the installed game with SynthVoiceRu. The [English newspaper](../testcases/reports/2026-12-30_coord46.md#english-text-with-synthvoiceru) is a Note under Miscellaneous. The owner approved the list thumbnails. Do not repeat.
- [x] [Static export and review fixes](../testcases/reports/2026-12-30_coord46.md#static-gallery). The former path reused the same image set in both languages and read an outdated input by default. TWINS: searched the generator, its private source and both language outputs for shared image selection and localStorage keys. Both languages use the new static template. The private review path remains separate.
- [ ] Publish only under the owner's authority. The corrected exports are local. Verify the actual hosted gallery after deployment.

**Status:** 🟡 In-game thumbnails accepted. Public gallery deployment remains open. See the 30 December update above. The original f17 record follows.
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

**Looked at, 27 December 2026, without the game:** of all pictures only three show Russian words, `t_iconbeer`, `t_iconflour` and `t_iconbroadsheet`. The label of `t_iconwine` has grapes and no word, its texture is the same in both languages there. Two more findings, both for Nikolai to decide:

- **Ale and mead have the picture of the beer,** so the bag shows a bottle that says «Пиво» for both. Their models are bottles of their own, `SM_alebottle` and `SM_meadbottle`.
- **The coin speaks English in the Russian pack too:** its picture reads PRAISE BE AKATOSH, the texture of the translation «СЛАВА АКАТОШУ». Not yet looked at in the Russian game.

The accepted pictures come back to the pixel from their raw shots by `.work/pack15/words_cut.py`, the plan of the English shoot is `.work/pack15/words_plan.json` with two controls without words. The step of the composer and its guard are written, `tools/pack050/english_words.py` of the private half, they wait for the three English pictures.

## Fix plan

✅ **Decided.** [OWNER] 26 December 2026 21:45 Minsk · «Все русские иконки переснять в англ вариантом с точно таким же светом, и в англ сборку ставятся англ наборы иконок, а ру версию сборки (текст) ставятся ру иконки». [AI] The language of the text decides, not the voice: both voices with English text take the English set, both with Russian text the Russian one. [/AI]

- [ ] Look at the picture of every thing with one of these textures: flour 649, ale 584, wine 772, the coin, the newspapers, mead, brandy, both vintages. Name those with Russian words. Card 584 is called «Эль» and its bottle says «Пиво»: is the model that of this very item?
- [ ] In the English start shoot them with the light, the view and the exposure of the Russian picture he has accepted, so that the word alone differs. Compare the two outlines.
- [ ] The composer gets a second set for the English text, both voices: the row that is Russian alone, `RUSSIAN` in build.py, shows the way. The Russian archive stays byte for byte as it is.
- [ ] Guard: a thing whose texture lies in SFRusTranslationTextures has a picture for each language, else the composer refuses. Proved on the build of today, which has to be red.
- [ ] The English gallery of pictures and the English half of the notes take the English ones.
- [ ] English start: flour and ale in the bag, read by eye.
