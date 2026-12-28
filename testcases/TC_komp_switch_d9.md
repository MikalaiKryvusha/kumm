# Catalogue switch on the private 0.6.0 trial

Created 28 December 2026. Parent [stand restoration](../bugs/324_komp_stand_restore.md) and [player storage](../bugs/316_komp_basement_chests_empty_themselves.md). Status partial. Follow the isolated installer example in komp110_settings.py. Preserve user data and require the expected profile before a transfer.

| Case | Action and result |
|---|---|
| S1 | Install Fixed EN original from d8 in a fresh disposable root. Read all 53 files and both receipts. Use only a copied offline runtime. |
| S2 | Update to d9 at the same release number. Require the exact new catalogue hash and PDF, 53 files and no change to unrelated data. |
| S3 | Switch between Fixed and Full at d9. Check actual files, both launch instructions, the two settlements only in Full, no stale installed files, and retained player settings. |
| S4 | Interrupt the switch after one change while the journal is pending. Require exact recovery of the previous profile and a successful fresh retry. |
| S5 | Start on the 0.5.0 Full base. Move to d9 and validate the edition, launch and quest furniture. Repeat with RU if space permits. |
| S6 | On a fresh disposable root only, use d9 and the separate interview 075 trial in Full RU SynthVoiceRu. Check one DLL delta, all 895 files and both receipts at each transition. Interrupt before commit finishes, verify rollback, retry, repeat and return to d9. Require a working same-volume link and disk headroom before starting. Never use these sample receipts on the installed game. |
| S6 | Reject the wrong prior catalogue and a stale receipt mirror before any inventory action. Preserve scripts and settings when the switch is refused. |

No live game, real launcher state directory or real saves. The local stand exercises the production installer sources and the original-voice catalogues. Voice archives require a separate disk budget. The helper owns independent compensation checks.
