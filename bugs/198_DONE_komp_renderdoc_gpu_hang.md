# KOMP · зависание GPU при попытке захватить кадр RenderDoc

> ✅ **DONE, a hang of a tool, no player had it, the tool was replaced.** The section at the end says how it was verified, the status lines below are history.

19 декабря 2026, 13:40:42, Full RU 0.4.0-rc1, LTSharpe 2.0.2. Диагностический запуск через RenderDoc 1.47 и OBSE64, PID 31100. На Румаре пульт получил дерево, включил CustomDepth с метками 231 и 232 на модели первого лица и луке. DLSS отключён в этом запуске. После TriggerCapture(1) в 13:40:34 процесс завершился с кодом 3. Окно отчёта о падении закрыто, PID 7340.

Журналы .work/komp112/ssr19/runtime.log, capture-failure.log и trigger.out. UE4SS завершил команду до запроса захвата. RenderDoc и LTSharpe записали DXGI_ERROR_DEVICE_HUNG, GPU timeout. У системы было свободно 0,80 ГБ RAM и 1,12 ГБ лимита фиксации, у GPU занято 8,34 из 14,87 ГБ. Причина тайм-аута внутри драйвера не определена. Захвата RDC нет. Связь со штатной работой сборки не установлена.

Восстановлены и сверены 58 файлов. Изменённые игрой Save_Settings.sav и Engine.ini сохранены отдельно. Не повторять тот же полный захват. Сначала проверить скомпилированные ресурсы статически и провести контроль без захватчика. Перед следующим исследованием GPU оценить уменьшенную сцену или сбор метаданных выбранного прохода без копирования ресурсов всего кадра.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:19 +03:00)

- What was done: frames are captured by KrinikOblivionDevTools and no longer by RenderDoc.
- Where: a hang of a tool, no player had it, the tool was replaced.
- How verified: [its run](../testcases/reports/2026-12-22_devtools265.md) and the captures of the water since then.
