# 326 · The Missing Alchemist journal assumes the honest reply

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

30 December · [First acceptance](../testcases/reports/2026-12-30_coord46.md#first-acceptance) worked on d19 RU. No refusal, 0 to 10, disabled bit cleared on the diary, no key. The shoreline, both endings, journal, audio, reload and chapel access still require play.

[Third visit](../testcases/reports/2026-12-30_coord44.md#third-entry) · The direct skeletal contact was closer than the building hit. Two ordinary talks opened with Agni. Declining left 0/0, asking again and accepting reached 10/0. Keep fresh acceptance and all later checks open. No clean exit on this visit, see [330](330_DONE_komp_shutdown_worker.md).

30 December · [Installed d17](../testcases/reports/2026-12-30_coord44.md#second-entry). Entered the Broken Barrel through 6F0020FE, checked 6F002011, 6F0020CC, standing control, stage 0 and no player key. Reached Agni by normal movement, read her full Russian name and Talk action. Compare the native base to 6F0011E4 and [the visual mapping](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) to Emfrid separately. The original passive instrument failed first on mixed object types, then on a visibility hit with an unknown owner. Neither refusal demonstrates a player defect. Endings and reloads remain open.

29 December · [d17](../testcases/reports/2026-12-29_coord43.md#quest-preflight). The comparison preserved the d16 quest data. Begin on the Waterfront independently of the Anvil scout. Both live outcomes and reloads remain open.

28 December 2026 · Full d9 · S3 · Fixing this shift. [Run record](../testcases/reports/2026-12-28_coord32.md)

29 December · [d16 data comparison](../testcases/reports/2026-12-29_coord42.md#independent-review-and-neighbouring-controls). The d15 bilingual captions and journal passed on the unchanged Heart and localized inputs. Stage 100 describes keeping the chapel key regardless of the choice. This does not establish voice playback, the runtime inventory or the door after a reload.

## Expected outcome

Keep both replies, the key to the Chapel of Arkay and the quest outcome. The common journal entry must be true after either answer. Preserve the English source check and all other translations. The original honest and reassuring dialogue must remain distinct.

## Evidence and cases

The [combined d10 trial](../testcases/reports/2026-12-28_coord33.md) passed the final table comparison for all four Full variants. Only the closing journal row changed across the 11 tables per profile. Both conditioned replies still terminate at 100. The stand refuses d9 as a result. The live checks below remain open.

At stage 50 with one chapel key, take 55E4 on one copy and 55E6 on another. Responses 6A67 and 55E7 both set 004772 to 100. The last CNAM resolves to LOC_LE_KRAC1AD526A6B5480250 in all four Full profiles. The d9 English and Russian journal rows both describe Agni learning of the death. This contradicts the reassuring reply. No live play claim.

- [x] Both responses target the same stage and key. The initial paired comparison failed with the old bilingual text. The composed English and Russian tables now use the shared result.
- [x] Updated the single bilingual result after source verification. Both replies, four distinct response keys, quest target, key condition and stage 100 passed. Missing, foreign, switched, and already revised inputs were refused without mutation. Fresh composition reproduced the output.
- [ ] Check both spoken lines, journal, retained key, door 423B and reloads in English and Russian with a disposable hero. Before taking the key, neither reply should finish the quest.

The private composer now replaces the single verified result after the typed field pass. Both versions retain the key and Reman's help to the Waterfront. No stage, voice file, condition or reward changed. The original source translation remains an input to verification. The existing d9 and standalone altar trial still contain the original wording.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the last entry of the journal fits both replies.
- Where: pack 0.6.0.
- How verified: both replies, their key and the stage by the files of all four variants, [trial d10](../testcases/reports/2026-12-28_coord33.md), the beginning of the quest in the game, [first acceptance](../testcases/reports/2026-12-30_coord46.md#first-acceptance). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
- Not covered: the two endings walked in the game with their voices.
