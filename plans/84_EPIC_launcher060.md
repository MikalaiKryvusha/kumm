# Epic 84 · Launcher 0.6.0

> 24 December 2026 Minsk · [Research and owner decision](../researches/84_launcher060.md) · [Master plan](../MASTER_PLAN.md) · [Phase 1](85_epic84_manifest.md)

## The owner takes it for released, 26 December

[OWNER] 26 December 2026 21:26 Minsk, to coordinator 13 · «Я просил починить! Я был уверен, что ты уже это починил!» · «Я думал, что мы УЖЕ ВЫПУСТИЛИ лаунчер, который может из манифеста сборки читать конфигурацию ключей для ПО, в данном случае, для OBSE.» [AI] So 0.6.0 is a debt of ours and comes before the pack 0.5.0, no small 0.5.7 beside it. Left until it can be shown to him: 1. a real start whose loaders need more than 60 s reaches the main menu, 2. a loader left behind after a hang does not lock the next start, 3. the archive of «Отзыв» holds the reports of a crash, 4. the release checklist. [/AI]

**The word for the publication is given.** [OWNER] 26 December 2026 21:53 Minsk · «Добро на решил лаунчера 0.6.0 после ревью» · «Чините ошибки, тестируйте, повторное ревью». [AI] «решил» is read as «релиз», told to him at once. The order: 1. repair what the review found, 2. test, 3. a second independent review of the repaired launcher, 4. publish, no further question, if that review lets it go. An important finding left open stops the publication. [/AI]

## The first review and its repairs, 26 December

Report: KUMM `.work/review060/REPORT.md`, 21:48, on 5a620b6. No blocker, three important findings, thirteen minor ones. Each was read against the code by coordinator 14, the three important ones are true.

| Finding | Decision |
|---|---|
| I1 with `-notimeout` a start that really hangs locks Play, update and removal, no box comes | repair: a question ends that start. It is offered only while the main thread of the game is still suspended, so nothing can be lost |
| I2 the way back closes for good when a file not touched yet is gone or changed | repair, the refusal stays where the old file is really lost |
| I3 one unusual line in an INI of the player stops the installation without the name of the file | repair, the same for letters outside UTF-8 |
| M1 «Восстановить» forgets the failed loader · M2 a game of another folder blocks this one | repaired: one check for every button instead of four copies, all buttons walked in the window, [the run](../testcases/reports/2026-12-26_launcher060_repairs.md) |
| M4 one identical file revives a dead receipt · M5 no copy of the receipt for present installations · M7 the copy is not flushed · M8 «Отзыв» does not read the copy · M9 old crash reports · M11 comments | repair, each is a few lines |
| M3 0.5.6 cannot take back a removal that 0.6.0 began | left, starting 0.6.0 again finishes it, the repair would touch the transaction itself |
| M6 a new installation applies `setIniOnce` again · M10 a pack installed by 0.5.6 gets its switches with «Проверить» or its next update · M12 dead code of old stands · M13 Russian refusals of older versions in the English window | left, [backlog](launcher057_backlog.md) |

## The window stays until the game is there, 26 December

[OWNER] 26 December 2026 22:14 Minsk · «Мне не нравится, что лаунчер мгновенно закрывается по кнопке "Играть", и дальше мы оставляем на неопределённое время игроком с его пустым рабочим экраном. Что мы могли бы изменить в последовательности запуска, чтобы лаунчер был открыт, пока игра не запустится?» [AI] It replaces the first half of house rule 26 for this launcher. Told to him at once: it goes into 0.6.0, the publication waits for its tests and review, unless he wants 0.6.0 first.

1. A press on «Играть» leaves the window open, the button gives way to the running bar «Игра запускается».
2. While the loader holds the game the line says that the mods are loading.
3. The window of the game is there: the launcher closes by itself.
4. The start takes longer than two minutes: «Завершить запуск» comes up in the same window, by the same check as the question of finding I1.
5. The start ends without a window, by a box of the loader or by a crash: the launcher says so and offers a new start and «Отзыв».
6. The launcher may be minimised or closed at any time, the game goes on.

