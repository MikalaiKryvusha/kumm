# Epic 88 · Faster verified game tests

> **Created:** 30 December 2026 Minsk · **Parent:** [Master plan](../MASTER_PLAN.md#what-matters-now) · **Status:** Phase 1 in progress · **Outbound:** [Workflow review](../researches/88_game_automation.md), [owner decisions](../PROJECT_HISTORY.md#30-december-2026--game-automation-by-response)

## Goal and acceptance

Deliver KRINIK's working KOMP build faster. Eliminate manual delays on repeated game checks. Preserve the observed player action, normal failure behavior, saves, settings and release boundaries. Every session should start from a tested method.

1. Compare the same player task, start state, expected outcome and failure controls. Measure first confirmed state to next command and the complete route including launch and recovery. The new route must use fewer manual decisions on deterministic steps and finish faster. Report mandatory holds, operator decisions and missing data separately. Never infer speed from short checks alone.
2. With the hero facing a target, obtain pose, actual item, HUD, lock and first collision in one acknowledged read. Refuse an unexpected room, object, permission or lost response without sending a second action. Repeat on a different case. Verify a separate UI transition by its actual successor state.
3. Identify small visual elements on held-out frames faster than on the entire frame. Reject absent, ambiguous and transitional controls. A visual match cannot authorize an input.
4. On two eligible independent branches verify identity and isolated responses through both exits and one restore. No unverified quest result. Keep graphics, CPU, GPU and frame-time claims on one restored normal client.
5. A new session gets the skill, current route and regression cases. A stale read, missing evidence or false outcome fails the corresponding check. Recovery and explicit stops remain available.

## Ordered phases

### 1 · Instrument and implement the current routes

30 December 2026 · [Combined review and real measurements](../testcases/reports/2026-12-30_coord47.md#tool-verification). The scripts, timing checks and operator guide are integrated. The d20 pair demonstrated stationary observations. Keep the unmatched full-route benchmark and independent room visits visible in plans 89 and 92.

Entry. Six archived runs, the d19 recipe, the paired d15 experiment and the five GitHub issues. These work packages can proceed independently on recordings. Each is a phase-one operational plan.

- [ ] **Measure the gaps and compare equivalent routes.** [89](89_epic88_1_timing.md) · [#1](https://github.com/MikalaiKryvusha/kumm/issues/1) · coordinator.
- [x] **Drive the next step from the active game response.** [90](90_epic88_1_routes.md) · [#2](https://github.com/MikalaiKryvusha/kumm/issues/2) · routes47.
- [x] **Find visual primitives on independent frames.** [91](91_epic88_1_vision.md) · [#3](https://github.com/MikalaiKryvusha/kumm/issues/3) · vision47.
- [ ] **Prove isolation before running two clients.** [92](92_epic88_1_pair.md) · [#4](https://github.com/MikalaiKryvusha/kumm/issues/4) · pair47.
- [x] **Keep the fastest verified method discoverable.** [93](93_epic88_1_knowledge.md) · [#5](https://github.com/MikalaiKryvusha/kumm/issues/5) · coordinator.

Exit. Reproduce the baseline, run the real readers against archived evidence and exercise adverse inputs. Reconcile all five reports and remaining live-only questions. Check the hook from both client registrations. Review the combined change once and apply the project judge. A blocked pair never prevents an independently safe single-client test.

### 2 · Validate on the installed build

Enter each route with a checked implementation, matching recipe and verified recovery. Verify [case 325](../bugs/325_DONE_komp_settlement_quest_containers.md) first, with the corrected D2 placement and independent D0 control. Compare the player's view, actual quest stages, inventory and elapsed times. Compare independent branches on two clients only after the current guard qualifies. Exit with a verified improvement, complete restore and recorded remaining release risks. A rehearsal never counts as gameplay.

### 2a · The kit of basic actions

[KRINIK's order, 30 December 18:05](../PROJECT_HISTORY.md#basic-actions). Goal: any mod is walked through by a short list of lines, at the speed of the game. Tool: [play.py](../testcases/tools/komp-scene/play.py) with [screen.lua](../testcases/tools/komp-scene/screen.lua), rule 48.

- [x] 30 December 18:58, but offer and running. Every command has one live pass on d20 with its seconds: near, use, enter, say, offer, take, put, continue, message, toast, close, walk, gold, jump, hold, turn, disabled.
- [ ] Every command refuses once in the game where it has to: a wrong caption, a red prompt, a lock, a reply that is not offered.
- [x] test_play.py, 47 cases, play60. An offline suite with a fake game goes red on a double press, a lost answer, a wrong count and another window.
- [ ] One acceptance play of all commands on one loaded world, run by one line, with a table of seconds and the limit for each. Target: no step waits longer than the game does, apart from the 45 s and 30 s of a travel.
- [x] Reman and Agni, three chests, six doors. Two people, two containers and two doors of different mods pass without a change of the tool.

- [ ] The scripts of a run lie outside of Git, .work/coord061: prep.sh, fixed_prep.sh, chain.sh, parts.py, sheet.py, readnotes.sh. Move them beside play.py when the series of coord062 is over, and name them in ROUTE_STAND.md.

### 3 · Replace the slower path

Use the observations from phase 2 to promote the validated routes. Reuse the components for another 0.6.0 case. Check a fresh session can start without rediscovery and demonstrate the same refusals. Retire only superseded instructions and preserve the original evidence. The operational plan for each later phase follows the previous review.

## Decisions and limits

The first benchmark is furniture because a mistaken target can misrepresent quest progress. Operator-only actions stay separate. No irreversible change, loss of a feature or public release is authorized by this epic. Estimates will be recalibrated from complete comparable runs.
