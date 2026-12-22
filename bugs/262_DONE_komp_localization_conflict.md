# Bug 262 · Launcher stops at a pre-existing localization file

**Status:** FIXED in [0.5.1](../testcases/reports/2026-12-22_launcher051.md), closed as completed · [KOMP issue 3](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/3) · 22 December 2026
**Severity:** S2 · installation blocked
**Source:** Two player comments relayed by the owner. Player builds and logs unknown.
**Goal:** Let players identify the conflict and retry without losing existing files.

## Symptom and plan

- [x] Separate the repeated AllOriginalVoices.esp refusal from the Russian text report. The latter has no exact filename or error. Shared cause unconfirmed.
- [x] Check the published planner against an existing voice file, read-only attributes, denied sharing and retry. Publish one issue and read it back.
- [ ] If the issue recurs, collect versions, profile, language pair, prior mods, exact message and private feedback logs. Split the text report if the mechanism differs.
- [ ] Verify the complete install, retry and removal flow on disposable copies with and without a prior receipt. Report any access error separately.

## Forensics and reproduction

Windows PowerShell, published launcher 0.5.0 ([binary identity](../testcases/reports/2026-12-21_launcher050_Defender.txt)), local 0.4.1 catalog and payload, 22 December. Invoked KompPlanner.Empty.Compare by reflection on a temporary root, prior and audit null, inspected false. Used the catalog path and SHA-256 of all-original-voices, original null. The plugin matched 4a7072ad7ab94c3732fca915759f6a506f624010f5ed0dac93a01110397b8311.

| Input | Expected from source | Observed |
|---|---|---|
| Absent | write | write |
| Same ESP or different bytes, no receipt entry | conflict | i.c.foreign in both |
| Different bytes, folder then file read-only | conflict | i.c.foreign in both |
| Control with matching stock hash, read-only file | replace plan | replace plan |
| Exclusive lock | read fails | IOException |
| Move aside, retry with folder read-only | write | write, backup retained |

The final retry used a true null original. An earlier probe assigned PowerShell null to a string field as an empty string and was discarded. No installation or Defender block simulated. No changes to the installed game.

## Cause and acceptance

Owner hypothesis, 22 December 2026 · the game copy may already have included localization when the player obtained it. Ask whether it came preinstalled or was added later. The conflict does not establish provenance.

[Compare](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/blob/launcher-v0.5.0/KrinikOblivionLauncher/KrinikOblivionInstall.cs#L670-L700) compares unmanaged files to the expected original. A standalone translation or leftover files could trigger this rule. The players' actual files remain unknown.

## 22 December 2026 · implementation plan

[OWNER] 10:35 Minsk · «Ну если уже есть нужный файл который побайтно совпадает, то это должен лаунчер считать что он его поставил. А еще лучше - принудительно пепезаписывать поставляемым»

INTENT: Compare rejects an unmanaged copy identical to the selected payload. Force a verified replacement, register it as installed and restore pre-install bytes on removal per [plan 68](../plans/68_epic65_komp_first_delivery.md). Keep rejecting other unmanaged content and edits to tracked files. No publication.

- [x] Reproduce with the real 0.4.1 catalog. Cover the voice plugin and another path, ordinary original, differing byte, missing or changed backup, interrupted write, retry, verification, profile switch and removal.
- [x] Use the existing locked transaction, verified staging and undo. Keep the catalog original distinct from the actual pre-install hash. Never relax the stock hash check on unrelated files.
- [x] Check the receipt after restart, compare files after removal, run adjacent launcher cases and record timings.

Cost review: installation or switch only, no game thread, no polling. Reuse the current digest and catalog digest for each new path. Budget one additional backup of each matching path at most, no extra payload transfer. Carry its digest across updates. Include backup space in planning. Measure observed bytes and elapsed time in the fixture.

[OWNER] 10:44 Minsk · «Мы должны по именам файлам поставить наши файлы из поставки игроку»

INTENT amendment superseding the content restriction above. Install the selected payload by exact relative path even when existing bytes differ. Keep the observed hash in the plan key and the receipt, recheck it during staging and commit, restore it on removal. Fail closed on unavailable backups, file changes during the operation and directory collisions. Leave unrelated names and same basenames elsewhere alone.

## ✅ STATUS: DONE (22 December 2026 11:37 Minsk)

[OWNER] 11:37 · «закрывай». GitHub issue 3 closed as completed after launcher 0.5.1 publication. State and reason read back at 08:37 UTC. No claim of confirmation on a player PC.

Hygiene: repeated build and downloaded executable digests matched. Local Defender scan exited 0.

Functional run: real Fixed RU text and speech transactions, differing translation and identical ESP, rollback and uninstall. Verified previous file hashes. Published 0.5.0 updated from the public asset through the native button and reached Play.