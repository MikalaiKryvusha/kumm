# KOMP developer module stopped during the creature modifier trial

> ✅ **DONE, a crash of a trial library, no player had it, the way was given up.** The section at the end says how it was verified, the status lines below are history.

Open developer-only defect, high test priority. 15 December 16:08 Minsk. Full RU ac7dd6c7c5c5 on a temporary KOMP Test save with the isolated [spawn211 helper](../.work/komp112/spawn211/binding.cpp). No copy of this module is part of the installed pack or normal developer remote.

## Reproduction and evidence

Before the crash the two selected references and the plain control returned levels 9, 37 and 1 via the read-only registry probe. All still had 20 HP. The first request to execute the experimental modifier on the first wolf reached the game thread at 16:08:13.681867. Process 33700 exited with code 3. [Runtime](../.work/komp112/spawn211/runtime.log) and [client](../.work/komp_remote/6b213b8474b8d388.jsonl) match ID 3a13f596600c4b8c9eadce3d25b57840. The remote recorded started and no reply. No retry or cleanup command was dispatched.

CrashContext UECC-Windows-2F47727844A2C472A8E435A05C83C198_0000 reports a null write in the executable with binding+14c6 on the stack. The triggering path is the experimental native modifier request, the exact internal cause is unresolved. The helper called a virtual method under an unverified assumption about a script modifier on a creature from this callback. Do not retry this call or ship this helper. Keep per-instance level lookup independent of AV modification, prefer engine actions with known semantics. Use a fresh test fixture for a different implementation.

## Recovery

Closed the verified crash-reporter PID 27404. Restored test files, checked all 58 original files, all 772 installation paths, and both installed remote scripts against source. The failed channel lock belongs to the ended PID and is preserved for diagnosis. No user save was loaded by the fixture. The failed run does not establish a defect in the packaged game.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:19 +03:00)

- What was done: the helper spawn211 was never shipped and nothing calls it. The generator writes the numbers before the creature is made, [the contract](../../OblivionRemastered/plans/134_birth_contract.md).
- Where: a crash of a trial library, no player had it, the way was given up.
- How verified: searched for the helper in the tools of both repositories on 24 December, no place left.
