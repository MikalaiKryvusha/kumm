> Can an independent reviewer predict a different case, interrupt it and retry it without changing the algorithm?

# REFUTED · Launcher 0.5.0 · second independent review

Static assessment at e14bdcc6c7b4297d4e2cc937de72754ab1877863, against 15cb17b and plans 154–158. The quotation is from PHILOSOPHY.md. EXP-0569 warns that a stand can start a different executable. I checked the drivers as well as their output. The primary agent owns reproduction. No binary, product, network or live game was exercised in this review.

| Claim | Observation |
|---|---|
| Independent product versions | Supported by BuildInfo.g.cs 3–12 and build.py 41–68. Launcher 0.5.0, pack and guide 0.4.1. |
| Single action, current metadata and safe retry | The two-card example hides and disables the pack button. The general mechanism fails with stale state, incomplete discovery and wrong executable identity. |
| Clean and skipped installs | Supplied loopback logs support eight synthetic profiles and historical primary profiles. They do not establish UI authorization or the publisher's rejection boundary. |
| Recovery | Selected journal cases have evidence. Executable path continuity fails by inspection. |
| Cost | Historical inventory and transfer totals have evidence. Work on unchanged files scales with the whole installation. No measured latency or physical drive reads claimed here. |

File abbreviations below omit KrinikOblivionLauncher/KrinikOblivion and the .cs extension. P1 findings should block release. P2 findings affect specific failure, interaction or efficiency cases. These are source counterexamples with proposed checks, not fresh execution results.

## P1 · The action can downgrade an installation

Launcher 378–391, 605, 910–925, 1266–1285, 1355–1383. Updates 450–458, 1099–1124, 1258–1268. Install 447–448, 488–489, 569–576. Leave A open on 0.5.0 offering 0.5.1. B sees a later release and installs 0.5.3, then releases the mutex. A's click compares its old game and feed fields. The later inspection classifies any other release as outdated. It copies the current profile but never requires the proposed release to be newer. Even the refresh behind the confirmation at Launcher 1427 cannot invalidate the request. Accept and check the receipt for 0.5.1. A second case starts A on a clean copy with an old local setup dialog open. Install a newer pack in B, then submit A without changing folders. The cached clean classification also allows the old profile to override the new one.

Pin intent and initial receipt identity. Recheck after gaining ownership and under the apply lock, including the clean-to-installed transition. Reject stale actions before payload and again before mutation. Check unchanged receipt, settings, obsolete paths and profile on refusal. A fresh authorized upgrade must still succeed.

## P1 · Launcher replacement has no reachable recovery between moves

Updates 493–521, 572–585, 669–672 and 718–725. At the boundary after moving self to .old and before moving .new to self, terminating the process leaves the shortcut pointing at an absent file. The same gap exists on rollback and startup fallback. An exception handler and Begin require a running process. A manual rename may recover the bytes. This is loss of the launch path, not proof of game data loss.

Use an activation strategy with a stable launch path throughout. Interrupt at each move boundary on a disposable copy. The same shortcut must reach a working version without manual repair. The self-update log covers bad digest, early child exit and two successful names, none of these interruption points.

## P1 · An older executable can pass as a newer launcher

Delivery 13–27, Updates 257–270, 637–648, 662–706. Give launcher-v0.5.1 a correctly named file containing a known-good 0.5.0 executable and its actual size and digest. The metadata passes. After download only SHA-256 is checked. An old build able to signal readiness commits as a success and immediately sees the same update again. This also applies to the generic alias. Verify product and embedded version before replacing anything and verify the restarted version. Test both names with older, equal-to-running and correct target bytes. A bad release must leave the working path intact and keep the pack action blocked.

## P1 · Incomplete and stale discovery can authorize an update

Delivery 10–37, Updates 195–218, 223–270, Launcher 389, 665–675, 725–729, 1355–1364, 1450–1504. Supply a compatible newer pack but omit every launcher row. The null launcher falls through to Pack. With a newer launcher, omitting state still accepts the file. A URL ending in manifest.json passes as the executable. The positive UI fixture actually does this at komp042_ui.cs 77. A present but invalid launcher hides both actions without a recovery control for installed games. Change the feed after opening the window or after a failed download. The next click uses the same answer, including a stale URL. Refresh only redraws local state. The visible feed retry is on the uninstalled path.

