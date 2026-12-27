# Independent review of the combat skills in Full

27 December 2026 Minsk · quality_p / 8988c6c1 · [NOT-TESTED] in game
[Agreement](../../../interviews/interview_072_komp_combat_curves.md) · [Cases](../../ft_060_combat/plans/NEW_epic176_combat.md)
Private d106c04 and public 83aedb7, feature/060-combat-skills. No source changes.

**Follow-up, 17:26 Minsk.** The author's revised driver addresses the observation gaps below
on the offline stand. See the [retest](review_c3_quality_p_2.md). The older reproduction loads
the original driver from d106c04 in memory to preserve the counterexample. Reran at 17:26:41.

## Checks planned before execution

**Verdict · partial.** The two weapon calls agree with answer A on the private image.
The HP driver cannot establish inventory parity, individual near-100 values or the hidden-shot rule.
The numbers below describe a fixture with substituted game inputs. Functional run: NONE.

- [x] Check the three weapon terms, extra inputs, two loading orders and Alchemy offline.
- [x] Challenge the driver with no equipment feedback, mixed laws, interrupted setup and cleanup.
- [x] Check the composer on c3 without compiling, including wrong ownership and repeat.
- [x] Report findings to combat23 and keep the coordinator informed.
- [ ] Live HP, displayed item damage, stealth, rollback on old saves and frame cost remain with the coordinator.

## High · missing acceptance evidence

1. **The displayed number can be wrong while all 60 rows pass.** Private testcases/tools/komp_combat_skills.py
   lines 53–84 and komp_combat_dll.py lines 90–102 versus plans/NEW_epic176_combat.md lines 29–38.
   The former uses the requested form and reads only AVs and integer HP. The latter calls the same
   calculator with two flags and bounds the rounding of its own output. Neither reads a displayed
   number. My mock ignored all equip commands and provided no inventory value. All 60 rows passed.
   At skills 98, 99 and 101 it used the old linear law in all 18 cases. The integer loss was identical
   after rounding. Of 48 non-anchor rows, 20 also accept a rounded linear hit at the current tolerance.
   The complete grid would still reject an entirely linear law. This is a measurement limit.
   Read the equipped weapon and ammunition after switching, the actual item panel and the individual
   hit event before rounding. Check unequal Strength and Agility both ways for a short blade.
   In particular the S400 hammer at Strength 150 gives 38.67037 damage but 32.22531 for half the
   ranking score. The latter still caps the attribute at 100. It cannot stand in for the panel.
2. **No hidden shot in this driver.** Same file lines 58 and 77–83, DLL fixture lines 64–66.
   The player stands. The native grid excludes every hidden row. Pair a controlled body hit with a
   hidden one at Sneak 100 and Marksman 100 then 200. Expect the same ratio 3 before rounding,
   then vary Sneak alone. Verify the actual hit count, body part, draw, slider, fatigue and bypass.
   Source supports Q2. HeroLeveling main.cpp lines 154–158 and 182–185 transform each component
   once. KrinikOblivionStealth/stealth.cpp lines 141–149 and rules.hpp lines 29–38 use Sneak,
   without Marksman. The projectile path in researches/NEW_combat_skills.md lines 48–51 adds the
   two components before impact. I found no second Marksman term there.

## Medium · setup, recovery and compatibility

3. **Camera control can remain disabled after an error on the disposable stand.**
   komp_combat_skills.py lines 52–57 and 88–90. KUMM testcases/tools/komp-combat/cases.py
   lines 229–242 disable look input before further fallible operations. The driver starts its
   try afterwards. A failure during clear in finally also skips restoring look. Mocked both
   failures independently. Each trace contained only look off. Enclose setup and give return of
   control a separate cleanup path. Preserve the prior state and make retries safe for toggles
   such as tgm (more.py lines 143–148). The 30 s at line 53 precede field travel, positioning
   and weather changes (more.py lines 172–189). For measurement hold again after positioning.
