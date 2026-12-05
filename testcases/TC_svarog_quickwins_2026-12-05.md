# TC — Svarog's Dream quick wins of 2026-12-05 (bugs/svarog 119, 124, 148, 151, 152, 154; retest of 120–123, 125, 126)

> **Created:** 2026-12-05 · on the owner's word «работай и тестируй автономно … Мне нужна стабильная сборка сварога, в которой исправлены квик-вин баги» (chat, 14:14)
> **Parent:** `bugs/svarog/README.md` → Quick wins · **Status:** written before the run · **Outbound:** —

## Test basis

Each bug's «Done when» line (`bugs/svarog/<N>_*.md`) is the expected result; the owner's frames `bugs/svarog/frames_2026-11-30/sNN.webp` show the defect.

## Stand

- Game: `D:\Games\Svarog's Dream` with the build of SvarogsDream `main` + this session's edits (KrinikUIRework built, dictionaries deployed by
  `tools/translation_deploy.sh`), the owner's live save, launch by `bash tools/run-game.sh` (main-menu cases first, by a manual launch that stops at
  the menu). Resolution — the game's own (4K full screen); frames from inside Unity (`h.sh "shot <name>"`).
- Place: wherever the save loads; no fight needed. Immortality — not used. Items — spawned by the remote `give <id>`.
- Dictionary keys checked through the game's own text path: `settext <path> <English>` then `gettext <path>` — XUnity translates the text the game
  would show, the remote reads it back (the method recorded in the harness, 2026-10-04).

## Cases