Require positive current launcher evidence for pack upgrades, validate production asset state and identity, refresh stale decisions asynchronously and expose retry while preserving Play. Test a valid pack-only response, missing state, corrected release without restart, and a launcher appearing between offer and click. Assert zero pack payload requests or changes while unresolved. Keep offline local play and distinct first-install rules.

## P2 · Pack availability precedes validation of its required inventory

Delivery 29–37 and 42–100, Updates 1229, Launcher 665–667. Keep the two inventory assets intact but change the feed digest of an inherited transport. The pack button appears. Resolve rejects only after the click. komp042_model.py 85–91 explicitly expects Pack in this case before checking for an exception. Plan 155 requires no invalid action. Resolve the authenticated target inventory before enabling the action, cache it by digest and test the actual button. The existing refusal protects the installation.

## P2 · Format conversion silently accepts unsupported schemas

Delta 78, 88–95, 105–111. Convert.ToInt64 rounds a JSON 2.4 to 2 and accepts true as 1. A valid cumulative manifest with only format changed to 2.4 still follows the format-2 path. The same coercion applies to sizes. Install 79–85 already has a stricter integer reader. Reject fractions, booleans and numeric strings before any catalog request. Also test malformed parts alongside a valid asset, currently ignored. The unknown series marker tests exercise a different parser.

## P2 · Publisher can emit an unusable release

pack/cumulative.py 19–48, 88–124, 131–148, pack/make_manifest.py 209–233, Install 225–247, 323–335 and 436–437. Replace one voice variant with a duplicate of another while retaining shared artifacts. The publisher checks referenced payloads but never checks the profile key set. The launcher rejects the duplicate. Alternatively use valid notes for a different game fingerprint. No comparison binds the notes to the target catalog. For a patch the wrong fingerprint can also disconnect it from the base. Finally, redirect a grouped payload entry to another existing ZIP and retain correct transport hashes. The publisher verifies ZIP bytes and the catalog but never reads that member. Delta 636–650 discovers it after download. The normal manifest builder checks fresh ZIPs, so this last case requires an inconsistent staging inventory.

Validate the eight effective profiles, launch entries, marker identity and reconstructed member identities at staging. Require no output directory or notes on refusal. Repeat against corrected input. The missing-row guard in komp042_delivery.py covers only one failure class.

## P2 · Missing receipt rows can strand obsolete mods after upgrade

Games 153–174, Install 447–448, 490–515, 612–628, 663–666. In a valid 0.5.1 receipt remove only the row for retired.txt, leaving its file and all other entries intact. The UI accepts this nonempty receipt. The 0.5.3 planner bypasses source recipe validation on the outdated branch. The operation union omits retired.txt and final inspection checks only the new recipe. The old file survives even removal of the new pack. Apply this to a retired plugin to see why it matters. Validate the prior inventory against its pinned catalog when available and surface an explicit conflict on discrepancy. Never infer ownership of unrelated files. Test preserving a neighboring personal file.

## P2 · Keyboard and copy selection

Setup 83–96, 275–294 and 384, Widgets 600, 791, 942–955, 1120–1129, Launcher 948–955, 983–991 and 2230–2233. Setup fields and profile rows disable selection and rely on mouse activation. Tab traversal cannot choose edition, speech, language or Browse. The skinned action buttons suppress their focus cue. The copy list unconditionally invokes Chosen on double click, even in blank space below two rows or with another mouse button. On reopening a long scrolled list, Selected resets to zero but top remains at the old offset. Confirming can choose a row outside the visible viewport. Test keyboard-only selection and visible focus, cancel and reopen after scrolling, and blank/right double clicks. Bind activation to a valid left-click row and keep the selected row visible.

## P2 · Dry mode is unsafe as an isolation boundary

Launcher 43–44, 99–103, 128–133, 563–585, 1044–1060. The comment promises simulated launches. Play and Feedback directly start processes. Existing UI tests read the Play label or call PerformClick on other controls. Verify with a disposable inert process recorder only. Centralize launches or narrow the promise and enforce independent isolation in every harness. Dry also does not suppress installation writes.

## Cost and lower priority observations

