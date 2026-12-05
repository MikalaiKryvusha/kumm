# Bug 157 — Svarog: a quick slot with an equipped item should unequip it

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- summary ticket of 2026-11-30 (`сводный_тикет_по_багам_и_импрувментам_от_30_ноября_2026.md`): «Если в квикслот назначен предмет, например, лук, или факел - то если этот предмет уже экипирован, то использование этого квикслота должно приводить к тому, что герой разыкипировывает предмет и кладет в инвентарь. Если места в инвентаре нет, то воспроизводится звук ошибки, предмет осается экипирован, а внизу на ХУД появляется временная плашка-нотификация, что нет места в инвентаре.»

## Symptom

Using a quick slot whose item (a bow, a torch) is already equipped does nothing useful.

## Done when (observable)

- Using it unequips the item into the bag; with no free bag slot an error sound plays, the item stays equipped, and a short HUD notice says there is no room in the bag.

## Cause (code recon 2026-12-05)

Items on the hotbar are references (`SvarogsDream/src/KrinikUIRework/HotbarDrag.cs`, interviews #021, #022); its use handler equips, it never unequips.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. In the use handler: if the referenced item is equipped → unequip into the bag (game's own equip API), else equip; the no-room branch with the game's error sound and our message stack notice.

## Decisions made without the owner

— filled at closing.
