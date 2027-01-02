# Agni and Reman, independent observations

30 December 2026 · Full RU d20ru48a op014 and frame 0398. The game returned Реман Капрений and Осмотреть, direct body contact at 206.041 cm before a blocker at 242.724 cm. The original expected verb was wrong. The corrected probe and visit gate require exactly the new verb. No activation in this observation. From the actual RU ST_FullNames table in d20, KEYM 004773 uses LOC_FN_AbandonedChapelKey, Ключ от часовни Аркея. NPC_ 004774 uses LOC_FN_RemanCaprenius, Реман Капрений. Its CNTO 7347000d01000000 supplies one default key. This establishes the packaged name independently of the visible loot row.

[NOT-TESTED] Live body, menu and key handling. Use [the protected stand](ROUTE_STAND.md), [quest 326](../../../bugs/326_DONE_komp_agni_journal.md) and KUMM .work/coord45/npc45/release/AGNI326.md. The operator owns each input and each copy. Never add the key, synthesize a journal stage, infer the inventory from stage 50, or replay a lost action.

## Quick start from a clean fru1

[NOT-TESTED] Live staging. Only the operator uses this on a fresh isolated branch after both explicit title reviews, the verified world hold and recovered originals. The stand rechecks the original fru1 evidence. Use the actual profile, copies, SHA, receiver and hexadecimal process start. The next operation must be 001.

```powershell
$startTool = 'testcases/tools/komp-scene/route_agni_start.py'
python -B -I -u -X utf8 $startTool $run ru $boot $gamePid $started --copies $copies --sha $sha --stage-test --position-near-body
```

1. The explicit --stage-test requests a test setup. It requires zero keys, stage 0, and a disabled diary and body. It sends SetStage for 10, verifies the enabled diary and unchanged key count, then sends SetStage for 30 and verifies the enabled actor. At each step a matching quest popup is dismissed once and its disappearance checked. Missing popups require the active HUD. A different popup stops the run. This does not prove first acceptance, reading the diary or the normal walk from shore.
2. The only travel is coc DzonotCave02. Observe a fresh [KrinikStatus] after load line from the same UE4SS boot. Require at least 45 seconds from the travel reply and 30 seconds from observing load completion. Overlap these holds. A load signal at 25 s makes the earliest check 55 s. A missing, extra or late signal ends the attempt without repeating travel. Verify cave 00017608, the same hero, Reman, 30 or naturally reached 40, zero carried and one remaining key.
3. Optional --position-near-body permits one collision-checked placement when outside the near range. Sample the floor at centre and four capsule offsets, reject a slope or ledge, then use one K2_TeleportTo and verify the resulting position. Keep the player still another 30 seconds if moved. Omit the option for aim only. Check the same actor, exact name, action, skeletal depth and obstruction. Stop before activation and retain the next index. A failure is an unresolved setup, never evidence of a quest defect. Use another clean branch to repeat.

The localized expectations in agni_setup_text.json come from ST_FullNames and ST_LogEntries in both d20 MagicLoader_P pairs, verified through the agni326 decoder and both voice variants. The command order follows .work/coord47/visit47.py and AGNI326.md. The collision check follows the floor probes in d19ru47a op022 and the existing combat positioning method. The real d20 log contains a fresh load at 16:01:13.371 after the 16:01:10.437 travel signal. The fixture uses that marker, simulated clocks and actual Camera body tests. Run `python -B -I -X utf8 testcases/tools/komp-scene/test_agni_start.py`. The two holds cost 45 s when the load signal arrives within 15 s. No extra manual restart is needed between setup phases.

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

A focus requires a unique mapped actor, the observed HUD name and verb and an unobstructed direct skeletal contact. The sole Russian verb for Reman is Осмотреть. The English candidate is Search. The optional --action check cannot override the expected text. Inventory requires the named key, count one, an unfiltered container list and unique inventory indices. A detected key does not itself prove a transfer. For dialogue both the speaker and the response to About Reman must match. A previous subtitle, hidden choices or unrelated options cannot prove the negative case. None of these probes activates an actor, selects a response or changes inventory.

## Provenance

- In KUMM .work/coord45/npc45/release/agni326.py the script check verifies stage 30 enables 004775. Its body script sets 50 at the player interaction before opening. It has no requirement that 40 was reached. The actor reader checks actual base rows plus signed changes, including one default key. .work/coord35/quest35/read35.py checks the committed cell and player singleton. The repeated observation reuses both readers immediately inside the settled scene.
- D20 Full LI_EmpireHeart.esp and SyncMap/LI_EmpireHeart.ini (c1e11530), compared to .work/coord45/stock/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm. Reman 004775 has native 004774 and mapped BCDeadGuy01 0003B302. Agni 0020DC has native 0011E4 and mapped Emfrid 000234B7. The chapel key is 004773, appearance ImperialWatchKey 00015EAF. Use the Heart index for native local IDs. The RU SynthVoiceRu index is 6F. The mapped key appearance alone cannot identify the quest item.
- .work/coord33/runs/d19ru46b ops 023–025 supply both HUD paths and the contact method. Agni was hit at 274.80 cm before the structure at 431.21 cm. Ordinary dialogue occurred. The body and endings have no equivalent live evidence yet. Dialogue lines come from .work/coord30/world30/settlements/dialogue.csv, names from the project Russian localization table lived96.md. The RU actor name and action were verified at d20ru48a op014. English still requires live confirmation.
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

## Conversation and final journal

[NOT-TESTED] Live Agni endings. Start with an already verified conversation in the Broken Barrel, using a fresh protected branch and the active dialogue. Camera and evidence must belong to this session. Keep all files in a private separate directory beneath .work. Output paths must be new. A stopped attempt leaves the empty or incomplete file and the original operation history. Do not retry an uncertain input.

