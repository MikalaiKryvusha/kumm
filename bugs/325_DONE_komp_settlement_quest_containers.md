# 325 · Settlement furniture inherits Thieves Guild actions

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

1 January 2027 · d39 Full RU. [B0](../testcases/reports/2027-01-01_coord58.md#bust) accepted one bust and advanced TG03 from 50 to 60. [B3](../testcases/reports/2027-01-01_coord59.md#copy) opened ordinary loot and kept one bust with the hero at 50. Both red prompts stopped before use. The operator granted access to the selected reference on separate fresh copies. These controls cover one pair. No theft or other copy is inferred. Issue 45 progress comment 8273631224 verified.

30 December 18:45 Minsk · [First installed transfer, d20 English Full](../testcases/reports/2026-12-30_coord49.md#full-english). On a fresh disposable copy the player used Open on the original chest after controlled access setup. One diary moved from the player to Methredhel's chest, none reached the copy and the quest stayed at 40. The earlier red prompt in RU was never activated. The original transfer satisfies the D0 release decision. This does not establish a second branch, the bust or a cold reload.

30 December · [Installed d20](../testcases/reports/2026-12-30_coord47.md#installed-d20) separates the D2 crate and chest in the game. Both focus and first contact agreed. TG01 stayed at 40 and the hero retained one diary through observation only. The passive pair confirmed inactive TG03 for both initial heroes. Keep the actual transfer and activation checks open.

30 December · [Live d19 D0 and overlapping D2](../testcases/reports/2026-12-30_coord47.md#d2-obstruction). D2 selects the crate on three approaches. A temporary UE preview gave two separate targets. The private d20 composition moves the chest only. Recheck on the installed build. Neither red prompt was activated. The controlled grant established stage 40 and one diary, not the result of opening furniture. [Public issue](https://github.com/MikalaiKryvusha/kumm/issues/2) tracks the observation method. [Pack issue](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/45) tracks gameplay.

29 December · [d17 preflight and current scope](../testcases/reports/2026-12-29_coord43.md#quest-preflight). Keep D1 and B1 behind their own safe inn routes. D0, B0, D2, B2 and B3 have independent approaches. Each needs its own protected branch and the checks for that location. The historical d8 result below is the control.

**Original status on d8** Open, high release risk. All four language and voice variants. Static data, no confirmed live activation at that point. See the later controls above.

29 December · [d16 source and catalogue comparison](../testcases/reports/2026-12-29_coord42.md#independent-review-and-neighbouring-controls). Both original script owners and five isolated copies retained across all four Full variants. The Anvil exit change affects only four other records. Keep the two Anvil interactions on hold pending safe access. Original recipients and other copies still require play.

## Evidence

Five new references use original quest containers. The activation script refers to an original quest object even when it runs on another placed copy. The stock and AltarESPMain extracts include the winning script and its form references. The full audit used 13 master extracts, 954 container IDs and 18,624 placed or merchant IDs with their overrides.

| Settlement references | Script in the winning template | Risk to check |
|---|---|---|
| OuterSuburbs_AIO 004F47 and LI_EmpireHeart 002138 | 01E111 | Activating with one diary may move it into the original Methredhel chest |
| OuterSuburbs_AIO 006709, 004F14 and LI_EmpireHeart 0030BC | 12F6D8 | An active TG03Elven and one bust may move the bust to the original cupboard and advance the quest to 60 |

## Reproduction and correction

Recheck the shipped data on copies. For the live test use separate protected heroes before and during each quest. Inspect the original reference along with each accessible new one. Record item counts on both sides, stage, prompt, ownership and actor identity before and after each interaction. Never advance an owner's quest as a probe.

The candidate in .work/coord30/vault30/quest_furniture.patch gives just the five copies their own templates. Preserve the original quest objects and scripts. Retain the meshes, sounds, contents, ownership, keys, locks, transforms, activation and SyncMap. The coordinator replayed questfix_check.py against d8 copies. Five groups passed and the resulting mapping counts were 68 and 25. No change has entered installed d8. Review the composer, retry controls, build and run the live tests before accepting.

## 28 December · shift 31

The complete d9 trial now carries the correction. [Comparison and media status](../testcases/reports/2026-12-28_coord31.md#complete-private-d9). The old d8 control rejected all four Full variants. All four passed the same binding, model, inventory default and original script checks on d9. Keep open until the protected gameplay cases pass.

[Combined composer evidence](../testcases/reports/2026-12-28_coord31.md). The extended d8 check now has six groups. Both settlement steps also passed the original f17 fixture with the revised chapel ending. No staged build was installed. Use .work/coord30/vault30/QUEST_BUG.md for the five separate controls.

The original diary recipient is Oblivion.esm 03566E. The bust recipient is Oblivion.esm 0092A3 and the running TG03Elven branch must reach stage 60. The pre-exposure save already carries inventory flags on both. Record the actual item in both inventories and the quest stage. Reject an inference from those flags, matching coordinates, or the two personal names retained on the copies. Confirm separate ordinary transfers, access and locks on every copy and the intended actions on both originals. An obsolete save with an earlier quest change cannot prove prevention.

## 28 December · shift 32 · exit before interaction

All four d9 Full orders agree. In Anvil, OuterSuburbs_AIO 004E85 and 004E86 have reciprocal transitions, each beside a second locked DOOR with the same base 01C715 and no XTEL. The close pairs are 004E85/004F48 at 6.352 TES units and 004E86/004F13 at 9.464. The distance from the first arrival point differs by just 0.722 between its two candidates. No XESP parents, incoming XESP children or direct SCRO references to the eight surveyed doors were found. The two sign scripts reference the player, gold and keys 006DD0 and 004B2E. Those keys differ from 05202F and 0513C1 on the nearby locked doors. This is a geometry risk. Actual obstruction is unverified.

Before any transfer or activation, use a separate disposable hero to walk each exit and return. Confirm the full owning plugin, REFR and CELL at the crosshair, collision, prompt and actual destination. Require 0308C9 for Outer 004F47 and 004F14, 025E38 for Outer 006709. The Heart references with the same short numbers are different objects. Reject every stale or ambiguous observation. [Independent replay](../testcases/reports/2026-12-28_coord32.md).

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the copies of quest furniture in the new settlements have templates of their own, the quest answers to the originals alone.
- Where: pack 0.6.0.
- How verified: one diary went to the chest of Methredhel, [Full EN d20](../testcases/reports/2026-12-30_coord49.md#full-english), the bust moved the quest from 50 to 60, [B0](../testcases/reports/2027-01-01_coord58.md#bust), and its copy gave ordinary loot, [B3](../testcases/reports/2027-01-01_coord59.md#copy). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