4. **An active HeroLeveling log alone cannot prove uncapped growth.** main.cpp lines 160–179,
   225–232, 301–304. The stock routine is allowed to support loading before 1846. With stock
   selection left in place S400 sword reads 12.750001. Restoring 1846 yields 27.621691.
   Check the high-skill case on each cold boot. Both uncapper DLLs are present in all four c3
   Full variants. 1846 chooses the adjusted skill in the shared Luck routine. 2068 changes
   the hit attribute clamp and fists outside both redirected calls. The fixture models the
   resulting bytes and does not load either third-party DLL. Unrecognized Luck bytes stop
   the whole plugin, including Alchemy, before writes by design. Check both features at start.
5. **Existing recovery limit, not introduced by the combat diff.** main.cpp lines 215–221,
   257–270. Rollback ignores restoration failure and frees the jump page unconditionally.
   If a written call cannot be restored, its destination could be released. The byte-mutation
   cases cover preflight rejection only. No OS write failure was induced. Retain the page for
   surviving calls and report the failure if a controlled fault test confirms the path.

## Observations and reproduction

From KUMM on 27 December 2026 Minsk, 17:01:06–17:02:10. Substitute
C = .work/ft_060_combat and D = C/_work/combat in the commands.

- `python -B -X utf8 C/tools/combat_skills/verify.py .` checked 2406 table rows, 36 hit counts,
  two charts and f17 RU records. The target has 161 HP. This check is pinned to f17.
- `python -B -X utf8 C/testcases/tools/komp_combat_skills.py --offline` checked 60 generated rows.
- `python -B -X utf8 C/testcases/tools/komp_combat_dll.py D` and again with `--late`.
  Both orders refused 111 site and 98 Luck byte changes, duplicate installation and two
  disconnected-call controls. Clean retry worked. 1203 rows per site in each order, maximum
  absolute error 0.00000534. The installed bytes changed at 18 sites only in the scanned regions.
  With `--alchemy`, 84 answers and 1316 numbers held. The main routine changes no Alchemy math.
- 17:04:42 · `python -B -X utf8 .work/team21/quality_p/combat_quality_p_2.py`.
  [Independent controls](combat_quality_p_2.py) on image bb14a12b, fixture 73af0e6d8df5,
  module a7a4fba715ca. The extra 1792 cases covered negative through 10000, eight Luck values,
  four attributes and four weapon combinations. Maximum absolute error 0.00001416.
  At S0/25/100/400, Luck 50 and attribute 100 the sword gives 1.5/5.12169/12.75/27.62169.
  Under the interview conditions this gives 32 and 6 hits at 25 and 400. The C++ callback is
  one stock call and one logarithm per component, no frame loop or per-hit allocation.
  The first two runs timed 1604 calls per site per order through ctypes, medians 600–1000 ns.
  On repeat a single sample reached 1675400 ns. This includes scheduling and Python overhead.
  No inference about game-thread spikes or FPS. Record callback count, total, maximum and A-B-A
  frame cost on the same live route after the hold.
- Private tools/pack050/build.py lines 96–107, 159–160. Supplying the existing DLL in place
  of compilation changed one artifact shared by four Full profiles, none for four Fixed ones.
  Wrong edition, missing Full membership and another key failed without mutation. Repeat
  returned no new body. One DLL contains all three skills. Check the actual integrated pack
  separately. This feature branch still labels composition 0.5.1 (line 38).
- The weapon change stores no skill, item or save state. Restart without it restores the prior
  calculation if other mods are unchanged. Removing the whole DLL also removes its Alchemy
  handling. Existing damage, XP and brewed inventory are not undone by a new calculation.
  Verify old save, swap, save/reload and removal on a disposable copy. No save inspected here.

Hygiene: private fixture, negative controls and code review only. No new builds.
Functional run: NONE. No live evidence of HUD, AI, actor-specific paths, removal or performance.

EXP-0677. Check shared skill storage before applying modifiers. EXP-0812. Identify both writers of a number before judging a conflict.
AUTH: user said "Пиши координатору по ступеням до десяти строк, важные препятствия сразу."
