# Bug 331 · A stolen totem can return before the goblin raid

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** Open · **Severity:** S2 · **Fixing:** this shift on isolated inputs, then [M34](../testcases/TC_komp060_release.md#release-decision) on the operator's stand.

**Build:** Full 0.6.0 d20 · **Environment:** Steam 1.512.105.0, Windows, RU SynthVoiceRu disposable copy · **Evidence:** d20rumech62a GOB3 and .work/coord062/watch1.txt on 30 December 2026.

**Fix accepted when (observable):** A theft updates the stolen totem's location before home placement. A retrieval party can pursue it and deliver it home. Verify the actual raid and return in play. Keep player handling, seven home markers, slot identities and collision restoration.

## Description

The theft quest places the staff in a rival lair. In one observed case the staff went straight home. This can prevent the retrieval part of the encounter.

## Steps to reproduce

1. Load a disposable Full save and visit Timberscar Hollow.
2. Stay in the lair through a day change with the tribe's own totem at home.
3. When that totem is stolen, follow it to the rival lair and check the war chief's response.

## Expected result

The rival lair keeps the staff until another event moves it. The chief can set out to reclaim it. The [author](https://www.nexusmods.com/oblivionremastered/mods/2973) describes simulated theft and an actual expedition. A successful return is not guaranteed. [Issue 34](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/34).

## Actual result

With accelerated time and detection disabled in the diagnostic run, reference 02FEC3 changed from cell 02FE35 to 0579E5 at 19:51:57.694 Minsk on game day 6, then back to 02FE35 at 19:51:57.695. These are sample times. The next theft on day 7 persisted in 015C2C. Neither change establishes an AI retrieval.

## Static cause and checks

In all four Full payloads the head script 02D59B first runs home correction against the old location, then consumes the theft's location refresh. [Evidence](../testcases/reports/2026-12-30_coord50.md#totem-order). The home slot repair is required by the external writer. Keep that repair.

- [x] Reproduce stale home selection on d20. Compare the disabled home predicate as a diagnostic only.
- [x] Evaluate the pending location update before the home block in the common Full transformation. Keep the executable and source in sync. Check each of 42 directed pairs, normal delivery, 500-unit boundary, invalid input and retry. [Offline scope and remaining race](../testcases/reports/2026-12-30_coord50.md#totem-order).
- [x] Verify the actual packaged script, neighbouring records, startup and the in-game quest. Preserve the frozen candidate and protected saves.

The builder transforms one script once per input. The seven static marker pairs stay in the plugin. Only the existing event reads live location and distance. Keep the same instruction count and no additional frame callbacks. Check the combined 1 ms frame budget separately in the gameplay performance run.

## Decisions made without the owner

Investigate the order within the original mechanism. No change to probability, loot, ownership or the released version.

## D21 result and daily trigger

[Coord063's M34 result](../testcases/reports/2026-12-30_coord063.md#totems) covers a lasting theft and a return. The selected still documents the stolen staffs. A distinct trigger problem remains in quest script 001C7A. The Frequent variant checks only dayCount == 1. A tied pair returns before clearing the counter. If a day change intervenes, every subsequent day misses the comparison. The run saw 11, then resumed after a diagnostic reset. It did not capture the actual roll that led to 11.

INTENT: the script stops scheduling when the counter exceeds one. Frequent must continue raids after tied draws. [The accepted variant](../ideas/oblivion/nexus-2973.md) keeps the existing frequency and tribe choices.

- [x] Recompile the localized quest from text. Match the old bytecode, variables, all 15 references and the message before accepting a new predicate. Reject changed inputs.
- [x] Test day counts 0, 1, 2 and 11, a tie before midnight, another tribe after midnight and a same-day repeat. Preserve all 42 transfers, the head repair and both localized tables. Compare the direct and d20 upgrade paths.
- [x] Confirm on the [d22 protected run](../testcases/reports/2026-12-30_coord51.md#d22-world) without clearing the counter. Keep the original expedition scoped to d21.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the theft is counted before the staff is set home, and the raids of Frequent go on behind a tie.
- Where: pack 0.6.0.
- How verified: a lasting theft and a return, [d21](../testcases/reports/2026-12-30_coord063.md#totems), the overdue raid, [d22](../testcases/reports/2026-12-30_coord51.md#d22-world). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
