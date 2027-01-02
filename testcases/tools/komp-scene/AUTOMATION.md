# Game automation · operator guide

> **Created:** 30 December 2026 Minsk · **Parent:** [Epic 88](../../../plans/88_EPIC_game_automation.md) · **Status:** Archived observations and offline checks · **Outbound:** [Entry notes](../../GAME_AUTOMATION.md) and [run report](../../reports/2026-12-30_coord47.md)

## Choose the shortest verified path

### Reading a play

[Epic 88](../../../plans/88_EPIC_game_automation.md) asks us to eliminate manual delays on repeated game checks. Use `python -B -X utf8 testcases/tools/komp-scene/route_timing.py --changes .work/plays/RUN/NAME.jsonl` for one or more logs. The report is diagnostic only. Read final counts, any intermediate reversals, the last screen, the failing step and the last confirmed action. The existing timing command and access checks remain separate.

- [x] Compared B3, both transfer directions, failed approach, missed travel and dead hero on [36 logs](../../reports/2027-01-01_agent_tools.md#play-summary). Failed checks stay separate from successful observations.
- [x] Checked malformed and incomplete records, post-stop input, retry and isolation in test_route_timing.py. Input files remain read-only.
- [x] Measured report size, time and coverage. No new game call. The result is a summary of recorded checks. A complete prefix alone cannot establish completion of a case.

Use the [stand binding](ROUTE_STAND.md), [load review](ROUTE_LOAD.md) and [System exit](ROUTE_EXIT.md) instead of rebuilding a private launcher per session. The d20 confirmation used the previous manual review procedure. The new load helper has replay coverage. For d20 the [combined target and quest checks](GAME_ROUTE.md) replace separate manual focus, collision and QuestAdded calls on the tested route. Keep authorized decisions separate. [Paired-client qualification](../komp-pair47/PAIR.md) has its own guard.

Use the [primitive catalogue](VISUAL_CATALOG.md) and [searchable index](oblivion.tsv). After recovery run [the series reader](VISUAL_SERIES.md) once. A missing command result stays visible even if the corresponding picture exists.

1. Use /game-automation and /game-knowledge. Run from KUMM. For a live run check [the current game route](../../../games/OblivionRemastered/ROUTES.md), active lease, two independent settings archives, save guard, recipe, receipt pair and operator identity. Never send input from a second transport. Keep the UE5 world hold and travel guard. A timeout ends a state-changing attempt.
2. Read a [target or QuestAdded](GAME_ROUTE.md) through the current camera and component methods. Use the actual reference and its separate native and mounted bases. Check the reply and the active widget tree before any next action. A locked target, an obstruction, a red prompt or an uncertain result cannot authorize input. Only a confirmed successor screen completes a transition.
3. Use [visual parts](VISUAL_PARTS.md) and [color and caption evidence](VISUAL_EVIDENCE.md) when the player's screen matters. Store new pixel references in **lossless WebP** and compare the decoded pixels. Legacy compressed frames only establish what was recorded. Preserve the originals separately. Use the smallest region with enough context to reject another control. The exit question needs the actual text and buttons.
4. After normal recovery run the timing reader below. Compare runs with the same route and decisions. Locate the biggest avoidable gap, name the changed method, and remeasure. Put the result in the run report. Add a regression to the owning test and link it in the short entry notes. Promote a replacement only within its demonstrated scope. Never re-run an accepted player case just to improve the numbers.

## Repeat from KUMM

The hook checks and timing failure tests need no game. The archived runs remain private. All Python tools use -B. The isolated UI replay needs Lua 5.4 and luac on PATH. The OpenCV environment used Python 3.14 and opencv-python-headless 4.14.0.94 with NumPy 2.6.0. Keep OpenCV off the game thread.

~~~powershell
node tools/test_game_knowledge.mjs
$scene = 'testcases/tools/komp-scene'
python -B -I -X utf8 "$scene/test_route_timing.py" -v
python -B -I -X utf8 "$scene/test_game_route.py" -v
$cv = '.work/opencv/Scripts/python.exe'
& $cv -B -I -X utf8 "$scene/test_visual_parts.py" --replay
& $cv -B -I -X utf8 "$scene/test_visual_evidence.py" -v
$runs = 'd1743enroute45d','d1743ruroute45b','d19en46c','d19ru46a','d19ru46b','d19ru47a' |
    ForEach-Object { ".work/coord33/runs/$_" }
python -B -I -X utf8 "$scene/route_timing.py" $runs
~~~

For a fresh workstation create the private environment with `python -m venv .work/opencv` then `& $cv -m pip install --only-binary=:all: opencv-python-headless==4.14.0.94 numpy==2.6.0`. Use the benchmark flag only with a free machine and unchanged archives.

## What the timer means

Use the original closed desk folder with intact operation times, channel identity, request, intent, reply and exit evidence. The report measures the active marker through the last nonterminal reply. It includes the first delay. It checks final exit evidence separately. The three largest gaps identify where to inspect the log. They include travel, mandatory holds, script work and decisions. File modification times include transport overhead and are not an engine profiler. A copied, retimed archive or a different branch is unsuitable for an end-to-end speed claim. Compare loading and restoration timestamps separately.

## Evidence and recovery

Use the [feedback archive reader](FEEDBACK_ARCHIVE.md) on local inputs. Keep each process separate. A second writer may describe the same crash. A module being present is insufficient evidence of causality. Do not copy private logs into issues or the repository.

Record a new observation using the work-area commands from the skill. For a known result cite the existing report and matching inputs. Update the game's map for new engine behavior. After a lost reply leave the original evidence intact, follow the operator recovery procedure and verify the restored data. Never modify a prior receipt or replay a terminal action to complete a timing report.

**What lies round the hero, and what stands twice,** 2 January 2027: `trial/things.lua METRES [PATTERN]` names the placed things with their number, distance and height, `twins METRES` every number two visible actors carry. Weapons and shields of people carry the number of their kind, so two guards make a twin that is none. screen.lua takes the one visible actor when a load has left hidden ones, [bug 335](../../../bugs/335_komp_hidden_twins.md). [Run](../../reports/2027-01-02_coord71.md#behind-loads).
