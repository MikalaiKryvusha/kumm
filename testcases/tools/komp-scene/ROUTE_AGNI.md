# Agni and Reman, independent observations

[NOT-TESTED] Live body, menu and key handling. Use [the protected stand](ROUTE_STAND.md), [quest 326](../../../bugs/326_komp_agni_journal.md) and KUMM .work/coord45/npc45/release/AGNI326.md. The operator owns each input and each copy. Never add the key, synthesize a journal stage, infer the inventory from stage 50, or replay a lost action.

## Read the current state

Use a fresh disposable run and the actual profile, verified boot, hexadecimal creation time, original PID and next operation. Use the main KUMM root as the working directory. Supply --voice original or --catalog-sha for the corresponding stand. Use the script in .work/ft_routes47/testcases/tools/komp-scene during review. Replace the single method at the CLI as the player progresses. Each method prints its native observation, next index and call timings.

```powershell
$probe = 'testcases/tools/komp-scene/route_agni.py'
python -B -I -X utf8 $probe state $run ru $boot $gamePid $started $N --copies $copies --sha $sha
python -B -I -X utf8 $probe focus $run ru $boot $gamePid $started $N --copies $copies --sha $sha
python -B -I -X utf8 $probe inventory $run ru $boot $gamePid $started $N --copies $copies --sha $sha
python -B -I -X utf8 $probe dialogue $run ru $boot $gamePid $started $N --copies $copies --sha $sha
```

These are independent examples. Update N before the next method. State uses no Camera request. Each other method needs one response. In one already attached Python process use `a = AgniRoute(cam, forms, stand)` from route_agni and reuse `a.state()`, `a.focus()`, `a.inventory()` and `a.dialogue()`. Bind forms to the same PID. Start only after the actual world hold and travel guard. A stable refusal ends that branch. Keep a missing response unresolved.

| Actual observation | Result | What to check |
| --- | --- | --- |
| 30, no key, outside cave | enabled | Enabled ACHR with native NPC base |
| 30 or 40 in 00017608 | direct or before | One key on Reman, none on player, focus on the dead actor |
| 50, zero carried | untaken | One key remains on the body. Inspect the active body-side inventory and displayed key |
| 50, one carried | taken | Base one plus actual delta −1, zero remaining |
| 50/0 in the inn | nokey | At the follow-up to 55E2 only 55E0 may be offered |
| 50/1 in the inn | choice | Both 55E4 and 55E6 must be offered independently |

A focus requires a unique mapped actor, the observed HUD name and verb and an unobstructed direct skeletal contact. Defaults for Reman are Обыскать or Search. Verify the actual prompt and supply --action only from independent evidence. Inventory requires the named key, count one, an unfiltered container list and unique inventory indices. A detected key does not itself prove a transfer. For dialogue both the speaker and the response to About Reman must match. A previous subtitle, hidden choices or unrelated options cannot prove the negative case. None of these probes activates an actor, selects a response or changes inventory.

## Provenance

- In KUMM .work/coord45/npc45/release/agni326.py the script check verifies stage 30 enables 004775. Its body script sets 50 at the player interaction before opening. It has no requirement that 40 was reached. The actor reader checks actual base rows plus signed changes, including one default key. .work/coord35/quest35/read35.py checks the committed cell and player singleton. The repeated observation reuses both readers immediately inside the settled scene.
- D20 Full LI_EmpireHeart.esp and SyncMap/LI_EmpireHeart.ini (c1e11530), compared to .work/coord45/stock/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm. Reman 004775 has native 004774 and mapped BCDeadGuy01 0003B302. Agni 0020DC has native 0011E4 and mapped Emfrid 000234B7. The chapel key is 004773, appearance ImperialWatchKey 00015EAF. Use the Heart index for native local IDs. The RU SynthVoiceRu index is 6F. The mapped key appearance alone cannot identify the quest item.
- .work/coord33/runs/d19ru46b ops 023–025 supply both HUD paths and the contact method. Agni was hit at 274.80 cm before the structure at 431.21 cm. Ordinary dialogue occurred. The body and endings have no equivalent live evidence yet. Dialogue lines come from .work/coord30/world30/settlements/dialogue.csv, names from the project Russian localization table lived96.md. The title and action on a dead actor still require confirmation.
- Run `python -B -I -X utf8 testcases/tools/komp-scene/test_route_agni.py`. Six offline tests include all four profiles, both routes to the body, nearer and equal obstacles, disabled and live actors, slot and count drift, false dialogue controls and a real delta simulated independently from stage changes.

## Body visit on two independent copies

[NOT-TESTED] Live operation. Only the operator may run the following interactive client. It uses the original Camera. The first call observes the already aimed body and issues **no action**. Start in 00017608 at 30 or 40 with the actor enabled, a verified neutral reticle, exactly one chapel key on Reman, none on the player and the exact localized Search prompt. Never change stage or grant an item to satisfy a check. Use a fresh second run for the transfer case.

```powershell
$visit = 'testcases/tools/komp-scene/route_agni_visit.py'
python -B -I -u -X utf8 $visit inspect $run ru $boot $gamePid $started $N --copies $copies --sha $sha
python -B -I -u -X utf8 $visit take $otherRun ru $otherBoot $otherPid $otherStarted $otherN --copies $copies --sha $sha
```

- Each line is a separate operator session. Inspect the actual scene and the printed review. Supply only the decision for the current action after explicit approval. Blank, wrong or reused input stops the visit. Never pipe the output back as approval. Keep the existing held-world, visual review and protected exit procedures.
- On inspect approve open once. Require 50/0, one key still on the body, the unique inventory row and visible owner. Approve leave only for that same menu. On take first approve open in a new run. Approve take for the exact key and InventoryIndex. Require 50/1, native body delta −1, one on the player and the changed model lists before approving finish. No dialogue choice is made.
- A successful final result is control. It requires the original controller, pawn, world, active HUD and free input, clear stacks and unchanged final counts. The host checks a new response immediately after each action. Uncertain input, unexpected popup or control failure ends the branch. Keep the current desk evidence. No automatic fallback or resend.
- Provenance in KUMM: d19ru46b ops 023–025 for actor, direct hit and enhanced input. .work/coord33/d1234desk2/transfer.lua and exit.lua for list indices and the container exit delegate. .work/coord45/drinks45/stack46.lua for hot gameplay control. Each approval binds the branch, boot, next operation, actual actor and state. The Lua body repeats the checks in the action callback.
- Run `python -B -I -X utf8 testcases/tools/komp-scene/test_agni_visit.py`. Offline trials require five Camera calls for inspect, seven for take, including the final HUD check. The call after open also prepares the next decision. After transfer the inventory check also prepares close. This avoids one separate list read per such boundary. No live body timing is inferred.
