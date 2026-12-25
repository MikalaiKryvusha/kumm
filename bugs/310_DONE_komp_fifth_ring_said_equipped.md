# Bug 310 — A fifth ring on a quick key is refused, and the screen says it is on

**Status:** ✅ DONE, build 4 of KrinikOblivionFourRings, seen in the game
**Severity:** S3, a wrong sentence for two seconds. The ring stays in the bag as it should
**Version/build:** Full RU 0.5.0, trial pack t9, catalogue 7a1b18c5ed1a, KrinikOblivionFourRings 1.0.0 build 3, 1.512.105.0. Never published
**When/context:** 25 December 2026 19:36, run t9a, case C3 by a quick key
**Goal:** Avoid. The screen never names a ring as worn that is not.
**Fixing:** this session

## Symptom

- **Steps:** four rings on the hero, a fifth one on the quick key 1, the key pressed in the world.
- **Expected:** «Можно надеть только четыре кольца.» and nothing else. <!-- verbatim-ok: the line on the screen -->
- **Actual:** first «Великое кольцо силы экипировано.», then the refusal. The four rings stay on, no number of the hero moves. <!-- verbatim-ok: the line on the screen -->
- **Evidence:** `.work/rings050/runs/t9a/key_2_said_0.webp`, the texts of the screen in `t9a_step_193619.txt`.

## Root cause

The function of the quick keys, 6724FB2, says the sentence before it puts the thing on: 6726E60 `(form, key used and not assigned, on and not off)` at 672534D, `EquipObject` 65AA960 at 672537C. The module refuses in the second one, so the sentence has been said by then. The sentence is `LOC_ME_ItemEquipedFromQuickKey`.

The first try of this case proved nothing: the key held no ring, «the same four» was true for that reason alone. A second key with a ring that is on had to take it off, and did not. That control named the fault of the stand.

## Fix

Build 4 asks at 6726E60 the same question as at 65AA960: a ring, about to go on by a used key, and four are worn. Then the sentence is not said. Nine places instead of eight, `komp_rings_places.py` compares them with the game file: 9 places, 0 wrong.

TWINS: searched who else calls 65AA960 and speaks about it. 6A09C50, the command `EquipItem` of a script, says `LOC_ME_EquipItemOnPlayerMessage` behind the call whatever came of it. All 94 plugins of Full RU were read: 71 lines put a thing on the hero, one of them a ring, `SE38SCRIPT` with `SE38Item11`, and that script takes everything off the hero first. So no script of the pack meets the refusal, that place stays as it is.

- [x] In the game with build 4, 25 December 2026 19:52, run n1: the key of the fifth ring says the refusal alone, the key of a worn ring says that it goes off, the key of a fourth ring says that it goes on.

## Decisions made without the owner

Script commands keep their sentence, see TWINS.

## ✅ STATUS: DONE (25 December 2026 19:52 +03:00)

- Hygiene: 9 places, 0 wrong, rules ALL PASS.
- Functional run: run n1, keys 7 and 8 in the world, the texts of the screen read and `key_7_said_0.webp` looked at, [report](../testcases/reports/2026-12-25_komp050_t9.md).

## Links

[Cases](../testcases/TC_komp_rings.md) · [epic 82](../plans/82_EPIC_native_four_rings.md) · [how the game wears a ring](../researches/82_native_four_rings.md)
