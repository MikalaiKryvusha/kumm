# Full 0.5.0 separate inventory artwork

## Work

[Interview 070](../../interviews/interview_070_komp_shared_icons.md), [plan](../../plans/komp050_icons.md#camera-and-delivery-26-december-1755-minsk), [cases O–Q](../TC_komp050_icon_review.md#separate-appearances). Identify the last record for every item, preserve all fields except the icon slot and verify the actual inventory.

INTENT: the old recipe captures one brightness per hold and shared records keep the same icon. The owner wants distinguishable models in the inventory. The plan requires one 30 s hold per pose and verification of every exposure.

## Contour

26 December 2026 Minsk, Full RU installed 7d4048754698 on the primary Windows account. Hidden desktop under the coordinator lock. Extra images on test copies are temporary choices for exercising the mechanism. They are not approvals. The private gallery and original approval files remain live and unchanged by the tests.

## Runs

- 2026-12-26 17:55, verified 850 files and eight Performance Fix variants. `python -B -X utf8 testcases/tools/komp_shared_icons.py .work/trial047/t18 .work/coord11/split8` reproduced the previous analysis of 8,374 records. The 847 proposed changes are not a release manifest. 108 cases require investigation, 39 need material checks, 162 were proposed for photography, 21 existing pictures support 87 changes.
- 17:56, `python -B -X utf8 testcases/tools/komp_review050/shot_receipt.py` failed the original single-colour result. The revised writer passed the three-exposure case, middle-colour mutation, two poses, missing file, malformed lists, interrupted publication and retry. The old single-exposure contract remained green.
- 17:57–18:17, `komp_sliders8.py open kumm-coordinator11 art19`, wait 32 seconds, `komp_items_shoot.py .work/sliders8/runs/art19 .work/coord11/shoot19.json` through the hidden join. Seventeen of 18 shots succeeded. Examined every crop using the production review tool and the browser. At 18:12 `route_live.py .work/sliders8/runs/art19 material` compared both actual nuggets after a 32 s hold. Repeated with shoot19b.json. Only two new shots were needed, darker beef and the verified iron material. Both passed.
- 18:04–18:16, `python -B -X utf8 testcases/tools/komp_distinct_art.py .work/trial047/t18 .work/coord11/split8 .work/coord11/inputs19 .work/trial047/t19` built the 87-route reuse subset. The next isolated trial t20 took an incomplete set of 17 additional textures and 240 routes from the two shoot previews. Both were built twice. `check19.py` and `check20.py` compared every winner in four Full variants and all Fixed profiles. No non-art differences. `test_komp_shared_icons.py` passed nine and `test_komp_distinct_art.py` passed three tests.
- 18:15, `route_live.py .work/sliders8/runs/art19 control` recorded the old common paths, 25 copies/s. Quit accepted at 18:15:55. The 90 s monitor expired. Actual exit at 18:17:48 was 0. Verified all 64 restored files and 850 installed entries before the next operation.
- 18:17, `node tools/icon_review.mjs --port 50981 --html .work/coord11/round8_ready.html --out interviews/decisions/KrinikOblivionIcons_8.json --no-open --tailnet`. Original site and other ports preserved. Verified 54 images across 18 cards, the actual title of iron ore, detail opening, closing and width 390 over private HTTPS.

## Checks

- At 18:18–18:22 `komp_distinct_art.py` took t18, split8, inputs21 and t21 with two explicit pilot catalogues, round7.html and round8_ready.html. Four variants each changed 430 links to 21 existing and 26 new pictures. Verified unchanged neighbouring fields and Fixed via check21.py. Unpacked all 26 additions and compared their actual texture data with the selected source. No vote was written.
- At 18:23–18:33 switched t18 to local pilot 1fd9a13536aa via `komp_switch.ps1`. Backed up Plugins.txt, verified 854 installed files. In art21b after 32 seconds, `route_live.py .work/sliders8/runs/art21b trial` and `verify_live.py inputs21 art21b` confirmed separate textures for the three meats, iron and silver, the cups and glass, the two pitchers, the two bones, both limbs, and four sample scrolls. Wedding Gift and the silver vase kept the same path. Both Lumen variables were 1. This was an isolated display trial. The approved subset below supersedes it.
- 18:34–18:39. The first call repeated the run directory and failed before accessing the remote. `changes9.py art21b` used three distinct viewpoints per object at three exposures each. Observed the sky lower hemisphere at 15 during shooting and the exact 0.180 values again afterwards. Six complete warm pairs, zero refusals. `choices9.py 101 201` selected one exposure per pose for the new page. This selects what to show, not an accepted view. Exit 0, restored 64, verified 854. Private review 50982 uses `tools/icon_review.mjs --port 50982 --html .work/coord11/round9.html --out interviews/decisions/KrinikOblivionIcons_9.json --no-open --tailnet`. Verified six decoded images, correct comments and the enlarged view at 390 px.
- 18:34–18:42. `python -B -X utf8 testcases/tools/komp_distinct_art.py .work/trial047/t18 .work/coord11/split8 .work/coord11/inputs22 .work/trial047/t22 --baseline .work/coord11/current22.json --partial --review .work/coord11/round8_ready.html interviews/decisions/KrinikOblivionIcons_8.json`. All 16 selected WebP files match the owner's letters byte for byte. Of 87 reused references, MiddleClassPewterCup02 has an unapproved original source 522 and is excluded. Thus 329 new plus 86 existing routes. No write to the owner files. `check22.py` confirmed 415 references per Full profile, zero unplanned changes. Standalone trial and `build.py .work/trial047/t18 <game> .work/coord11/composer22 --base 7d4048754698 --only item_art --keep-release` returned identical catalogues 935e9cd235f6. This is the new layer over t18. No clean full release build or foreground cost measurement is implied.

Hygiene: nine earlier planning cases, three new route cases and the camera suite passed. Last-winner checks on both languages and both voice options. Fixed profiles and payload entries unchanged.

Functional run: the camera held the same pose for all three exposures and took two complete sets. The first meat shot logged 30.108 s and three checked pairs. Unchanged positions were skipped on retry. The t18 inventory used the venison icon for all three meats and silver for both ores.

## Found

- At 18:24–18:27 the guarded launcher check ran before Play appeared. The first list included Guide and Feedback. A later enumeration of the same launcher PID 44896 showed Play. The failed start restored 64 files without launching the game. Closed only that test launcher. Retried with a fresh overlay, looking again only on helper exit 3. The next launch acknowledged Play after 1,040 ms of the button phase. This successful run did not itself require a second attempt.
- At 18:28, compared all three review endpoints with the private documents. Round 8 has 16 accepted choices. Metal urn and pewter bowl both carry the same rejection in writing. The second button had an empty value. Round 7 had no votes. Do not copy pilot selections into the release.

- The asset index named MIC_ironnugget. Live BP_DL9Gem0IronNugget_C had one material override named MIC_ironnugget_0. BP_Gem0SilverNugget_C used MIC_silvernugget_0. The evidence covers these actors only. Do not append a suffix by default.
- A delayed successful exit can outlive the fixed deadline of the outer monitor. Wait for the independent save guard to finish, check the code and compare all files.

## Installed result and soft-light comparison

- At 18:42–18:50 installed Full RU SynthVoiceRu 935e9cd235f6 through the launcher transaction following a dry run. The pilot differed in the ESP, ucas and utoc only. Three files backed up, 854 verified. In art22 after 32 seconds, `route_live.py .work/sliders8/runs/art22 chosen` and `verify_live.py inputs22 art22` observed all 16 approved paths across food, silver, tableware, scrolls and cheeses. The original metal urn and pewter bowl paths still resolved. Reviewed extracts from all nine inventory recordings across art19, art21b and art22. The last four recorded 29–30 copies/s. Both Lumen variables were 1. Returned the window to 3840 × 2160. Normal exit, 64 files restored, all 854 installed digests matched, lock released.
- At 18:45 the owner rejected the second round for both metalware items. Matched the exact approved pictures 520 and 514 to their warmed camera settings in ch_ware.json and ware.sh. `changes10.py art22` set the sky to 15, used yaw 64, pitch 22, zoom 1, the original lamps and exposure -5.4. Measured each control and both new items in two passes after 30.104–30.347 s. Verified sky restoration. `soft10.py` selected that exact exposure. The original left images match the approved source files byte for byte. Re-encoding both right pictures produced identical WebP bytes. All visible pixels and the alpha channel match the pre-encoding render. Fully transparent RGB values may change. The new bowl measured 0.612 versus 0.492 for the reference on the same camera. Its mesh, depth and material differ.
- Serve private 50983 with `node tools/icon_review.mjs --port 50983 --html .work/coord11/round10.html --out interviews/decisions/KrinikOblivionIcons_10.json --no-open --tailnet`. At 18:50 verified all four images, captions, detail view and phone layout via HTTPS. At 18:52 on isolated server 51120 accepted the first and declined the second, reloaded and confirmed only the new urn image was eligible. No trial votes on live data.
- Guards. Tested original missing letter and mismatched title, both previously accepted on damaged copies. The new reader refuses both and never selects a preview implicitly. A single-reference comparison takes the right image only. Six tests passed in normal and optimized Python. Rechecked the actual 16 answers byte for byte. `powershell.exe -NoProfile -File testcases/tools/test_komp_play_wait.ps1` confirmed one click on immediate and delayed availability and refusal on helper error, process loss and deadline. Actual first launcher poll succeeded in art21b and art22. No delayed live retry was observed after the change.

## Traces

.work/coord11/ contains the inputs, reports, page snapshots and route harness. .work/sliders8/runs/art19 contains the receipts, guarded saves, food.mp4 and food.webp. The live decisions are kept out of Git.

## Verdict

Partial. Selected subset verified in Full RU. Pending owner choices, unresolved shared paths, multilingual gameplay, foreground measurements and release approval remain open. No publication.
