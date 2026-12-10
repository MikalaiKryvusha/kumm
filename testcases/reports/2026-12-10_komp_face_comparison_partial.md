# Test run report — KOMP face comparison setup

## Work

Record the observed partial work for [the full in-game comparison](../TC_oblivion_face_mod_comparison.md).

## Contour

REAL WORLD: accumulated — existing partial Oblivion build and installed player settings. Data and machine — the owner's main Windows account and normal OBSE launcher, after closing the temporary comparison account. Path — the game's title screen and New Game character creator.

## Runs

| # | Moment | Command | Result |
|---|---|---|---|
| 1 | 2026-12-10 17:49 +03:00 | `robocopy.exe <working source> C:\KUMM_face_stand_20261210 /E /J /R:1 /W:1 /XJ` with the recorded exclusions | Temporary copy, about 119 GiB. Launched under a temporary account, which started shader preloading and eventually produced a crash report. |
| 2 | 2026-12-10 17:57 +03:00 | `Remove-CimInstance -InputObject $targetProfile` and `Remove-LocalUser -SID $faceAccount.SID` after checking the exact temporary reporter and profile | Closed Crash Reporter 30956, archived the exception summary and removed the temporary account and profile at the owner's instruction. |
| 3 | 2026-12-10 18:00 +03:00 | `.work/komp_catalog/face_variant.ps1 control` and `.work/komp_catalog/face_window.ps1 Launch` | Existing build started through OBSE. Reached main menu and character creator at 3840 × 2160. The empty comparison directory had zero files. |
| 4 | 2026-12-10 18:05 +03:00 | `.work/komp_catalog/face_window.ps1 Capture -Shot control_imperial_1_old` | One real calibration image. The age selection reached an older setting, and the exact endpoint remains to verify. |
| 5 | 2026-12-10 18:07 +03:00 | `.work/komp_catalog/face_window.ps1 Stop` and `node D:/work/ai_sandbox/_tools/machine-lock.mjs release --who kumm` | Game exited, machine lock released. |

## Checks

Hygiene: 7-Zip validated all three archives. `retoc list --hash --path` found 30 Young, 13 Smooth and 4 Realistic asset paths. The selected `.utoc` inventories of the installed pack had zero path matches with those candidate sets. The face HTML renderer passed wide and narrow viewport and full-image interaction checks using isolated fixtures.

Functional run: the existing modded game returned to the native creator in the main profile. The agent read the race, body, age slider and portrait layout in native captures. No complete gameplay comparison of the four variants was run. The context hook refused the batch `Matrix` call and required closure.

After the game exited, nine pre-existing entries under `SaveGames` were compared by hash. Eight matched and `saves_meta.sav` changed. No pre-existing character-save file changed.

### Pairwise archive check

`retoc list --hash --path` and `retoc info` on the pinned inputs in `face_inputs/` confirmed the following. The counts group each `.uasset` with its corresponding `.ubulk`. `repak list` returned no entries in the three companion `.pak` files.

| Pair | Shared texture packages | Evidence |
|---|---:|---|
| Young 1.4 and Smooth 1.0 | 11 | Female head textures for Bretons, Dunmer, Altmer, Imperials, Nords and Bosmer. All 22 shared chunks (11 exports and 11 bulk payloads) have different hashes. |
| Realistic 1.0 and Smooth 1.0 | 0 | Both use IoStore container ID `2fe6543b64771299`. The shared container-header chunk ID has different hashes. The authors recommend the pairing. Joint mounting remains an in-game check. |
| Realistic 1.0 and Young 1.4 | 0 | The inputs have no shared chunk IDs. |

Young has 30 head texture packages, split 15 female and 15 male, including Orcs and Redguards. Its Nexus page describes the young face variants and excludes Argonians and Khajiit. Smooth has 12 female head textures and one shared male face micronormal. Realistic has cheek and forehead detail normals plus two detail normal packages named for Mehrunes Dagon's chest and leg. The Nexus description also advertises broader skin coverage. These are archive observations for the pinned files. The face comparison will measure the rendered effect across races and ages.

## Found

- The temporary Windows profile caused a fresh shader preloading run. Its game instance produced `EXCEPTION_STACK_OVERFLOW` at 17:57. Cause unconfirmed. The profile was then removed by owner instruction and the existing game was used successfully under the main profile.
- Starting a new game played a long introductory film. The owner requested a quick scene and method harness, starting with the editor route.
- Automatic approval review rejected recursive cleanup of the temporary comparison copy. It remains at `C:\KUMM_face_stand_20261210`.

## Traces

| Input | Nexus and version | SHA-256 |
|---|---|---|
| Realistic | 1284, 1.0, retained exact archive | `526104298829a4ff930a2e87d51f05347bfb5307bde201b650aa8a594dd9295f` |
| Young | 445/3230, 1.4 | `c1a9ca583167d1ad97c26f82a9d883d5fbb69393eba7c6c0493158bc524f6f37` |
| Smooth | 2522/7974, 1.0 | `08deacbea60ebe5e94e7a24070d44d85923e4520b6f7e8c272927f73f1bd6372` |

Local trace files are under `.work/komp_catalog/`: `face_inputs/`, `face_frames/`, `face_copy.log`, `temporary_profile_crash.json`, `face_window.ps1`, `face_variant.ps1`, and `face_review_build.py`.

## Verdict

Partial. Native creator, capture and control setup observed. The batch capture, the three mod arms, exact age endpoints and the real HTML require another run.
