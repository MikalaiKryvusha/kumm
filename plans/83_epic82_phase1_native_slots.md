# Epic 82 · Phase 1 · native ring state before implementation

> Created 2026-12-21 17:30 Minsk · Parent [82, phase 1](82_EPIC_native_four_rings.md#этапы) · Planned · Output in [research 82](../researches/82_native_four_rings.md) and testcases/reports/

## Goal and acceptance

Determine how the unmodified game handles two ring positions and where an extension can preserve that behavior. The result is a reproducible trace for each equip and unequip path, including a third-ring control, and a recorded comparison of possible extension points. This phase changes no released package.

## State, 25 December 2026, 18:50

🎯 **The middle finger, one for both hands.** [OWNER] 25 December 2026 18:49 Minsk · the answer B on the page of [interview 067](../interviews/interview_067_komp_ring_finger.md), «Средний. Кольца стоят рядом и касаются друг друга. Рука выглядит богаче.» [AI] The words are those of the option he clicked. [/AI] The source has it already.

**The module works in the game,** [report](../testcases/reports/2026-12-25_komp050_four_rings.md), builds 2 and 3, public half 73be901. The points below are those of 17:55, what the runs have answered stands behind each of them.

- [x] The module is written and compiles without a warning, `.work/ft_rings/github/mods/KrinikOblivionFourRings`, commit 7cbd902 of the public half, not pushed: a push of that branch would publish 3d98aa6 too.
- [x] Without the game: `test_rules.cpp`, 16 states of the hands, the memory of the fingers, the text of the save. `komp_rings_places.py`, seven places against the game file, a spoilt byte was found.
- [x] Eight starts since 18:23, C0 to C6 and C9 to C12 pass, C8 in part. The plan of the first run was, one start: t4 or t5 with UnlimitedRingsRedux.esp out of Plugins.txt, the scripts of DynamicMagicCrafting off, KrinikFourRings.dll away, the new DLL in `MSPR/mods`. Then C1, C2, C3 of [the cases](../testcases/TC_komp_rings.md). The log line `KrinikOblivionFourRings 1.0.0 build …` in `MSPR/logs/MSPR.log` first, a refused place is named there.
- [x] **What the run had to answer, all of it yes but the last:** four effects live after a new start and after a quick load · the text is shown · the figure shows slots 11 and 12 · a ring in the first person appears · two rings of one record are refused by the game itself, with the module and without. The questions were: do four effects live after a load, 65A1AB0 · is the text behind `LOC_SC_KR_RingsLimitFour` shown, the key came with the pack of Redux and its table has to stay · does the figure of the bag show slots 11 and 12 · does a ring in the first person appear when it is put on from behind · are two rings of one record possible at all.
- [x] The control C0 without any module of rings: build 1 refused to start, so the first run was the control.
- [x] **The page for Nikolai,** answered 18:49, the middle finger. From the hero's own eyes none of the three fingers shows a second ring, the fist hides it: which finger, middle or ring finger or little finger, one for both hands. Still missing for it is the view of his own eyes, `komp_rings.py step <run> eyes` and `eyes 00000C0D`. Until then the source says the middle finger, one line, `newFinger`.
- [x] The step of the composer, `tools/pack050/four_rings.py` with `test_four_rings.py`, private 7f635ce of `feature/native-rings`, 25 December 18:10. The rows `four_rings` and `rings` were composed twice on the published 0.4.4 and verified. `ring_pictures.py` gives 200 pictures without Redux, one ring needed one name for both languages. Not merged into `0.4.7` yet: Codex has uncommitted work in `.work/ft_047`.
- [x] The words: README of the module, `mods.json`, `chapters.json`, the tables of the README, seen in the game before they went in. Merged with KrinikOblivionIcons into `0.4.7`, private 7df5490 pushed, public 5e3ba67 not pushed.
- [x] Trial pack t9 out of that, `.work/trial047/t9`, catalogue `7a1b18c5ed1a`, 25 December 19:23, all eight variants verified, the module in every Full and nothing of the old mod.
- [x] The first start of the composed pack, t9, 25 December 19:28, [report](../testcases/reports/2026-12-25_komp050_t9.md). With build 4 it is still to come, t10.
- [x] C7, C13, the quick key of C3 with build 4, a sword and a spell for C8, C16 the ring that strips the hero, 25 December 19:28 to 20:04.
- [ ] Full EN once. C15 has numbers and no scene of its own.
- [x] A save of the old mod with four rings, C11, 19:00. It was made on 0.5.0 t9_chosen with Redux in it, the same mod as in 0.4.6.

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
