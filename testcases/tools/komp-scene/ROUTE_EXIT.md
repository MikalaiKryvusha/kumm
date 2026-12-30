# System exit in three operator decisions

**Before the first step:** this route refuses once a page of the hero, the map of the command markers or a menu has been open in the run, «no independent closed-inventory evidence», and the refusal blocks the session, d20ru61a op217. End such a run, and every run whose question is not the exit, by [route_end.py](route_end.py), d20enfull61a op250, code 0. A run that has fallen goes back by [route_recover.py](route_recover.py). [Runs](../../reports/2026-12-30_coord061.md#runs).

[TESTED: 2026-12-30 · Full RU d20, testcases/reports/2026-12-30_coord47.md](../../reports/2026-12-30_coord47.md#installed-d20). In d20ru47a 013–018 the three deterministic file gaps measured 0.376, 0.345 and 0.666 s, totalling 1.387 s against the prior 22.586 s. Two independent visual decisions accounted for separate gaps of 18.148 and 12.484 s. Verified the complete terminal intent, original PID and birth, ACK, code 0, guard 0 and 64 restored. Run test_route_d20.py to replay the closed transcript.

The original host and post19 publisher perform the six existing steps. The operator chooses to leave a verified gameplay scene, checks the System page, then checks the desktop warning. No client approves its own picture.

Use [a currently bound stand](ROUTE_STAND.md) and the standard guard. Keep the same original run, language, boot, PID, hexadecimal start, private copies, receipt SHA and **first** menu number N throughout. Never use a spent session. Use Python from the main KUMM root in the authorized operator context. For another build add its independently reviewed --catalog-sha to the common arguments. Include --voice original for that profile.

```powershell
$x = 'testcases/tools/komp-scene/route_exit.py'
$a = @($run, 'ru', $boot, $gamePid, $started, $N, '--copies', $copies, '--sha', $sha)
python -B -I -X utf8 $x page @a
```

1. After reviewing the current world, request page once. The existing remote checks the free player twice, sends Escape once, returns the matching System page and captures menu44_page.webp. **Stop and inspect this actual image.** Verify Exit Game, distinct from Main Menu, with no popup. If correct, set $p to the returned page token and request the question.

```powershell
python -B -I -X utf8 $x question @a --approve-page $p
```

2. The host checks the same page before opening its quit dialog. It verifies both warning lines, desktop mode and buttons. **Stop and inspect menu44_confirm.webp.** Confirm the warning about losing unsaved progress, desktop destination and Yes/No or Да/Нет. Take $q, $review and $dialog from the final JSON fields question, review and dialog. Preserve the entire literal dialog string, including vertical bars and the trailing #. Only after a separate positive operator decision submit the exit.

```powershell
python -B -I -X utf8 $x exit @a --approve-page $p --approve-question $q --approve-review $review --approve-dialog $dialog
```

3. Submitted means the terminal request was published. Never send another. There is no terminal op.out. Check menu_exit.intent, menu_exit.result, original PID and birth, ACK, code 0, guard 0, restored 64, completion marker, two settings backups, all profile files, both receipts, crash inventory and lease release. Do not retry a timeout or interrupted phase. For lost console output only, review-page or review-question with the common arguments returns the existing review at its exact boundary without sending anything.

The two tokens bind the current actor, all prior validated operations, build, receipt, ordered menu responses and original frame bytes within each producing operation. The frame check validates the WebP container and chronology. Content remains the operator's decision. No new pixel reference is created.

## Offline evidence

Run `python -B -I -X utf8 testcases/tools/komp-scene/test_route_exit.py`. Seven tests cover the original RU jobs in .work/coord33/runs/d19ru47a 031–036, EN d19en46c 039–044, wrong language, changed pictures, partial output, misplaced or missing approvals, repeated terminal request and the real post publisher in a temporary directory with simulated host and journal. The historical WebP streams are read as recorded. NTFS tick 1798633200000001700 rounds down through st_mtime relative to st_mtime_ns / 1e9. The fixture now uses separate simulation times strictly inside the interval. The unchanged production journal rejects that premature event. Fifty repeated pairs passed.

In d19ru47a, the three gaps between deterministic operations were 4.361 s, 9.612 s and 8.613 s from reply write to next request write. An offline run measured 55, 24 and 52 ms between the corresponding instrumented Python calls. These values omit real transport, rendering, operator review and startup. Use the timing tool after protected recovery for the actual elapsed change. The two human decisions are intentionally separate.
