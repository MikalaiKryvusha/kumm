# Вылет при служебном переносе из дома к наружной лестнице на набережной

> ✅ **DONE, a crash of the stand, no player had it, the command is gone.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔴 OPEN · до следующего теста исключена аварийная команда
**Severity:** S2 · прерван тест шестого подвала
**Сборка:** Full RU 0.4.0 a14692e4617e, Oblivion Remastered 1.512.105.0, UE4SS 4.0.0 30afe5ff
**Окружение:** Windows 11, 15 декабря 2026 года, 11:41:47 по Минску, отдельный герой KOMP Test
**Улики:** [журнал пульта](../.work/komp112/cellars193/weather.log), [игра](../.work/komp112/cellars193/KrinikOblivionSession.log), [сбой](../.work/komp112/cellars193/OblivionPerfFix-crash.txt), локальный отчёт UECC-Windows-7D8C6EA6444B534820162CB64CC6E252_0000
**Fix scheduled:** при проверке пути игрока в [плане домов](../../OblivionRemastered/plans/112_settlements.md). Не повторять аварийный перенос.

## Описание

Во время работы пульта процесс остановился при переходе из интерьера во внешний мир. Использование самой лестницы ещё не начиналось. Наличие проблемы при обычной игре не установлено.

## Шаги воспроизведения

Фактическая последовательность из журнала. По правилу 46c повторный запуск аварийного сценария исключён.

1. Загрузить отдельного тестового героя через «Играть» и «Продолжить».
2. Пройти через люк в подвал дома в Чейдинхоле.
3. Подняться обратно по деревянной лестнице.
4. На стенде в 11:41:47 пульт выполнил служебный перенос к наружному объекту 680016BC.

## Ожидаемый результат

Герой оказывается в Тамриэле, управление возвращается после загрузки. Проверка перехода по лестнице выполняется отдельно.

## Фактический результат

В 11:41:39 завершился подъём в Чейдинхоле. В 11:41:47 журнал пульта записал `houses wharf OK wharf`. В кадре 40080 за сообщением о выходе из интерьера через 12 мс последовало исключение записи 0xC0000005 на OblivionThread, exe+0x45907A8. Код завершения 3. В логе PerfFix указан проход через его обработчик. Причина не установлена. Выхода в мир и взаимодействия с лестницей в этом прогоне нет.

## Дальнейшая проверка

Сохранить журналы и больше не использовать прямой перенос к этой наружной ссылке. На свежей копии проверить обычную дверь из дома и доступ с набережной. Если переход работает, оставить отдельной проблемой тестового пульта до установления причины. Новые испытания запускать с собственной копией данных. Пять автосохранений тестового героя убраны из SaveGames. Сверены все 58 исходных файлов и 772 файла сборки.

## 15 December 11:48 Minsk · ordinary door passed

With a new guard and fresh start on the same installed catalogue, entered the interior side and checked the ordinary route. The door refused entry without the house key. After receiving the key the hero used the door, reached the exterior, and returned by activating the exterior ladder. Exit 0. [Recorded walk](../testcases/reports/2026-12-15_komp040_cellars193.md). The fault on the developer transfer remains unexplained. Do not retry that direct exterior move.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:19 +03:00)

- What was done: the transfer straight to the outer ladder is out of the remote. Between two travels it waits 45 seconds since 15 December, this one came after eight.
- Where: a crash of the stand, no player had it, the command is gone.
- How verified: the way of a player passed on 15 December at 11:48 above: the key, the door, the ladder and back. No tool names the place any more, searched on 24 December.
