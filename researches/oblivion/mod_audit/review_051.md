# 0.5.1 | quality_m independent review for coordinator 22

27 December 2026, Minsk. **Current decision for f0dba1b: proceed to D1 only on disposable data.**
See the final section for the remaining single-row retry issue. The hold on R1–R3 below concerns
the original 861e72d implementation. No game was started and no GitHub request was made.

Private 8c8c2b3 against main bd900c5. Public 861e72d against v0.5.0. KUMM HEAD at entry ec8e7973.
Basis: plan 189 rows 1, 3, 4 and 13, TC_komp_magic_delete D1–D8, rule 31. The three
magic findings distinguish what the real executable does from what was demonstrated with a substitute dispatcher.

## R1 · Critical · closing a question can supply the same answer as explicit consent

Public mods/KrinikOblivionDeleteSpells/delete.hpp:49,59–62,152 and 170–171

```cpp
static bool occupied() { return tile(1016) != nullptr; }
return game<Dialog>(0x6568d40)(question,reply,1,"LOC_HC_MenuGamesettings_sYes",
static bool yes() { return game<int64_t(*)()>(0x6569a70)()==1; }
```

Input: a spell question is present and the native close path 6568590 disposes of it without a click.
Keep Magic, the current row and spell alive through the callback. Another input: an unrelated message
is present at show time, with tile 1016 absent. The guard misses that message and the new question
can dismiss it. The actual MessageMenu ID is 1001. Changing only 1016 to 1001 does not repair
the fallback answer.

Evidence from the coordinator's 1.512.105.0 copy, read via komp_exe_dis.py and komp_exe_vtable.py:

- MessageMenu at 863FDC0, slot A0 → 677E230 returns 3E9. 677D4EF–511 looks up 3E9, closes and destroys a previous message. 677D53A names message_menu.xml. The wrapper 677DEC0 uses the same ID.
- 677D4D5 stores the third argument. 677D637 initializes manager+128 to FF, 677D63E stores the callback at +B8, 677DB98–9C copies that argument (1) to menu+C0.
- 677DF9D–C2 writes clicked ID minus 4 plus C0. Button 4 gives 1. Without a click,
  65685A8 calls 677CAD0, 677CB4C–65 substitutes C0 for FF. The destructor 677C742–749
  transfers the callback to manager+130. 65D98D1–E4 takes that callback and calls it.
  6569A83 reads and clears +128. Both routes can therefore report 1.
- Refutation check: closing Magic itself increments the epoch and can prevent deletion.
  The dangerous case closes the question alone. No claim that a particular keyboard event always
  reaches this path, or that a live deletion occurred. Test forced close, Escape, another message,
  explicit No and explicit Yes with an observer substituting for removal first. Make the default a
  rejection and require explicit consent. Confirm first-button ordering in the actual translated menu.

## R2 · Critical · the displayed name and the deletion identity are captured at different times

Public mods/KrinikOblivionDeleteSpells/magic.cpp:143–145,275–278 and delete.hpp:131,144–147,160,170

```cpp
requestSpell(snapshot.index, snapshot.name.c_str());
original = resolve<Native>(pair,index);
if (active() && !Native::occupied() && resolve<Native>(pair,index)==original && active()) {
```

Input: UI selection 2 points to C (333 hex). Queue start(2,"C"). Before the first TES callback,
replace that list entry with B (222 hex), preserving the same menu, view model and selected index.
Let show run, then confirm. The question retains C. The first resolved identity is now B.
Both later checks succeed for B. On the MSVC stand the checked removal stub only accepts B.
Observed `question=Delete the spell “C”? originalNow=222` and one removal of 222.
No game spell was touched.

Refutation check: the shipped test_delete.cpp:139–141 swaps after show. That case is rejected.
The new case swaps before show. The UI check compares the current item to the current cached hover,
not an immutable per-request selection. Also guard the interval from check to apply. Bind the
question to the exact resolved form, or refuse a changed selection generation before prompting.
Same-name spells still require identity. D3 should exercise both sides of each queue boundary.

## R3 · High · the dialog reply has no request identity and cancel alone cannot release a lost reply