| # | Bug | Steps (remote) | Expected | Status | Observation |
|---|---|---|---|---|---|
| C1 | 151 | `call GameLogsManager AddNewCharacterLog "Started with new character: Jana, age 25.\n Background: \n <story>"` → hub → «События» page → shot | «Новый герой: …», «Предыстория:» and the first story line start at the same left edge as the other lines | pass 14:35 | the record for Boris (a quote-free story: the harness splitter drops quotes): «Новый герой», «Предыстория:» and every story line start at one left edge; frame `SvarogsDream/_harness/qw_151_after.webp` |
| C2 | 154 | `give <id of an item priced ≥ 10 000>` → inventory → hover the item → shot of the card | a visible gap between «Цена» and a five-digit number; four digits look as before | pass 14:49 | stand: `give 426` + the game's own price doubling `static WorldEventsManager isWarHorde2 True` (set back False in the same batch): «Цена 13584» with the same gap as «Цена 6832» of quality 3 (`KUMM/.work/svarog_qw/price_5d.webp`, `price_q3.webp`); the box grows left. Control: the owner's frame s41 «Цена33960» is the old build |
| C3 | 119 | hub → «Квесты» → shot; `settext`/`gettext` «Recover the missing horn of Stribog.» and «You find a note in your pocket that says: "Follow the donkey, not the dog." What could it mean?» | both read in Russian; the Quests tab shows no English description | pass 14:36 | «Иной Путь» reads «В кармане записка: „Иди за ослом, а не за собакой“…»; the tracked «Добыча Пустынной Орды» step in Russian; key «Recover the missing horn of Stribog.» → «Найдите пропавший рог Стрибога.»; frames `qw_119_quests`, `qw_119_expanded` |
| C4 | 124 | `settext`/`gettext` the tutorial text with CRLF breaks (the «Сумка и вещи» window text) | our text «…зажмите Shift, чтобы её разделить…», no «клавишу клавиша» | pass 14:37 | the CRLF key (window) and the LF key (tip) both give «Перетаскивая стопку вещей, зажмите Shift, чтобы её разделить…» (`callon … UnityEngine.UI.Text set_text`, then `gettext`) |
| C5 | 148 | main menu → «Новая Игра» → «Проклятая сложность» → shot; `dump` of the panel | each curse plate wider than its text with an even margin | pass 14:32 | before: the names ran past the brush (`qw_148_before`); after: all three names inside the brush, centred, even margins; the third plate 576 → 585 wide (`qw_148_after`, dump) |
| C6 | 152 | inventory open → shot of the «?» buttons | no gold rule visible through or under any «?» button | pass 14:39 (fail 14:38 before the fix) | before: the rule shows through both discs, alpha 0.78 (`KUMM/.work/svarog_qw/q_before.webp`); after the opaque disc: the rule stops at both disc edges (`q_after.webp`, frame `qw_152_after`) |
| C7 | 120 class | `give 426` (Spellbook of Death) → hover it in the bag → shot of «Свойства» | the property line in Russian: «Убийство навыком Казнь или Собиратель Душ сбрасывает Перезарядку навыка Собиратель Душ.» | pass 14:46 | after a mod reload (hot deploy): «Убийство навыком Казнь или Собиратель Душ сбрасывает Перезарядку навыка Собиратель Душ.» (frame `qw_120_affix2`); 14:45 first look — English with Russian skill names: the item window's instant translator (`InstantTranslate.cs` ItLoad) caches the dictionaries once per mod load; the new lines need a mod reload |
| C8 | 125 class | `settext`/`gettext` «1.5s», «120m», «(+0h)», «(+3h)» on an active text | «1,5 с» or «1.5 с», «120 м», «(+0 ч)», «(+3 ч)» — a space before the unit | pass 15:03 | «1.5 с», «120 м», «(+0 ч)», «(+3 ч)»; the launch 14:58 was stopped before the cases (lost dictionary lines, report Found) |
| C10 | 151 (saved records) | hub → «События» → the owner's own «Новый персонаж» record of Jana (stored in the save before the fix) → shot | the stored record shows every line from one left edge | pass 15:05 | Jana's record of the owner's frame s36 (764 / 3 / 1): all lines from one edge (`KUMM/.work/svarog_qw/saved_rec.webp`); the review's risk R1 |
| C9 | 126 | `call UIPopUpSpawner ShowTextOnPosition player "5 more hours."` (and 1, 3, 21) → shot; map → `call WorldMap SelectFastTravelLocation <n>` → `gettext` of the warning | «Ещё 5 часов.», «Ещё 1 час.», «Ещё 3 часа.», «Ещё 21 час.»; the sailing warning ends «займёт N час/часа/часов.» | partial 15:03 | popup: «Ещё 5 часов.» and «Ещё 21 час.» above the hero (`KUMM/.work/svarog_qw/popup.webp`; overlapping only because both were called at once); the sailing warning of the map NOT walked |
| R1 | 120 | `settext`/`gettext` the Dragon Ring property line | Russian property, skill name coloured | pass 14:44 | «Фортуна: <color>Кулак Дракона</color> теперь при втором применении наносит двойной урон…» (a probe at 14:43 read English only because the probe text sat in a closed tab: XUnity skips inactive text) |
| R2 | 121 | `settext`/`gettext` «Delete saveFile-0?» | Russian question | pass 14:36 | «Удалить сохранение?» |
| R3 | 122 | `popup "Morana -1"` → shot | «Морана −1» | pass 14:36 | key check instead of a popup: «Morana -1» → «Морана −1», «Perun +2» → «Перун +2» |
| R4 | 123 | `settext`/`gettext` «-2000 G» | «−2000 золота» | pass 14:36 | «-2000 G» → «−2000 золота», «+150 G» → «+150 золота» |
| R5 | 125 | `settext`/`gettext` «38min», «1.5s» variants | a space between number and unit | pass 14:36 | «38min» → «38 мин», «2d:1h:38min» → «2 д 1 ч 38 мин»; seconds not probed |
| R6 | 126 | `gettext` of the loading tip text with «24 hours» | «каждые 24 часа» | pass 14:44 | «Tip 12: Traders will restock their items every 24 hours.» → «Совет 12: Торговцы пополняют товар каждые 24 часа. Заходите почаще!» |

## Neighbours (HOUSE_RULES 39)

| # | Neighbour of | Check | Expected | Status | Observation |
|---|---|---|---|---|---|
| N1 | C2 (`LabeledBox` shared with the inventory purse) | inventory bottom «Золото · Вес» → shot | the purse plates as before, gold value not clipped | pass 14:49 | «Золото 3046 · Вес 63,5/138» as before (frame `qw_154_q1`) |
| N2 | C1 (`Epitaph` prefix) | `call KrinikUIRework.Epitaph DumpPreview "<file>"` | the death-screen preview still builds, no exception in the log | pass 14:43 | `call Epitaph DumpPreview` → «lines 3028 latin 0»; 0 exceptions in the log |
| N3 | C4 (gametips writer) | a loading tip with «\n» (`gettext` of an LF tip key) | still our text | pass 14:37 | the LF tip key gives our text (see C4) |

## Not covered (by risk)

- Every one of the 231 quest steps on its own screen — the census (`KUMM/.work/svarog_qw/quest_desc_census.py`) counts the keys; C3 opens the tab once.
- Resolutions 720p / 1080p / 2K for C2 and C5 — a single 4K frame each; the plates are built by layout groups, scale-free by construction.
