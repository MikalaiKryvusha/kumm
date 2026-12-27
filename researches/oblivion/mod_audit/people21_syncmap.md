# f17 · people21 · model binding review

27 December 2026 Minsk, 16:17:40 and 16:19:01. Input catalogue b27f6a4bcaab, Steam 1.512.105.0. No pack edits, no installation. [NOT-TESTED] in game.

## Reproduce

From KUMM, use `python -I -B -X utf8 .work/team21/people21/old_syncmap_people21.py`. Inputs are .work/team21/old_syncmap.json, .work/team21/stock, .work/komp112/assets.txt, .work/trial047/f17 and the readers in ft_060_suburbs. Inspect people21_syncmap.tsv for all 47 rows, including three example links per row. people21_syncmap.json retains the full typed link list, coordinates, winners by profile and the basis of every candidate. A matching name alone is insufficient. Verify type, relative model files, icons, original usage and an actual asset path. The SDK notes are .work/komp112/manager215/sdk/src/docs/syncmap.md. A shared asset can retain the original form identity. Live behavior remains unverified.

## Eight isolated edits

people21_changes.json is an edit list for an in-memory trial, never a replacement INI. Preserve unrelated lines. Add the two missing Little Locations notes 00762D and 0152F1 on BlankSheet (same Note01 model, icon and existing sibling paper mappings). Correct 0091C3 from items/magic/potion to magic/potion. Remove stale rows 008412, 008413, 008414 and DarkBrotherhoodInfinitum 002454. UORP 0016B2 matches the stock DLC champion axe 00B555 by type, NIF and icon. Its script and leveled list name this axe.

Run `python -I -B -X utf8 .work/team21/people21/check_people21_changes.py` with life21/crash09/life21_syncmap.py available. The read-only simulation uses its independent parser on all four Full variants. It validates existing values before editing, applies all eight in memory and checks the asset index. Each variant moved from 581 to 584 of 623, with 42 missing and 5 invalid reduced to 39 missing and zero invalid. The independent reader initially exposed a double asset suffix in the simulation. The simulation now uses the full object path exactly once. Three controls rejected a wrong mesh, no mesh and a stale row with a new reference. Retrying the original input reproduced the same candidates.

**Do not treat this as approval to ship.** The changed-plugin guard in 879375c would still see 28 UORP and two Little Locations omissions if those maps change. The 39 remaining rows need separate decisions and tests. Do not waive the guard or install every proposed path. The two Russian variants take their five Little Locations records from LittleLocationsRU.esp. All four variants agree on the relevant model evidence and references.

## What remains

* 28 triggers. The 26 rental controllers use the same NIF and model bounds as the seven stock Publican activators. Their scripts monitor rents. The two quest triggers use TrigZone01. An equal ACTI model does not certify invisibility or trigger behavior. Compare room rental expiration at the Bloated Float and the two quest stages TG11 Heist and FGC06 Courier before supplying a new pair.
* Three cross-type candidates. The 51 Varla and 671 Welkynd references activate a replacement and grant a MISC item. The matching item NIF cannot prove that the actor draws or interacts as ACTI. Probe a natural stone in Anutwyll and Anutwyll02, activation, exactly one item and reappearance. The guild's MISC research tome matches a BOOK used by its start script, with a different type. Check equipping and advancing the research quest. No cross-type pairs are included in the edit list.
* Six unused candidates. Five robes have DLC counterparts with the same model paths, but RobesUnlocker declares only Oblivion.esm. No structured links to its local forms were found. LLGraveBrazier matches SE32Brazier including SCRI, but no incoming link was found. LLGraveRuneStoneActivator has neither a model nor a confirmed reference, the one unproven case. An absent direct link is not proof that no runtime script can ever address a form.
* The investment counter is a script token. The dialogue gives the trader five, OnAdd removes them. Its NIF and icon match gold. Never copy a visible gold asset into this counter based on appearance alone. Observe the merchant inventory during a 500 gold investment.
* Check the eight proposed edits in a controlled trial: folded page in LLStuffedBagScript, brick clues, LLChestRewardQuest, champion equipment and the unchanged quests. Run RU/EN and inspect the MSPR log and actual object identity alongside the visible model.

The scan follows explicit NAME, CNTO, SCRO, INAM, QSTA, XOWN, LVLO and SCRI records in plugins that declare a relevant master, with last overrides and deletions. It cannot certify arbitrary bytecode, runtime lookups, asset redirects or what is reachable in a save. Static coordinates include persistent-world records and may differ from the final active cell. No live player results are asserted.