Public mods/KrinikOblivionDeleteSpells/delete.hpp:117,147,150–153 and magic.cpp:227–232

```cpp
static void cancel() { ++epoch; }
if (!Native::ask(question.c_str(),answer)) finish();
if (!enter(Stage::asking,Stage::recheck)) return;
```

Input A: decline request A, open B, invoke the saved A reply again with the answer source returning Yes
while B is asking. Unlike show/apply, answer has no serial. The old reply claims B. MSVC stand
`stale A during B: removes=1 refreshes=1`. The shipped double reply in tests/test_delete.cpp:145
is within the same request and cannot expose this. A synthetic delayed reply demonstrates the D2
protocol gap. Actual duplicate delivery by the game was not observed.

Input B: after show, call cancel and never deliver the callback. Every new start is rejected at
the idle transition. Stand `asking=1 new_request_queued=0`. Delivering the omitted callback restores
the next request, `new_request_queued=1`. The executable has one callback slot (R1), not a queue of
replies. A second teardown before consumption can replace the slot. Test this case at the native
boundary. Simply clearing stage on exit without invalidating the old reply makes A more dangerous.

## R4 · High · recovery treats a newer player save as disposable on the same boot

KUMM testcases/tools/komp_saves_back.ps1:20,22,25,33–34

```powershell
$late=@($there | Where-Object {$_.LastWriteTime -gt $boot -and $boot -gt (Get-Item "$t/hashes.json").LastWriteTime})
if(!$known[$n]){ "away: $n"; if($Apply){Keep $n; Remove-Item -LiteralPath $f.FullName} }
```

Input: system boots at 09:00, hashes at 10:00, the guard dies without verified.txt. The player saves
at 11:00 and closes the game before recovery. No reboot. The second conjunct is false for every file.
The new slot leaves the active save set, while a changed existing slot is overwritten by its backup.
The PowerShell predicate returned False for this timeline and True with a reboot at 10:30.
A later second reboot also misses files written between the two boots.

Refutation check: Keep copies to after before removal so this is not necessarily permanent loss.
That destination uses -Force and can itself overwrite an earlier preserved version on a partial retry.
The old timestamp test cannot distinguish an interrupted test from a later player session. Refuse
ambiguous recovery without a provable run boundary and preserve each displaced version uniquely.
No save path was opened or changed. Only the time predicate was exercised.

## R5 · High · an upload retry can delete an already public asset

KUMM testcases/tools/komp043_publish.py:69–76,123,129–133,143–145

```python
gh("api", "-X", "DELETE", old["url"].removeprefix("https://api.github.com/"))
old = release(tag)[1].get(path.name)            # a broken upload leaves a piece of that name
assert not found or found["draft"], "this release is public"
```

Input: sync starts on a draft, the server stores an asset, its response is lost, and another operator
publishes the draft before retry. The read at 76 discards the release state and identity. The next
iteration calls DELETE even when the asset is complete and public. With gh and send replaced by
in-memory recorders this executed DELETE after release returned draft=False. A changed release ID
can likewise send deletion to a new release while upload still targets the old ID.

Refutation check: the first draft assertion does work in ordinary Python at entry. It does not cover
a later state change. Separately, using compile(..., optimize=1) on the same file, a public release,
one asset and an empty patch folder reached both DELETE and release edit. Normal compilation refused
that input. The tag and public-state assertions also disappear under optimization. Require explicit
runtime checks of stable draft identity before destructive calls, and reuse a matching asset on retry.
Revalidate publication state, content and tag after upload. No token, network or real API was used.

## R6 · Medium · bad language pairs and a second-language failure corrupt a reusable input

Private tools/pack050/words_and_rooms.py:69,71–72,83–87

```python
ensure(len(pair) == 2 and all(isinstance(t, str) and t.strip() for t in pair), f"{key} wants an English and a Russian text")
files[key] = dict(files[key], source="payload/" + digest, size=len(body), sha256=digest)
```

Input: `{"LOC_FN_Name":"AB"}` reaches written as English A and Russian B. A single string
of length two is not an English/Russian pair. An injected RU collision after successful English
serialization left EN pointing to payload/4ebde790… and RU at the original. The caller received no
new bodies because insert raised, so retry on the same object cannot resolve the new English digest.
The stand used the exact insert and room_key functions with a stub only for container I/O.

