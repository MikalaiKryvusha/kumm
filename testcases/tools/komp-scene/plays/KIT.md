# KIT · one Full basic actions run

From KUMM, use the protected disposable fru1 world before accepting Agni's search, opening Wool-Watcher's chest, acquiring the manor or receiving lockpicks. Confirm the current receipt pair and operator run. Use the same command after another completed file only if these preconditions still hold.

~~~powershell
$scene = 'testcases/tools/komp-scene'
python -B -I -u -X utf8 "$scene/play.py" $run "$scene/plays/KIT.play" --from $next --copies $enCopies
~~~

On Full RU use the matching protected receipt pair and `KIT_RU.play` instead. The expected sole offer is “Могу я вам чем-нибудь помочь?” (d19ru46b op026). The line about Ремана Капрения is from op031. For EN the corresponding offer was observed in WATERFRONT_EN_22. Both routes require the exact list, one spoken answer and matching speaker. After the conversation the stage 10 setup must leave quest 4772 running. The tests inject an extra offer and a cleared running bit separately.

One start, one disposable hero. The four guarded transitions are the two room/region entries, the jump inside Tamriel and the door. The goal is to finish the 63 actions and checks within 300 seconds on the fast desk. The following limits are performance targets per invocation. They total 287.8 seconds. The common player's independent safety deadlines and host admission estimate still apply. Read each step's seconds and operation range in the JSONL. Include all reads in each step and keep a stop in the total. Any stall above target needs a look at the archive, never a repeated action.

| Command | Count | Target s each |
|---|---:|---:|
| window | 3 | 0.8 |
| rays | 1 | 0.6 |
| have | 10 | 0.1 |
| cmd | 3 | 0.6 |
| menu | 1 | 1.5 |
| pick | 1 | 4 |
| back | 1 | 1.5 |
| go | 2 | 48 |
| cell | 3 | 0.2 |
| near | 3 | 4 |
| hold | 2 | 1 |
| reject | 4 | 2 |
| aim | 2 | 2 |
| use | 3 | 2.5 |
| put | 1 | 3.5 |
| take | 1 | 3 |
| close | 2 | 1.5 |
| gold | 1 | 1 |
| message | 1 | 2 |
| toast | 1 | 9 |
| disabled | 1 | 0.2 |
| jump | 1 | 48 |
| dry | 2 | 0.6 |
| turn | 1 | 0.6 |
| enter | 1 | 49 |
| who | 1 | 0.8 |
| face | 1 | 1.5 |
| walk | 1 | 2.5 |
| offer | 1 | 3 |
| say | 1 | 9 |
| heard | 1 | 0.6 |
| view | 1 | 1.6 |
| shot | 1 | 1.8 |
| continue | 1 | 3 |
| stage | 1 | 0.4 |
| running | 1 | 0.2 |

## What the trip proves

- The Lockpick is selected in Inventory. D2 must be red and locked before ownership setup. Read both guards before changing the disposable ownership, including two explicit rejections with no input. D20enfull61a KIT_167 lost both indications immediately after the ownership command. This is separate from natural access or the quest item checks.
- Open the chest once only with a fresh neutral prompt. Require one Lockpick on the hero, then in the chest, then on the hero again. Search expands the split view, FocusInventory and FocusContainer choose a side, and the click uses the index of the actual item. Never switch twice without a read. Stop on unresolved lists, a hidden or missing transfer panel, a missing answer or a wrong count.
- The Hillridge sign provides one exact purchase, confirmation and delayed notice. Require the price, wallet, correct key and disabled sign. The jump uses d1743ruagni44 op012. Require a real arrival through 20FE. The person and merchant are the same Agni, 20DC, record 11E4. The merchant chest 20CD is below the floor and is never used. Reject a foreign name and an unoffered line. Check the actual response and close before setting up stage 10.
- All phase 2a actions of epic 88 have a step. Optional skip forms, marker calibration, spell cancellation, other hero pages and static placement probes have separate cases. See M42, SPELL_EN, MENUS_EN and SHORT46. AI is off. This cannot measure combat behavior, performance or long-term persistence.

[NOT-TESTED] as one uninterrupted run. Keep and review the two pictures before marking the visual result. A host timeout, interrupted branch or replay is not a five-minute pass.

## Timing evidence and changes

The limits in the file header are diagnostic. SLOW records an overrun in the console and JSONL without issuing an action again. The 63 actions exclude the case header and timing declarations. The larger admission estimate leaves time for slower actions and recovery.

D20enfull61a, 30 December, SynthVoiceRu slot numbers are not assumed. KIT_167 read the Apple in Inventory in 3.2 s, travelled in 46.3 s and reached the chest in 2.3 s. Both access indications disappeared after changing ownership. KIT_rest_195 found an existing apple in the container. Use one lockpick for the full check instead.

Op195 returned a valid prompt after 8.498 s. The breakdown in parts.py was 63 ms at the host, 266 ms before game dispatch, 22 ms in the script and 8147 ms during return. The revised player discards only a late first passive reply and allows one fresh observation. It rejects a second late reply and never sends an uncertain action again. A new host read must still pass all normal checks.

KIT_rest2_196 opened the chest in 1.3 s. Search exposed both panels. FocusInventory and a single click moved the lockpick in 2.5 s. FocusContainer and one click returned it in 2.1 s. The native counts moved 1/0 → 0/1 → 1/0, and closing took 1.1 s. Buying took 1.1 s and the third notice took 7.1 s. The jump took 46.6 s. The correct English HUD title at 20FE was “Door to The Broken Barrel”. The model alone said “The Broken Barrel”. The old colon form stopped before pressing.

Parts.py on d20ru61a op144–180 measured 940 ms median total and 193 ms on the game thread. D20enfull61a op167–194 measured 305 and 13 ms respectively. The host, language and command mix changed too. This is a timing comparison of the two observed intervals, not a causal estimate for any one edit.
