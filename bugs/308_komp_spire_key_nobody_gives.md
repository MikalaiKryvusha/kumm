# Bug 308 — Nobody gives the key of Frostcrag Spire, the tower stays shut in every published Full

**Status:** 🔧 seen in 0.4.6: the archmage had robe and hood and no key, 25 December 2026 14:42, run old144017. The repair, row `tower_key`, is merged into 0.4.7 and not seen in the game yet
**Severity:** S2: a whole house of the game, its altars and its travel are closed for every player of Full who plays by the rules
**Version/build:** Full 0.4.1, 0.4.2, 0.4.4, 0.4.5 and 0.4.6, both languages, by the packs on the disk. Fixed Vanilla: to be confirmed that it does not hold the mod
**When/context:** 25 December 2026 14:13, found by the chat «Моды дорог Krinik Oblivion 0.4.7» while reading mod 1496
**Goal:** Achieve. The archmage gets one key of the spire, and a hero who became archmage in an earlier pack gets it too.
**Fix accepted when (observable):**
- Situation. A save with quest MG18 at stage 100, the hero has no key.
- Action. The save is loaded in the pack with `tower_key`.
- Result. The bag holds one key of the spire, the door opens. After a second load the bag still holds one.
- Check. The same save in 0.4.6 gives no key and the door says that a key is needed. Cases stand in `.work/team047/QUEUE.md`.
**Fixing:** now, for 0.4.7
**GitHub:** no issue yet, it follows once the game has shown the closed door in 0.4.6

## Symptom

- **Steps:** become archmage, go to Frostcrag Spire, use the door.
- **Expected:** the door opens, the mod promises the tower as the reward of the Mages Guild.
- **Actual, by the records:** the door 003EF3 and the chest 06F664 ask for the key 000D50 of DLCFrostcrag.esp, and nothing in the load order hands that key out.

## Forensics

`python -B -X utf8 .work/coord047/key308.py` over the installed Full RU 0.4.6, the last version of every record:

| Record | Last plugin | What it does with the key |
|---|---|---|
| door 003EF3, chest 06F664 | Frostcrag Spire home access only after mages guild questline.esp, mod 2471 | the lock asks for it |
| script 000D54 of the start | the same | names the form, the line that gave the key is gone from the text |
| quest 000D53 | Unofficial Oblivion Remastered Patch.esp | the line `player.additem FrostcragSpireKey 1` is a comment |
| anything else, containers and scripts included | none | |

In the game, Full RU 0.4.6, `komp_common047.py old`, 25 December 2026 14:42: before stage 100 of MG18KingofWorms the bag holds no key, after it robe and hood came, ten seconds later the key was still missing. The stand sees a thing that is given, case T0. What the door says was not readable, a window of the guild lay over it.

## Root cause

Mod 2471 was changed by us in December: it no longer gives the key at the start, the key was to come with the robe of the archmage from our own `KrinikMapQuest.esp`, [notes of the mod](../ideas/oblivion/nexus-2471.md). The run of 15 December proved exactly that, on the private 0.4.0, [report](../testcases/reports/2026-12-15_komp040_tower192.md). `KrinikMapQuest.esp` was made together with mod 259 and left the pack with it before 0.4.1. The lock stayed. The audit of epic 180 then trusted the run of 0.4.0, because the plugin of 2471 was the same byte for byte.

## Fix plan

1. The start script of the spire in the plugin of 2471 gives the key once when MG18 has reached stage 100 and the hero has none. No record of a quest is touched, so it does not depend on 1496 and 259.
2. The class: a repair of ours that lives in another plugin than the mod it serves. When a plugin leaves the pack, everything it gave to others has to be asked for. To be searched: all our own plugins that were in the private 0.4.0 and are in no published pack.

For a player of today: `player.additem xx000D50 1` in the console, xx is the place of DLCFrostcrag.esp in the load order.

## Links

[Mod 2471](../ideas/oblivion/nexus-2471.md) · [verdicts](../ideas/oblivion/VERDICTS.md) · [plan 182](../../OblivionRemastered/plans/182_komp047.md)