- Updates 1117–1134 and Install 462–475, 488, 514, 532, 573–576, 601, 630, 663. An unchanged kept file on a different-version upgrade is hashed by two Compare calls, keep and final inspection. Same-recipe work can add five full inspections before commit for an intact file preceding a missing entry. This counts logical hashing passes, excluding cache planning and backup checks. Record bytes per phase for Fixed with zero payload and Full with one missing file. Consolidate redundant checks while preserving lock-time and post-commit integrity. The UI also calls Games.Describe on the startup thread and during idle refresh, including synchronous fingerprint misses and journal reads (Launcher 379, 605, Games 92–114, 143–158).
- Setup 256, 266 and Widgets 883, 1179 allocate new fonts at unchanged scale. Launcher 1610–1622 bounds widths but retains every distinct font key. Count constructions and GDI resources on repeated opens and DPI moves before claiming a leak.
- Launcher 474–505 only extracts the matching embedded PDF when installed. On a clean offline machine with no previous PDF, the guide opens a web address even for 0.4.1. FeedbackReport.cs 122–129 accepts only a three-component stable version while Version 19–31 accepts RC. FeedbackWindow.cs 191–197 calls a missing version “not installed”. Check a valid RC receipt. The launcher version environment handoff itself is consistent.
- build.py 54–68 accepts a partial resource directory. Keep only the three PNG files required by pack/build-manager.py 56–58. Missing secondary artwork can disable Skin.On (Launcher 1754) without a build preflight failure. Validate the intended resource set.

## Coverage and evidence limits

Inspected the pinned tree and diff, including unchanged methods. Coverage was by entry point and related source sections, with no claim of line-by-line proof. All 14 launcher files are represented below.

| Group | Reviewed surface |
|---|---|
| BuildInfo.g.cs, build.py, make_res.py, Version | Versioning, resources, guide, compiler and reporter chain |
| Delivery, Updates, Delta | Feed, priority, self-update, local, legacy, cumulative, cache, source and space accounting, retry and swap |
| Games, Install, SettingsEdits | Discovery, copy identity, Play, planner, receipt, originals, settings, undo and removal |
| Launcher, Widgets, Setup, Text | Startup, jobs, selection, confirmation, navigation, update cards, rendering, DPI, messages, links and feedback |
| feedback | ManagerEntry.cs, FeedbackReport.cs, FeedbackWindow.cs, feedback.manifest. Entry, diagnostics, archive, mail fallback and version handoff |
| pack | cumulative.py, CUMULATIVE.md, make_manifest.py, build-manager.py, version_label.py. build-fixed.py and build-local-full.py refer to the older project and are separate from the current build |
| design | Changed Stronghold flow map, language JS, round-two CSS and JS. Comparison states only |

Read all 15 final050*.log outputs, including the five transfer logs, self-update, delivery, legacy, model, sources, UI, settings, review, transition and variants. Reviewed the relevant branches and assertions in komp042*, komp050*, komp040_transfer*, komp040_selfupdate.py and komp110_settings*. No test edits in the pinned product diff. Logs predate the 13:30:26 commit and do not independently bind all runs to its bytes. This is a provenance limitation, not evidence that a different build ran.

- Full EN and RU logs show 5,207,952 and 5,208,300 payload bytes and a resumed offset of 2,254,592. Both Fixed upgrades show zero payload plus 663,979 metadata bytes. komp042_sources.py 18–24 counts the old manifest size in the 61,804,252 historical comparison. Additional format-2 metadata must be counted separately.
- komp040_transfer.cs 37–61 calls preparation directly on feed.Build. It bypasses the update decision and UI. Its cancellation callback always returns false. komp042_delivery.py 135–163 accepts any nonzero exit without a receipt for its negative case. It does check that the missing route was requested and retries. The synthetic fixture uses small grouped objects. It does not prove split-object cancellation or insufficient-space handling.
- komp042_legacy.py 17–40 extracts tagged parsers. It does not exercise legacy local installation or shortcut behavior. komp040_selfupdate.py 26–31, 60–80 directly invokes Run through a fixture host. It cannot certify the click path or a real old-to-new version transition.
- komp042_ui.cs 64–113 uses injected answers, direct method invocation and PerformClick. No physical keyboard sequence or stale remote change. komp042_ui.py checks file sizes for ordinary captures. The 142-sample transition checks one 960-wide window, with close spanning 606–767 ms. The reported first restored sample at 11 ms does not measure total handler duration.
- komp050_review.cs 36–54 synthesizes journal states and verifies retry. The private desktop repair case checks an actual prompt and resulting installed status. komp110_settings.py defaults to komp041 unless overridden, and its log omits the tree identity. komp050_binary.ps1 is source evidence only here.

No evidence here certifies a physical monitor transition, public feed, scan status, user machine, release artifact or publication. Keep phase 5 deferred. Reproduce the P1 cases first and retain the failing controls before correcting them.
