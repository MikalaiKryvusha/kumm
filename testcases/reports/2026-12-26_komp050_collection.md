# Full 0.5.0 collection and preview handover

## Work

The [owner's combined gallery](../../plans/komp050_icons.md#complete-working-collection), [case S](../TC_komp050_icon_review.md), round 10 and the two previews still awaiting a decision in interview 063.

AUTH: user said "Итоговую со всеми иконками сверстаешь?"

INTENT: the earlier gallery covered six rounds. The owner asked for all pictures. Display the latest view of each numbered subject from all ten rounds and keep old shots and the original writers.

## Contour

Private Tailscale Serve on the usual HTTPS port 50974. Windows Chrome in mobile mode with a second isolated set of local writers for changes. The game used Full RU 935e9cd235f6 on 1.512.105.0 with the save guard and hidden desktop.

## Runs

- 2026-12-26 19:01 Minsk. Round 10 confirmed approvals of 1026 and 1027. At 19:07–19:10, from the project root, `python -B -X utf8 testcases/tools/komp_distinct_art.py .work/trial047/t18 .work/coord11/split8 .work/coord11/inputs23 .work/trial047/t23 --baseline .work/coord11/current22.json --partial --review .work/coord11/round8_ready.html interviews/decisions/KrinikOblivionIcons_8.json --review .work/coord11/round10.html interviews/decisions/KrinikOblivionIcons_10.json`. Then `python -B -X utf8 .work/coord11/check23.py`. Both approved single images are in the isolated t23 catalogue cee91c6edfc2. Four Full variants each have 418 overrides, 20 reused and 18 new pictures. No unintended field or Fixed variant changed. No t23 installation or promotion to the private build inputs.
- 19:05–19:15. `komp_sliders8.py open kumm-coordinator11 show11a`, then `show_sprint.py show11a before` through the hidden join. After loading, held 32 s. Verified both ray settings. Travelled to Skingrad, waited 47 s and another 32 s after weather. The third person view was 1. The driver rejected every clip, see findings. Quit with `komp_sliders8.py close kumm-coordinator11 show11a`. Exit 0, restored 64 files, rechecked all 854 installed digests and released the machine lock.
- 19:11–19:17. `node tools/icon_collection.mjs --port 50984 --tailnet`. `node testcases/tools/test_icon_collection.cjs http://127.0.0.1:50984 .work/coord11/collect` then `tailscale serve --bg --https=50974 http://127.0.0.1:50984`. Repeated the browser check through the HTTPS URL. Ran `node testcases/tools/test_collection_writers.cjs` with isolated writers. A second browser run decoded the entire collection and checked settled images after scrolling and filtering.

## Checks

Hygiene: source vote comparison with all private files, identity checks and independent catalogue and archive checks.

Functional run: case S passed. At deployment 1,038 distinct cards, 1,022 accepted, 16 undecided. All 2,374 source bundles, 6,162 images within them after local deduplication and 1,038 selected thumbnails decoded. Opened first and last cards, confirmed the urn comparison and history, searched the two cups, exercised every added filter. Isolated posts to 1015 did not change 523 and vice versa. A retry had no duplicate effect, a conflicting prior revision returned 409, a foreign source 410. The new urn choice reached only its current round. Live decisions continued to arrive during verification. Read them again, never freeze the displayed counts as permanent results.

REAL WORLD: the new aggregator uses the same phone origin, existing round servers and real votes. The service does not have access to unsubmitted drafts on other origins. The installed marker is the selection snapshot at last successful install. It is not a claim that every texture has been seen in a playthrough.

## Found

- At 19:19, read the live collection again. All 1,038 decisions present, 1,033 yes, 5 no and 6 comments. All 16 round 7 entries matched the disk verbatim. Silver 839 and 1013 and ceramic 1012, 1019 and 1020 require a soft matching light. The accepted cup 1015 has a resolution complaint. The owner was told the counts and the six comments. These votes arrived after the t23 composition and have not been integrated into the installed game.

- The standalone earlier cup 523 and new proposal 1015 share one asset key. The aggregator keeps distinct display identities and posts each source key only to its own writer. This does not resolve in-game asset routing. Preserve the existing 523 and use the proposed separate path for 1015 after validation.
- The new sprint has not been shown. The eight control videos on t22 had 104 measured frames each but zero sprint frames, speeds 379–427 and camera turns around zero even in side views. No alternate animation was installed. No Bruma capture took place. Do not treat either mod as accepted.

## Private service restart

Check listeners before starting anything. Keep the two original writers and loopback 50976 from [the six-round run](2026-12-26_komp050_gallery.md#private-phone-route). The new front end requires 50976, 50978, 50981, 50982 and 50983. Ports 50978, 50981, 50982 and 50983 use `node tools/icon_review.mjs --html .work/coord11/<name>.html --out interviews/decisions/KrinikOblivionIcons_<round>.json --port <port> --no-open --tailnet` with (round7,7), (round8_ready,8), (round9,9) and (round10,10) respectively. Keep the two comparisons on 50977 and 50980. The front end reads .work/coord11/installed_icons.json. Update it only after confirming the installation, using each verified source card's number, SHA and selected letter. Earlier clients use the old endpoints forwarded to 50976. To revert only the front end, map HTTPS 50974 back to loopback 50976. Never start multiple writers over the same file.

## Traces

.work/coord11/ contains the mobile checks, review documents, inputs23 and the private service logs. .work/sliders8/runs/show11a/before.txt and .work/coord11/show11ashow_sprint.out record the rejected capture. Earlier findings in .work/travel9/trials.md and .work/team047/QUEUE.md.

## Verdict

Partial. All photographed subjects are in one working collection. The latest two selections were staged. The requested game previews remain outstanding.