```powershell
$talk = 'testcases/tools/komp-scene/route_agni_talk.py'
python -B -I -u -X utf8 $talk talk control $run ru $boot $gamePid $started $N --copies $copies --sha $sha --output $control
python -B -I -X utf8 $talk replay $control
```

1. On the independent 50/0 control inspect the speaker and the exact 55E2 label. Enter that review's decision only after approval. The client matches the live window, actor, response IDs, displayed words and subtitle again before choosing. It requires the actual 6A68 response. With no key, both 55E4 and 55E6 must be absent and 55E0 must be the sole visible reply. Approve 55E0 separately to check 55E1 and unchanged 50/0. Do not select any other answer.
2. On two distinct disposable 50/1 copies use truth and comfort. Each requires two independent decisions. Check both choices are available. Confirm the exact ending for the current branch. The client takes the first available subtitle in the same callback that submits each choice, then reads changes only. It stops on a missed or different line, a lost reply, changed key or actor, or an unfinished quest. Each selected response is sent once. A repeated subtitle can only cause another passive observation. This is subtitle evidence. Audio still needs independent verification.
3. On each successful 100/1 branch manually open the completed quest journal. Use the actual next operation number with journal. The row must be visible once under a quest or journal widget. QuestAdded text alone is insufficient. Verify the complete output before leaving. Keep each conversation and journal pair in its own run.

```powershell
python -B -I -u -X utf8 $talk talk truth $run ru $boot $gamePid $started $N --copies $copies --sha $sha --output $truth
python -B -I -X utf8 $talk journal truth $run ru $boot $gamePid $started $journalN --copies $copies --sha $sha --output $truthJournal
python -B -I -u -X utf8 $talk talk comfort $otherRun ru $otherBoot $otherPid $otherStarted $otherN --copies $copies --sha $sha --output $comfort
python -B -I -X utf8 $talk journal comfort $otherRun ru $otherBoot $otherPid $otherStarted $otherJournalN --copies $copies --sha $sha --output $comfortJournal
python -B -I -X utf8 $talk compare $truth $truthJournal $comfort $comfortJournal
```

The offline comparison reads the original job, intent and response for each step. It matches the exact Camera wrapper, tickets, order, repeated UI guard, observed subtitles and native snapshots. Require 55E4 → 6A67 and 55E6 → 55E7, two different two-line replies, the same localized journal, key retained, and independent run, receiver and process identities. A matching pair cannot establish the spoken audio, checkpoint provenance or access to the chapel. Retain the operator proofs for those checks.

Evidence in .work/coord33/runs/d19ru46b 029–031 verifies the earlier offer, the response-index method and the limitation of a late observer. Only the second line of that offer was available at 031. A late observation cannot substitute for either ending. Reference dialogue comes from the independently pinned dialogue.csv and agni326.py. Run `python -B -I -X utf8 testcases/tools/komp-scene/test_agni_talk.py` for both languages, the no-key control, a missing first line, an earlier reply, interrupted confirmation, damaged evidence, mixed sessions, duplicate UI and wrong journal. The fixture uses simulated responses and a private archive only.

## Keyed chapel round trip

[NOT-TESTED] Live traversal. Use one independent disposable branch after completing the conversation. Preserve the final journal and the separate saved state before the first crossing. Check the original reload and 100/1 separately when assessing persistence. The door client alone cannot establish that a reload occurred.

1. From outside approach the chapel near TES (20247,42120,419) in Tamriel. Wait for a stable floor and control. No entry by direct travel into the interior. Place the player in reach of 00423B. Supply the actual current next operation number.

```powershell
$door = 'testcases/tools/komp-scene/route_chapel.py'
python -B -I -u -X utf8 $door $run ru $boot $gamePid $started $N --copies $copies --sha $sha
```

2. Check the actual visible lock and destination. XLOC in the packaged exterior record is 100 with key 004773. That does not prove a locked live door. The first review also requires a recognized displayed lock level, neutral reticle, actual matching model, caption, focus and collision. If the HUD omits the lock, stop and investigate. The expected title is Часовня Аркея or Chapel of Arkay. The operator alone can authorize that exact review. Refuse an unknown lock or a different door.
3. On arrival require CELL 00423F, free input, ground support, unchanged quest stage, key and inventory. Review the real return prompt on 004271 and the outbound destination before explicitly approving. The exterior door's permanent parent can differ from the player's current grid. Both must belong to Tamriel. On return review the unlocked exterior prompt and re-enter under a third decision. Only round_trip after all three verified arrivals passes this probe. Stop on any unknown reply, interrupted load or camera drift. Keep prior operations intact.
4. The three transitions each use aim, one combined review, one reviewed boundary check and one post-load floor check. The original Anvil script in .work/coord43/anvil.py used separate initial focus, visible label and focus/hit/before observations before dispatch. The combined review still repeats the physical checks just before input. No frame-rate or live time claim.

Evidence in .work/coord30/world30/settlements/doors.csv, .work/coord35/quest35/03_AGNI.md and .work/coord31/world31/PLAYER.md. The d20 LI_EmpireHeart.esp XTEL links 00423B and 004271 in both directions. Both use native door 0001DE1F. The visible mapped ID and localized runtime door words remain unverified. Check the actual reference and room, never the reused Weynon Priory map alone. The room prefix comes from the active profile. Floor checks follow .work/coord43/support.lua and d19ru46b op007. The input check follows d1743ruagni44 op025. No lock command, key grant or automatic approval is used. Five tests in test_route_chapel.py exercise both languages, a missing key, altered lock and link, incorrect room, blocked or red prompt, repeat refusal and a consumed key.
