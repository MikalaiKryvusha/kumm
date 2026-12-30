# Reading a container and continuing QuestAdded

[TESTED: 2026-12-30 · Full RU d20, testcases/reports/2026-12-30_coord47.md](../../reports/2026-12-30_coord47.md#installed-d20). In d20ru47a 005–007 the complete QuestAdded, submission and verified disappearance matched. 009 and 011 resolved chest and crate independently. Both reported stealing=true. Only the chest had Легкий. No activation. The neutral warning still needs a live comparison. Read the stored requests and replies using test_route_d20.py. The 005→006 file gap fell from 15.812 s to 0.290 s. The new 006→007 gap was 0.281 s. Inside Python the transition gaps were 1.560 ms and 0.152 ms in .work/coord47/room20.txt. Keep these timing definitions separate.

The operator owns the running game, current PID, channel, timeouts, frame review, backup, travel guard and recovery. Keep the 30 second world hold. A player looking at furniture needs the exact prompt and the first collision in the same observation. Another item in front, a lock or a stale prompt must be distinguishable without touching anything. Continue belongs to one independently expected quest and journal entry. A missing reply ends that route.

## Short operator check

Use an already guarded `Camera` and `komp_forms.Forms` for the **same process**. Steam 1.512.105.0 interior containers only. The caller verifies the PID and creation time, channel session and receipt pair. The example uses Full d19 RU SynthVoiceRu IDs. Resolve IDs from the installed order again after changing the build. Import from this directory.

```python
from game_route import GameRoute

route = GameRoute(cam, timeout=10)
r = route.target(forms, ref=0x6F002138, native=0x6F00B4FA, mounted=0x0001E116,
                 cell=0x6F002102, caption="Сундук Метредель")
print(r["state"], r["focus"], r["hit"], r["hud"], r["lock"], r["stealing"])
print(route.calls[-1:] if route.calls else "native rejection")
```

Check the actual frame for this request against the recorded pose. On a red prompt and on a neutral one compare the centre marker with the exact string `r["stealing"]`. Its values are `"true"`, `"false"` and `"unknown"`. A missing class, instance or getter yields `"unknown"`. Never use the truthiness of this string. The flag describes the crosshair, including a different object obstructing the requested target. A missing marker alone cannot establish ownership. No capture is made by this route. Any new pixel references must use lossless WebP and a pixel comparison.

- For the crate change ref to 0x6F00303A, both bases to 0x00029D73 and caption to Ящик. The native expectation comes from LI_EmpireHeart.esp REFR 00303A NAME 739d0200 per coord47. Verify the actual pointer.
- In Methredhel's house use ref 0x0003566E, native 0x0001E116, mounted 0x00159835, cell 0x0003563D and the same chest caption. The mounted CGChest01 differs from the native base. Never infer one ID from the other.
- The defaults are `key="E"` and `action="Открыть"`. Pass the exact current words, for example `action="Open"` with an English caption. Additional unknown words stop classification as ambiguous. Only Легкий was observed on these runs.

### Returned observations

`activation_allowed` is always false. There is no furniture activation method. No route changes inventory, lock, camera, quest stage or save. The separate Continue method dismisses the verified popup only.

| state | Decision |
| --- | --- |
| ready | Unique matching focus, owner, prompt and ray, no lock word. A red prompt is possible. |
| locked | Same checks with one recognized lock label. Read `lock`. |
| blocked | Another focus or first blocking actor. Compare `target`, `focus` and `hit`. |
| changed | Identity, cell, input, pose, label or HUD mismatch. Discard the sample. |
| absent | Missing target, focus, HUD or ray. Read `reason`. |
| ambiguous | Duplicate candidates, multiple HUD roots or unexpected text. Stop. |

`pose` contains player XYZ, camera XYZ in centimetres, pitch and yaw in degrees. `target` and `focus` contain the placed ref, mounted base, component, owner address and name. `label` comes from VHUDInfoViewModel. `hud` contains the displayed nonempty text under WBP_ModernHud_Info in path order. `hit` includes the actor identity and impact point. The probe traces 600 cm on channel 0, ignores the player and handles either UE hit handle layout. Missing observations can be null. The preflight and final check use the native player singleton, interior CELL, placed reference, flags and CONT base. Native rejection needs no Lua call. Otherwise one `cam.lua(body, arg)` returns the whole sample.

## QuestAdded

Use `route.quest_added()` to inspect only. A visible result has `popup`, `text`, `button` and an opaque signature. For the automatic path provide **independently expected** text, never echo a just-read unexpected window. The following verified transcription is from d19ru47a frame 0882. Verify exact text before using it as a live expectation.

```python
outcome = route.continue_quest(
    title="Победит лучший вор",
    body="Мне удалось обставить Метредель и Амузая и заполучить дневник Амантия "
         "Аллекта. Теперь нужно вернуться к Арманду в Сад Дарелота в полночь.",
)
print(outcome["state"], route.calls)
```

1. Read fresh. Require exactly one mounted QuestAdded under the player's layout. Match the heading, title, journal entry and the sole Continue label under qadd_button_quit. English expectations use `language="en"`. The English fixture is synthetic.
2. On the first match, compare the complete signature again on the game thread. It binds the player, world, layout, popup, wrapper, button, visible labels and owning paths. Refuse a different active menu or a changed, disabled or hidden button. Invoke the archived quit delegate once. Never choose the other action that sets an active quest.
3. After the bound submission reply, read again. Only `closed` confirms disappearance and a visible gameplay HUD in the original layout. A remaining or replaced popup, changed layout or missing HUD gives `unconfirmed`. Absence before dispatch is `absent`. A changed or ambiguous precondition prevents submission. Never replay a missing or uncertain response.

## Transport and timing

Use the operator's guarded Camera implementation in `.work/coord36/pack36/capture43_route44.py`, or its reviewed equivalent. It supplies the existing actions.lua scope and strips the leading OK. The route adds no transport, retry, keyboard input, persistent callback or sleep. Use one instance per serialized run. A unique ticket, action and terminator bind each response. The timeout covers one complete public operation. It rejects late responses and prevents further dispatch. It cannot interrupt synchronous Camera I/O. Transport exceptions propagate. Keep the desk blocked on lost replies. Resume only on an independently verified clean stand.

`route.calls` records each ticket, event, state, gap_ms since the preceding Camera return, reply_ms inside Camera and elapsed_ms including validation. The first gap and a missing reply are null. The target's own elapsed_ms includes native preflight. Compare gaps separately from response times and mandatory holds.

## Evidence and limits

Run `python -B -I -X utf8 testcases/tools/komp-scene/test_game_route.py -v` from the worktree with Lua 5.4 on PATH. The fixture injects each body into the real actions.lua. No game, archive writes or operator channel. Compare [coord47's original report](../../reports/2026-12-30_coord47.md) and [the remote](REMOTE.md).

- Source in KUMM `.work/coord35/quest35/{observe.lua,fixture.lua,read35.py}` and `.work/coord45/drinks45/stack46.lua`. For this read-only interior route the combined sample supersedes the older separate focus and hit calls. Keep the original chain for doors and its original desk evidence. Use `testcases/tools/komp-scene/quest_ui.lua` for event provenance only.
- Read-only archive `.work/coord33/runs/d19ru47a`. The fixture preserves 009, 013, 025, 026, 029, 030 output fields, the 005 button ancestor and the 006 delegate and receipt. Checked against all eight originals. The 005 text cut off before labels. Source frame `F:/ai_sandbox/KUMM_TEMP/coord34/d19ru47a/0882.webp`. IDs, native memory, visibility bindings, pose, postcondition, warning and the missing 009/013 rays are simulated. The D2 chest placement was temporary.
- HUD path example in d19ru46b/op027.out. The installed Shipping.exe contains UVHUDReticleViewModel, bIsStealing and GetIsStealing. These names justify a probe. Both red crosshairs matched on d20. Compare 1111, 2266 and 2375 with a neutral control on a new run.
- 30 December 2026. Thirteen offline tests passed including old UE handles, another input, bad native rows, lost replies, deadline equality, stale IDs, wrong dialog and clean retry. From output write to next job write, 025→026 took 10.960 s and 029→030 took 8.994 s. Both now require a single Camera call. The longest of the three paired gaps was 005→006 at 15.812 s. Ten local Lua replays measured a median 0.102 ms and maximum 0.697 ms from the read return to the Continue call. This excludes live transport, rendering, operator review and any game-thread cost. See the d20 live file gaps above.
