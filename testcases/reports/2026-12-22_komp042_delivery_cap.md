# KOMP 0.4.2 · delivery, player materials and frame limit

**Created:** 22 December 2026 20:37 Minsk · **Parent:** [delivery cases](../../../OblivionRemastered/plans/172_DONE_epic169_3_delivery.md) · [options](../TC_komp042_options.md) · [open issue](../../bugs/263_DONE_komp_hideui_delete.md)

## 1. Work

Rehearse the cumulative update and test the revised 30–240 FPS track with infinity at the right. Keep the two candidates distinct. Nothing published.

## 2. Contour

Windows, loopback HTTP, published Launcher 0.5.1 (a31d05129d64, local Defender, public download matched). Actual 0.4.0 and 0.4.1 catalogues, copied game files and disposable directories. Game cases used the installed launcher via Play. REAL WORLD: owner's Full RU d88877e75c2e, saves and settings under a guard, paired 240 overlay, Steam build 1.512.105.0. No external update offer was made.

## 3. Runs

- 19:53–19:54 Minsk · `python -B testcases/tools/komp042_base.py ../OblivionRemastered/releases/0.4.0-rc1/release_v0.4.0` verified 95 assets. `komp042_stage.py <pack> <new directory> <notes>` twice on full12 (cd5a8feb0185) and again with revised notes. Digest d4ced23aa696e918.
- 19:54–20:23 · `bash .work/ft_042_delivery/queue.sh` (c12), `komp040_transfer.py --candidate <delivery> --cumulative <patch> --launcher <exe> --notes <source> --work <short path> --edition <choice> --language <choice>`. Updates add `--from 0.4.0` or `--from 0.4.1`. For cold runs add `--clean-voice original` or `--clean-voice SynthVoiceRu`. Alternatives: `--fault base` on clean Fixed EN, `--fault largest` on clean Full EN, `--fault damaged` on Full EN from 0.4.1 and `--cycle` on Fixed EN. `komp042_legacy.py .work/ft_042_delivery/c12/patch.notes.md` checked tagged readers. 20:14:29 EN and 20:14:49 RU · `--from 0.4.1 --window en` and `--window ru` on Fixed EN.
- 20:23–20:26 · `tools/pack042/build.py <full05 pack> <game> _work/full13` with private bc0d325 and public 958f6c3. 20:28 · stage twice as c13 and c13b. The release requires patch.notes.md with the series marker.
- 20:26:48 EN and 20:30:40 RU · `komp_run.ps1 -Name cap_en -Overlay .work/komp042/_work/overlay_en_240 -LegacyCap240`, then cap_ru using the first run's saved settings with only culture changed to Russian and the matching 240 INI value. `komp_enter.py <run folder> <language>`, 32 s after load. `testcases/tools/komp-options/gcases.py <run> cap240`, then `own` in RU. 20:36 · `komp_restore.py <dev pack> <dev13_before/installation.json> <back13>` and `check_installed.ps1 <back13/installation.json>`.

## 4. Checks

Hygiene: 16 candidate, 12 font, 15 option and 9 version checks passed. Range check failed at 200 before the change. Lua replay visited all 36 old and 44 new positions in both directions. 14 broken level handlers caught.

Functional run: full12 passed D1–D10 on the local stand. Full13 passed the game cases below. Delivery for full13 has only been staged.

| Case | Observation |
|---|---|
| D1 and D2 | Both Fixed variants fetched 656,117 metadata bytes only. Full EN/RU content was 5,457,759 / 5,462,920 bytes from 0.4.0 and 948,575 / 953,736 from 0.4.1. Full inspection and 608 / 637 distinct catalogue and payload digests passed. |
| D3 and D8 | Eight clean installs verified 45/50/56/61 Fixed and 649/654/675/680 Full files. Offline replay and removal restored seven originals and kept the save sentinel. Voice change and reversal also passed. |
| D4–D7 | Largest cold archive resumed at byte 23,112,795. Full updates resumed at 2,254,592 and 446,931. Damaged archive raised a revised offer. Declining left the receipt and old hashes intact. Retry passed. Missing base asset produced refusal and successful retry. Independent Quickbar entry and three foreign files survived. |
| D9 and D10 | Tagged 0.4.0 and 0.4.1 parsers skipped the patch in either order. The old marker exposed it. Published 0.5.0 installed Fixed EN. Actual 0.5.1 UI in both languages offered 0.4.2, logged the correct release fragment in dry mode, then updated to Play on a private desktop. Observed frame sequence and confirmation, no live publication link yet. |
| G15 and G16 | d639dc1650d1, Graphics build 10. Both runs showed 240, 235, 205, Reset → 240, ∞ → 240, 30, ∞ and 240. The option and t.MaxFPS both returned zero only at ∞. EN saved 240. RU read back 240 at startup. G11 in RU retained grass 1.15 and Nanite 1.3 across two visits and back in the world. |
| Restoration | Both exited 0 with 64 protected files verified per run. All 678 development files matched, all 680 former entries checked. Lock released. |
| Materials | Prior release headers inspected. Preview language links, media, PDF internal destinations, 124 catalogue entries and 13 build rows checked. 35 pages. Drafts await owner proofreading. The Delete claim is blocked by issue 263. |

## 5. Found

- The old stand skipped interruption below 1 MB. Select the largest missing unit. Deduct completed units as well as partial bytes from the second offer. A single corrupt response triggers another confirmation, so test both refusal and retry.
- The long scratch path failed before the two Full installs with Russian voices. Both passed in .work/d42. Keep the shorter-path troubleshooting note. This was a reflected .NET host, not a confirmed UI failure.
- [HideUI](../../bugs/263_DONE_komp_hideui_delete.md) failed twice. No gallery accepted. No gamepad, full performance rerun or independent review in this session.

## 6. Traces

`.work/ft_042_delivery` holds 0.4.0_*, 0.4.1_fixed*, final_en/ru/damage, missing, switch, en_f, ru_f, en_full, ru_full, en_f_s, ru_f_s, short_en_full_s, short_ru_full_s, old050, ui_en/ru, en240, ru240case and own10 logs. UI frame videos under ui_*/transfer-fixed-en-from041/update's parent. Game evidence in `.work/komp042/_work/runs/cap_en` and `cap_ru`.

## 7. Verdict

Partial. Full13 patch 8accdc3be089c88f, 23 files, 61,905,691 bytes, 93 reused units. This is a checkpoint before the required HideUI repair. No publication or final acceptance.
