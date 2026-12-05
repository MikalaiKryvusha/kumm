# Bug 156 — Svarog: modal windows do not pause the world

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- summary ticket of 2026-11-30 (`сводный_тикет_по_багам_и_импрувментам_от_30_ноября_2026.md`): «При чтении записок философа, туториалов - и прочих писем в виде модальных диалогов - нужно ставить мир на паузу.»
- summary ticket of 2026-11-30 (`сводный_тикет_по_багам_и_импрувментам_от_30_ноября_2026.md`): «При появлении диалога с вестями мира игра словно замедляется, но не ставится полностью на паузу. А через какое-то время вообще начинает работать с обычной скоростью. Нужно ставить игру на полную паузу, пока диалог открыт. Снимать с паузы по закрытию диалога.»

## Symptom

With the philosopher's notes, tutorials and letters open the world keeps running; with a World News window the world slows down but does not stop, and after a while it runs at full speed again.

## Done when (observable)

- While any modal window is open (news, notes, tutorials, letters) the world stands still; it resumes when the last one closes.

## Cause (code recon 2026-12-05)

`KUMM/.work/svarog_decomp/full/WorldEventsManager.cs:1889–1920` (`ShowHideEventManually`) stops time only when the event has `isStoppingWorldTime`, otherwise calls `UtilMethods.SlowDownWorldTimeSpeed()` (`Time.timeScale = 0.1`, `UtilMethods.cs:215`); any other call of `ReturnBackWorldTimeSpeed()` (`:229`, `timeScale = 1`) — another popup closing — resumes the world while the news is still open. Notes and tutorials call nothing.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. One pause owner in our mods: a counter of open modals → `Time.timeScale = 0` while > 0, the previous value back on the last close; the game's own slow-downs and resumes do not override it while a modal is open.
2. Neighbours: the inventory pause (`Hud.cs` already pauses with the bag open), fast travel, dialogues.

## Decisions made without the owner

— filled at closing.
