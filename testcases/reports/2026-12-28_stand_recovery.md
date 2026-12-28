# KOMP development stand · 28 December 2026

[Case 324](../../bugs/324_komp_stand_restore.md). Scope is the local test stand. No pack payload change.

## Installation recovery

Run `python -B -I -X utf8 testcases/tools/test_komp_stand_recovery.py` from KUMM. The original code failed all three initial groups. A first change fixed staging collisions but failed the added double-failure test. All four final groups passed. The fixture redirects installation and receipt paths to temporary files, exercises the actual restore function and simulates a closed game. It checks interruption on both sides of replacement, protection of foreign staging data, unrelated files restored after a second failure, rejection of a mixed tree and a successful retry.

Using test_restore.py and switches.py under .work/coord30/vault30 with CANDIDATE set to the integrated testcases/tools/komp_restore.py, six groups passed. The separate real payload run covered every added, removed or changed path in the Full RU SynthVoiceRu projection. The d8 → f17 → d8 counts were 99 → 65 → 99. Verified the resulting files and receipt in both directions. The game installation was never a target of this test.

Injected a receipt failure and a second failure during rollback, varying direction, payload or receipt and before or after each replacement. All 16 cases reported failure. Unrelated paths recovered in every case. Six cases still needed direct backup recovery of the affected file or receipt. After reconstructing and hashing the original replica, all 16 retries succeeded. A double fault does not guarantee a usable installation. Do not retry on a mixed tree.

## Entry after loading

The integrated komp_enter.py matched the candidate of .work/coord30/magic30/test_entry.py. Replayed four groups against its actual code, including the Lua body with stand-in objects. Explicit loading then ready succeeded. A lost response, blocked channel, invalid answer, changed session, interrupted process and ambiguous controller all stopped the check. The Full fixture did not issue a Fixed probe. No new Fixed game boot or performance claim.