Accepted when each of the six is seen by the buttons on the stand in both languages, and 1 to 3 on the real game. [/AI]

[OWNER] 26 December 2026 22:15 Minsk · «Макеты нарисуешь? Варианты как это показывать игроку?» · «Крутить спинер "Запуск" с кнопокой [Отмена] или как?» · 22:18 «Не "Загружаются моды", а что-то про Сиродил. Например "Сиродил оживает" или такое» · 22:19 «Сиродил просыпается...». [AI] So: a spinner and never a percentage, the loader tells no progress. «Отмена» from the first second, it takes the place of point 4, before the main menu no save is open. The first line of the list is «Сиродил просыпается…». 22:20 «Можем несколько таких строк поставить, чтобы каждый раз случайная выбиралась? Изучишь лор Обливиона, чтобы написать строки в духе игры?» · 22:21 «Законспектируй лор»: every start takes a line at random, a long one goes on to others. Forty lines in both languages with their ground in the game: [the notes on lore](../researches/oblivion/LORE_ru.md), he strikes out by number. Mockup with three variants, А the plate at the lower right, Б the spinner inside the button, В a sheet in the middle: `design/start.html` of the launcher branch, on his phone at HTTPS 50990, served by .work/coord14/serve.cjs. [/AI]

✅ **Chosen.** [OWNER] 26 December 2026 22:29 Minsk · «А, одна строчка на один запуск. И 40 строчек мало. Давай 300» · 22:31 «По лору игры, по описанию игры в интернете, на тематических и профессиональных форумах Обливион». [AI] «А» is read as variant A, the plate at the lower right, told to him, he may correct it. One line at random for one start, it does not change while the game starts. The 300 lines in both languages: `KrinikOblivionLauncher/Cyrodiil.txt` of the launcher branch, to be built in as a resource, checked by `testcases/tools/komp_cyrodiil_lines.py`. Sources: the game's texts, Wikiquote, two pages of DTF, T—J, GameRant. UESP and TV Tropes refused the reading. He may strike lines out by number, the page has all of them.

**To build now:** `Job.Stage.Start` with a spinner and «Отмена» in the plate of a running work, the window closes when the window of the game is there, a start that ends without one says «Игра не запустилась». The states come from `Komp.StartHeld` and the processes of the folder, asked by the window's own timer on a worker. The class and the moment of the first window of the real game have to be observed first. Then stands, review, release. [/AI]

## Goal and acceptance

A pack author changes launch switches, mod settings and delivered files by shipping the pack. With one unchanged 0.6.0 EXE, two catalogues must produce different launches and settings, then a third must remove the flags. Old catalogues still work. Installing a malformed update leaves the last working game intact. A retry applies the intended change once. An uninstall leaves player-owned preferences. No work enters the game thread.

## Order and gates

1. [x] **Carry the pack instructions from catalogue to installation, recovery and Play.** Use the [phase plan](85_epic84_manifest.md). Close with executable evidence and independent review. This precedes real builds so a pack cannot promise missing actions.
2. [ ] **[Integrate and measure](86_epic84_integration.md).** Start with the pack and launcher together. Run both editions, languages and voice choices. Prove bug 304 on a slow stand, new and published readers, power interruption, changed receipt, clean uninstall including the old launcher and a full-size update I/O comparison. Keep the player's ray build in place.
3. [ ] **Release readiness.** Revisit the [remaining backlog](launcher057_backlog.md), then the [release checklist](../researches/oblivion/KOMP_RELEASE_NOTES.md). Check the two language buttons and launcher and pack downloads. Publish only by explicit decision.

## Decisions made without the owner

Use existing catalogue, receipts and rollback. Keep optional flags compatible with old readers. Require explicit support for new writes. No change to download strategy.
