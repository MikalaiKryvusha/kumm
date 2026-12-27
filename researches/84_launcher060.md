# Launcher 0.6.0 · pack instructions

> 24 December 2026 Minsk · [Epic 84](../plans/84_EPIC_launcher060.md) · [KOMP distribution](../games/OblivionRemastered/PACK_DISTRIBUTION.md) · [Goal](../GOAL.md)

[OWNER] 24 December 2026 23:21 Minsk
> и научите его уже универсально и конфиги поставлять, и флаги, все - что может понадобиться, и чтобы для этого не новый лаунчер был нужен, а поставка сборки, манифест текстовый часто может быть достаточен для действий лаунчера.
>
> Манифест - наше ДНК

From the preceding coordinator's thread, «0,6,0 будет версия лаунчера следующая, раз она так экономит трафик». The measured saving is disk reads, 3.4 to 1.2 copies on the small update fixture. The 35 MB download is outside this change. See [architecture review](../testcases/reports/2026-12-24_komp045_architecture.md), [bug 304](../bugs/304_DONE_komp_ue4ss_fault_at_start.md), [launcher backlog](../plans/launcher057_backlog.md) and EXP-0762.

## Evidence and design

- The [Windows Installer IniFile table](https://learn.microsoft.com/en-us/windows/win32/msi/inifile-table) separates section, key, value and action. Its add/update and create-only modes have different effects on player settings. Keep those separate and transact the receipt with the files.
- [ProcessStartInfo.UseShellExecute](https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.processstartinfo.useshellexecute?view=netframework-4.8.1) supports direct process creation. Keep the executable check, use a restricted array of switches and no shell. No command strings or downloaded scripts.
- The 0.5.6 planner already handles complete INI and TOML artifacts. The old configEdits reader knows two MSPR Quickbar keys. Config edits are mutable player data, unlike artifacts. The change journal and StageSettings already support backup and rollback. Reuse them, reject competing writers and paths outside mod configuration directories.
- Profile.launch already selects the executable. Games.PlayEntry works from a receipt, so save and validate the switches there too. OBSE's minute is a pack choice, see the loader sources recorded in bug 304. A launch flag can be optional for old launchers. A new required config operation must be advertised by pack/cumulative.py and checked by Delta before installation. No silent loss of required edits.
- The signed-off scope is a reusable contract. A new value or mod in this vocabulary is pack data. Adding a new kind of operation still needs compatible launcher code. Publication is a separate owner decision.