Refutation check: compose deep-copies the base and a complete rerun uses a fresh object. This is
an in-memory helper defect, not corruption of the published base. No active 0.5.1 feature invokes it.
Validate pair type and prepare both languages before committing either. The same check should reject
case-only collisions within one batch, e.g. Test.esp and test.esp with the same room number.
The example reached written with two keys. The checked-in test uses fresh copies on failure.

## R7 · Medium · a missing picture can pass the media guard

KUMM tools/hooks/media-gate.mjs:28,56,60

```js
const there = (repo, file) => existsSync(path.isAbsolute(file) ? file : path.join(repo, file));
const owed = debts(repo, '-n', '400', 'HEAD').filter(([sha]) => !text.includes(sha));
```

Input: staged mods/example/script.lua, subject feat: visible, trailer `Media:` with no value.
The empty value resolves to the repository directory. `Media: mods` also passes. With one unpaid
abc1234, the next `Media: wait, film two after abc1234` passes with no Media-for trailer.
Exercised the commitMessage code with a fake log and staged paths, real filesystem checks.
Control: removing that SHA from the second wait rejects it. Check a nonempty regular file and
deduct only validated payments. No repository hooks or commits were modified.

## R8 · Medium · stamp can silently reset an established build counter

Private tools/pack041/mod_versions.py:147 and 89

```python
rows = {name: stamp(name, fingerprint(root, name), before.get(name), now) for name in sys.argv[2:]}
build=old["build"] + 1 if old else 1, builtAt=when.isoformat(timespec="seconds"), code=digest)
```

Input: in a copy of the ledger remove just KrinikOblivionGraphics (existing build 40).
The CLI expression yields build 1 even with the same digest. The ordinary plan(...) path refuses
the same input with "Incomplete version ledger. Never restart an existing counter." Reproduced
using the real functions and an in-memory copy only. A truly new module must still start at 1.
Require an explicit first registration or check an established baseline before interpreting absence as new.
This was not a reset in c1.

## R9 · Medium · two timing claims have unmetered callbacks

Public mods/KrinikOblivionCombat/combat.cpp:305–311 and
mods/KrinikOblivionDeleteSpells/magic.cpp:116–130,135

```cpp
if (auto* pc = controller()) tell(pc, "ReadyItemInput_Released", "ToggleDrawWeaponReleased");
Measure measure{keyCost};
if (!sdk->ue->isGameThread() || event->context != objectField(live(menu), "CurrentHoveredItem")) return;
```

Input: a normal successful quick key, followed by its fourth frame. The first line is in letGo,
the timer is local to pressReady. Q13 in the 27 December quick-key report measured seven presses,
441 us total and 80 us worst. The release work cannot be in those figures. Similarly a long spell
list changing hover repeatedly runs properties and its name conversion outside the request timer.
The offline UI test times a batch of 10000 substitutes, not the live count/sum/worst requested by D7.
No evidence of exceeding the budget. The defect is the missing measurement, especially a release
after the old controller has died. Add separate event timings and verify them against known counts.

## R10 · Low · the draft viewer can report success on a still-only draft

KUMM testcases/tools/komp_draft_look.cjs:3,37–38,42

```js
//   every picture has come and has a size · every film moves · both languages have the same number of points and pictures · every address answers, those that wait for the publication are named
const empty = seen.list.filter((i) => !i.w || i.shown < 20);
```

Input: one ordinary still image of width 100 in each of two equally sized language lists,
no other links and a fitting viewport. No check in this script distinguishes a single frame
from an animation. Nor does it check that two language buttons exist. The separate
komp_notes_media.py check does check at least one moving image per language before publication.
This corrects the viewer's stated coverage, not a claim that the publication path lacks that check.

## Checks and boundaries

