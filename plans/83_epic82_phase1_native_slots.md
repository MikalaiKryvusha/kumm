# Epic 82 · Phase 1 · native ring state before implementation

> Created 2026-12-21 17:30 Minsk · Parent [82, phase 1](82_EPIC_native_four_rings.md#этапы) · Planned · Output in [research 82](../researches/82_native_four_rings.md) and testcases/reports/

## Goal and acceptance

Determine how the unmodified game handles two ring positions and where an extension can preserve that behavior. The result is a reproducible trace for each equip and unequip path, including a third-ring control, and a recorded comparison of possible extension points. This phase changes no released package.

## State, 25 December 2026, 17:55

- [x] The module is written and compiles without a warning, `.work/ft_rings/github/mods/KrinikOblivionFourRings`, commit 7cbd902 of the public half, not pushed: a push of that branch would publish 3d98aa6 too.
- [x] Without the game: `test_rules.cpp`, 16 states of the hands, the memory of the fingers, the text of the save. `komp_rings_places.py`, seven places against the game file, a spoilt byte was found.
- [ ] **Nothing of it has run in the game.** First run, one start: t4 or t5 with UnlimitedRingsRedux.esp out of Plugins.txt, the scripts of DynamicMagicCrafting off, KrinikFourRings.dll away, the new DLL in `MSPR/mods`. Then C1, C2, C3 of [the cases](../testcases/TC_komp_rings.md). The log line `KrinikOblivionFourRings 1.0.0 build …` in `MSPR/logs/MSPR.log` first, a refused place is named there.
- [ ] **What the run has to answer:** do four effects live after a load, 65A1AB0 · is the text behind `LOC_SC_KR_RingsLimitFour` shown, the key came with the pack of Redux and its table has to stay · does the figure of the bag show slots 11 and 12 · does a ring in the first person appear when it is put on from behind · are two rings of one record possible at all.
- [ ] The control C0 without any module of rings, before or after, one start.
- [ ] **The page for Nikolai:** which finger, middle or ring finger or little finger, one for both hands. Still missing for it is the view of his own eyes, `komp_rings.py step <run> eyes` and `eyes 00000C0D`. Until then the source says the middle finger, one line, `newFinger`.
- [x] The step of the composer, `tools/pack050/four_rings.py` with `test_four_rings.py`, private 7f635ce of `feature/native-rings`, 25 December 18:10. The rows `four_rings` and `rings` were composed twice on the published 0.4.4 and verified. `ring_pictures.py` gives 200 pictures without Redux, one ring needed one name for both languages. Not merged into `0.4.7` yet: Codex has uncommitted work in `.work/ft_047`.
- [ ] The words, written but not committed, in `.work/ft_rings/github`: README of the module, `mods.json`, `chapters.json`, the tables of the README. They promise what the game has not shown yet.
- [ ] The save of 0.4.6 with four rings, a copy, C11.

## The build of the module, a proposal of 25 December 2026, 16:38, not shown to Nikolai yet

[AI] From the code read in [research 82](../researches/82_native_four_rings.md), nothing of it is written or has run. A Mainspring module, KrinikOblivionFourRings, seven functions of the game are hooked at their start, no tick, no console, no change of a record.

1. **Who decides stays the game.** 6649B80 `(bag, hand)` is asked by two functions alone, the one that puts a thing on and the wrapper that tells Unreal. For the bag of the hero our answer is the one of the game while a hand is bare. With a ring on both hands it calls a hand taken only when it wears two, `taken` in rules.hpp, so the game puts the third and the fourth on by its own code and takes nothing off. For everybody else the game answers.
2. **The two new places** are a second ring of the right hand and a second of the left one. The mark in the bag is the game's own, 1B right, 1C left, so the save needs nothing new for them.
3. **The fifth** is refused at the start of 65AA960, before a sound or an effect, with one sentence through 656C7F0. The four stay.
4. **What is worn goes to Unreal** as the whole set, after every change (680CB50) and after the outfit is sent anew (680BBD0): four messages of our own in the queue of the game, 65999F0. That also ends the fault of the game that shows one ring at most after a load.
5. **Unreal gets two more slots, 11 and 12,** registered on the hero and on the figure of the bag when they are born. 4856980 gives our two child actors for them, made at the first question, it must never answer «none». The class of the ring, the refresh of the look and the figure then follow by the code of the game.
6. **The finger:** behind 485CB20 (body) and 4833E30 (first person) the mesh of the ring is attached to the bone of the chosen finger, with place and size of its own. Gloves hide it by the flag they have.
7. **Which of two rings on a hand sits on which finger** is a text in the module's corner of the save. Without it the order of the bag decides.
8. **A save of 0.4.x** has four marks of the right hand. Before the outfit is sent the module moves the third and the fourth to the left hand, 6622630. A ring beyond four is taken off by the game's own 65CBD90.
9. **Without the module** the marks stay valid for the game. What it does with two marks on one hand has to be seen, case C12.
10. **Out of the pack** go UnlimitedRingsRedux.esp, the ring scripts in DynamicMagicCrafting with OBRConsole.lua and worn.dll, and KrinikFourRings.dll. `ring_pictures.py` has to build without the first one.

**Still to be read:** the loops over all 16 slots that take one ring of a hand alone: 663A750, 663B110, 65CC180, 65C3010, 65FB450, 65A1AB0, 65A8080, 68090A0, 6809570 (points of clothing), 6848B80. Two of them, 65C3010 and 65CC180, begin and end the enchantments of what is worn, so the third and fourth ring may lose their effect there.

### The choice of the two fingers

The rings of the game sit on both index fingers. Stills with a second ring on the middle, the ring and the little finger and on the thumb, both hands, from outside: `.work/rings050/runs/f1/<finger>_<l or r>.webp`, seen on 25 December 16:35. Middle and ring finger fit without any work. On the little finger of the left hand the ring cuts into the skin and needs its own turn. On the thumb it was not seen from the back of the hand. Missing for the page: the view of his own eyes with fists and with a sword, `komp_rings.py step <run> eyes`, not run yet, the two starts were closed before it.

## Checklist

Each step implements phase 1, “Проследить штатную экипировку двух колец.”

- [ ] **Native baseline.** Read the game maps, instance notes, remote manual, [166](../bugs/166_komp_ring_slots.md), EXP-0671 and [research](../researches/82_native_four_rings.md). Identify the exact runtime, winning forms, load order and prior changes. Record the expected results and fixtures before execution. Use disposable saves and a reversible test setup under rules 7, 11 and 47. Preserve the active build and personal saves.
- [ ] **Stock finger survey.** On that baseline, equip the [ruby and emerald controls](../researches/82_native_four_rings.md#visual-controls) singly, together and in reverse order. Record item ID, hand, finger, bone, attachment, runtime mesh and screenshots on bare hands. Confirm after a cold reload and an appearance change. If the stock game hides a ring or renders both on one finger, record the discrepancy and inspect bindings before inferring the intended pair.
- [ ] **Choose the extra pair.** Compare viable free fingers per hand with the unique models and gemstones. Use matched views at rest, weapon grip and spell casting. Record stone visibility, clipping and animation stability. Present the labeled side-by-side sheet via the local review contour. Record Nikolai’s choice and the RU/EN labels here before implementation. Do not assign new internal IDs to either original slot.

- [ ] **Equip and conflict.** Record slots before and after the first, second and third ordinary equip, a removal and re-equip. Compare native inventory, quick slots, controller and actual MoreQuickKeys input. Follow the instance from request to conflict resolution, worn state, effect start and visual attachment. Record which operation evicts or rejects the third ring, or document a different observed behavior.
- [ ] **Instance identity.** Repeat with a duplicate stack, a player enchantment, a quest-linked ring and an unrelated item. Change inventory order, travel and reload in a fresh process. Match the same item and effect without relying on row number. Trace the equipped instance to its actual mesh, material, hand, skeletal attachment and visibility policy. Compare the first-person, third-person and inventory models at rest, in motion, with gloves and after reload. Capture the two stock positions first. Keep effect counts, slot membership and visible geometry as separate observations.
- [ ] **Boundary and cost.** Trace an invalid or unavailable item and immediate retry. Identify a safe path for unsupported layouts, including no change to unrelated slots or other actors. Confirm no per-frame world or inventory scan. Measure handler counts, total, worst case and matched A/B/A after 30 seconds still in the loaded world.
- [ ] **Decision.** Write the observed trace and evidence in the report. Compare extending two native slots with two extra positions owned by a single native plugin on the same fixtures. Identify unresolved engine and save-format limits. Do not select a layout by assumption. Only then derive phase 2.

## Risks

Save loss is the highest risk. Test transitions on copies and compare hashes after restoration. A final inventory snapshot can miss a transient fifth effect. Record effect start and stop events. Treat changes to achievement eligibility separately from visuals and from command-based test setup.
