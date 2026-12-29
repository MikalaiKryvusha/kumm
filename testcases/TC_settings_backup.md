# Retained settings before KOMP testing

Created 29 December 2026. Parent [stand rule](../HOUSE_RULES.md#retained-settings-backups).

Maintain two independent, readable settings archives in the ignored owner settings folder. A failed operation must not invalidate both. The operator checks that the current settings match before changing anything and after normal recovery.

- [x] Create on the installed idle Full build under the machine lease. Check the game and mod configuration, nested files, settings save, extra preferences and recorded absences. Compare both archives to live bytes and recover into a fresh private staging directory without changing the game.
- [x] Exercise unchanged retry, changed user setting, interrupted second write, corrupt archive, substituted file, missing required input, unknown existing backup, active or pending run and wrong owner. Preserve the last known good archive. Refuse extraction over an existing directory.
- [x] Verify refusal before the first stand mutation with no current backup. Recheck the retained settings on the restored installation. Do not copy character saves, the user's account or credentials into source control.

[Execution and limitations](reports/2026-12-29_coord39.md).