- Read in full at the named commits: private tools/pack050/build.py, test_build.py, words_and_rooms.py,
  test_words_and_rooms.py, tools/pack041/mod_versions.py. Public mods/KrinikOblivionCombat/combat.cpp
  and rules.hpp, both changed KrinikOblivionGraphics scripts (main.lua and WaterRays.lua),
  KrinikOblivionTweaks/Scripts/KrinikCameraDistance.lua, and all seven files of KrinikOblivionDeleteSpells
  including tests. Compared the public changes against v0.5.0. No user home, personal source path or
  token found in the changed public lines. The public test contains the standard VS Installer path.
- Read in full in KUMM: tools/hooks/media-gate.mjs, tools/private_pages.mjs, testcases/tools/
  komp_saves_back.ps1, komp_exe_find.py, komp043_publish.py, komp_draft_look.cjs and TC_komp_magic_delete.md.
  KUMM source SHA-256 prefixes in that order (excluding the case file) f765471fd233, a8bd05c68821,
  9ce17f390776, 1b8ba8520ba6, d22809f7408c, b615bc64ea7e.
- Partial supporting reads: plan 189 through the 0.5.1 table, bug 251, quick-weapon cases and report,
  the native deletion report and research, SDK 39, common wrapper, strings.py, original backup/restore
  path, selected executable branches, combat harness and water ray fault tests. Read test_water_page.lua
  in full. No full review of unrelated modules, unchanged supporting Lua files, SDK internals, all
  history or binary payloads. Did not compile the pack, unpack containers, contact GitHub, start
  services, install hooks, edit player data or exercise the live remote.
- Candidate c1 SHA-256 1024e0cb161e74e0f06f60b6db9fba4e7dffc09724b9d0fcad608bfcd4b69db6.
  Independently compared eight profiles with f17, hashed all changed payloads. Fixed changed one
  artifact each, Full changed or added eleven each and dropped four each. No old DeleteSpells entry.
  Both language and voice pairs use the same new DLL 35231b4c1f90…; its version file agrees. The
  offline report references f859ae031e60… built at an earlier time. No source difference under
  DeleteSpells from 00bd023 to 861e72d. Matching source is not proof of live acceptance of the new binary.
- The MSVC boundary stand reused tests/test_delete.cpp without its main, with the original delete.hpp,
  SDK 39, /std:c++20 /utf-8 /EHsc /O2 /MT and a local test entry. No product changes. The author
  received the reproduction inputs. All removal and release actions in negative checks were fakes.
  No live reproduction is claimed. The checks of R1, R9 and R10 were by reading, not simulated UI.
- The water fault test returning nil on exception, stale byte checks, ordinary quick-key unsubscribe,
  class watcher rollback, first-person shadow event and SDK input-thread guarantees were read.
  No additional finding established for these changed paths. Still exercise W17/W10, Q8/Q9, shadow
  after travel/load and third-person restoration, and D1–D7 on a disposable character after fixes.
  Existing tests or a successful build cannot close those cases. No blanket safety or FPS verdict.

## Follow-up before D1 | requested by delspell at 16:07 Minsk

Read the four-file uncommitted diff from 861e72d in ft_delspell/github. The reviewed delete.hpp
had Git blob prefix c85f005. No change to those files here. Author's test_ui.py with --mutate and
the copy of 1.512.105.0 passed 16 sites, 2 hook entries and 4 mutations. The global callback is
now inert, the default is No and the close path checks click provenance. No physical input or actual
Escape was tested. The click-to-first-TES replacement from R2 now fails safely.

Still hold player data. The separate MSVC test included the current test_delete.cpp without main.
The author received the following inputs. The fake removal stub accepts only object B, ID 222 hex.

1. delete.hpp:165–166 `original=focus;` and :176 `question = std::string(ru ? "Удалить заклинание «" : "Delete the spell “") + text + (ru ? "»?" : "”?");`.
   UI has C at 2. First hover captures 333, then a different spell 222 at 2 is observed by the TES hover
   before start(2,"C"). The pending UI name has no generation coupled to that identity. Result:
   question C, ID 222, remove count 1. This is a simulated stale UI input, not a claim about live frequency.
2. delete.hpp:155 `return active() && focusEpoch==opened && focusIndex==index && focus==original;`.
   While the dialog is open, hover(1) and hover(2) and then explicitly confirm. Removal count 1.
   This violates the requested cancellation on any row change. Check a monotonic selection generation.
3. delete.hpp:140 `static void cancel() { ++epoch; }`. With no close event at all after a cancel,
   the next start remains blocked at asking. After an ordinary close the retry starts and the stale
   A callback does nothing during B, as required. Confirm whether all exit paths actually deliver onClose.

R4/R5/R7/R10 are being addressed separately in KUMM via delspell. Synthetic regressions on the old
tools reproduced 11 failures among 13 Python cases and nine failures in the original JS run. The fixes
passed 13 Python and 15 Git/Chrome cases in the isolated mirror. No additional review of author changes
is implied by this record.

## Follow-up before D1 | second working diff f0dba1b

16:14 Minsk. Rebuilt a separate stand on the current header, using the test's native fixtures
with names supplied at spell+38. First request with the correct literal name showed the expected question.
A string key with no resolver and a mismatched localized name were refused. The mapped key was accepted.
Replacements at the same slot, including equal form and name with a different object after the question,
did not delete. Hover 2 to 1 to 2 invalidated the pending request. Cancel without close allowed another
request. The stale callback, foreign dialog and negative answer caused zero removals. One explicit
positive answer led to one removal and one refresh. No real menu interaction.

Remaining retry detail: delete.hpp:173–175 and 193 keep replacedInPlace set until a different index
or epoch. An immediate retry with the correct new name at the same index produced no question.
Changing focus and returning did open the question. tests/test_delete.cpp:61–64 does this automatically.
Do not weaken the stale-selection guard. Check a single-row list and provide a safe reselection path.
Proceed only to an isolated live D1 trial. Check real button identity, Escape, forced close and retry
before a release. This assessment supersedes the earlier one only for the second working diff.

The first delivery of the second assessment matched digits in a chat ID and reached coordinator 19.
A correction was sent there. Delivery to coordinator 23 (46025c60) was confirmed after selecting by
the actual title. For future sends compare the title field separately from the identifier.

**Final D1 decision for f0dba1b.** A disposable-save test may proceed. The author owns the single-row
reselection correction and its test at delete.hpp:173–175,193 and tests/test_delete.cpp.
Before release, verify physical Escape and the actual button mapping in game. This is not a release approval.

## 16:25 Minsk | delivered corrections and handoff

The author added the single-row regression in tests/test_delete.cpp, blob c1cff8f, lines 181–201.
I read it and ran the updated test_ui.py with --mutate and --image on the coordinator's copy.
Sixteen sites, both hook prologues and all seven negative mutations passed. A changed single row
stays protected on repeated hovers. After a menu exit and re-entry, a fresh explicit confirmation
succeeds. The header remained f0dba1b. D1 decision unchanged.

R4/R5/R7/R10 are in KUMM commit 38cd1d50. Delspell handled the seven files, which I verified byte
for byte. The public state and backups were simulated only. See testcases/TC_quality_m_051.md.
The coordinator reports responsibility for R6.

R8 and R9 were requested as patches only. I made no edits to the source checkouts and handed both
patches to coordinator 23 for review. Each passed git apply --check --whitespace=error, actual
application in an isolated copy, normalized text equality and git apply --check -R.

- r8.patch is based on the working copy ft_051_small including HUD, FourRings and module_build.
  Run `python -B -X utf8 tools/pack041/test_quality_m_stamp.py`. Three failures before, all four
  passed after application. Use stamp for existing modules and register only for a deliberate new entry.
- r9.patch targets public 861e72d. Compile mods/common/tests/test_quality_m_costs.cpp twice with
  MSVC x64, /std:c++20 /utf-8 /EHsc /O2 /MT /W4 /WX, the SDK 39 external include directory and
  /Imods/common /Imods/KrinikOblivionDeleteSpells. Also include a scratch folder containing
  build_info.h with KOMP_BUILD 1 and KOMP_TIME "review". Define TEST_MAGIC only for the second
  build. Both executables returned 2 before the patch, each naming its missing counter. Both passed
  after applying the patch. On the second run, 4 weapon key frames and 2 Magic properties observations.
  No extra subscriptions. Refresh both module stamps before integration. Actual game costs remain open.
