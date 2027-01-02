# KOMP 0.6.0 release test plan

Created 30 December 2026, 17:05 Minsk · [Plan 189](../../OblivionRemastered/plans/189_EPIC_next_versions.md) · [Owner objective](../PROJECT_HISTORY.md#30-december-2026--release-objective) · [Current run](reports/2026-12-30_coord48.md)

## Objective and acceptance

Release the approved Full features and the matching Fixed Vanilla update in Russian and English. Protect saves, configuration, progress, gameplay frame time and upgrade reliability. Confirm the player can install or upgrade, launch, play and recover. Obtain the owner's decision before publication. Verify the public release independently.

This is the first coordinator consolidation at 17:05, not a pre-existing count. One case is one named acceptance scenario, including all inputs required by its source. Use area plus ID. Do not count repetitions, recordings, each assertion or a helper's synthetic fixtures as additional player cases. A suite with multiple cases keeps its individual IDs. Grouped world paths retain their named variants and require all of them to pass. Rows 7 and 18 of plan 189 are deferred. Historical production evidence is scoped to the tested inputs. Check changed inputs before carrying evidence to a final build. R0 and C3-interrupt are controls, not orders to damage a session or change the feed.

## Release decision

[Release method](../PROJECT_HISTORY.md#release-method) · [White box first](../PROJECT_HISTORY.md#white-box-first) · [Static audit](reports/2026-12-30_coord48.md#static-audit). D20 is the pre-replacement baseline. Keep #49 and its isolated candidate outside this release. A new play case is a short list for the shared player. Read the model for words and actions, images for appearance. Preserve independent review of the title, exact save and consequential owner actions.

**31 December, d20 baseline.** [Three original implementations ordered](../PROJECT_HISTORY.md#own-gates-daedra-animals). M33 and M31 passed on the trial builds on 31 December, [report](reports/2026-12-31_coord53.md). M32 passed on d31 and d30 the same night, M31 and M33 had their look on the candidate d30. Two groups remain, PERF and PAGE. Carry M34 only with matching inputs. Reassess package identity, affected editions and dependency keys on the new candidate. Recheck delivery and upgrade with the new catalog. The two public checks follow release approval and publication.

| ID | Blocks release | Main acceptance observation | Basis or remaining work |
|---|---|---|---|
| M28 | No | Wildlife. Identify a new animal in game | [Snow wolf and boar](reports/2026-12-30_coord49.md#visual-checks). The earlier ordinary wolf was insufficient |
| M29 | No | Ghosts. See one actual new spirit and its equipment | [Revenant in armor](reports/2026-12-30_coord49.md#visual-checks). No claim about random drops |
| M30 | No | Dangerous Waters. See a new aquatic creature in water and retain control | [Old mudcrab in the shallows](reports/2026-12-30_coord49.md#visual-checks). Control retained |
| M31 | Passed | KrinikOblivionAI. Observe the response before combat and the transition to combat | [Wolves, rats, boars, a sneaking hero on d26](reports/2026-12-31_coord53.md#m31-the-animals-on-d26) · [a bear, an arrow of the hero, a wounded one on the candidate d30](reports/2026-12-31_coord55.md#the-candidate) · [animals among themselves](reports/2026-12-31_coord55.md#animals-among-themselves) |
| M32 | Passed | KrinikOblivionDaedraEncounters supplies group and weights to NPCManager. A real encounter away from gates, 4, 8, 4 and 2 of a hundred after MQ03, MQ06, MQ15 and MQ16 | [Scamps, a daedroth, a dremora and a spider daedra in the wilds, all five chances through real loads](reports/2026-12-31_coord55.md#the-daedra-in-the-wilds) |
| M33 | Passed | KrinikOblivionGates must show fire and allow passage on the first successful opening visit | [Ordinary site on d23](reports/2026-12-30_coord51.md#d23-trial) · [starting site on d25](reports/2026-12-31_coord53.md#m33-a-starting-gate-on-d25) · [the look on the candidate d30](reports/2026-12-31_coord55.md#the-candidate) · [story isolation](../researches/oblivion/krinik_gates.md#story-isolation) |
| M34 | No | Observe theft, pursuit and the party returning a totem | [D21 world states](reports/2026-12-30_coord063.md#totems) and [d22 overdue retry](reports/2026-12-30_coord51.md#d22-world). Compare actual script inputs before carrying to release |
| M36 | No | Empire Heart. Take the key and verify the quest can be completed and the chapel entered | [Key taken, stage 100 and chapel entered](reports/2026-12-30_coord061.md#checks). Second ending and reload outside this gate |
| M37 | No | Outer Suburbs. Door B and a representative property purchase at Hillridge | [Both B crossings and Hillridge](reports/2026-12-30_coord49.md#hillridge). Payment and key in play, ownership in records |
| M38 | No | Pell's Gate. One visit to complete the visible farm, dock and cemetery check | [Cemetery](reports/2026-12-30_coord49.md#visual-checks) completes the earlier farm and dock check |
| M40 | No | Elven Gardens. Observe the evening effect | [Night view and moving lights](reports/2026-12-30_coord49.md#visual-checks) |
| M41 | No | Wither's Lodge. Entry, merchant and four corrected bowls seen | [Owner-confirmed repair](reports/2026-12-28_komp060_issues.md). Do not repeat the flames |
| M42 | No | Unmarked Locations. Reach a new location without an extra marker | [Altar, map and compass](reports/2026-12-30_coord49.md#visual-checks) |
| D0 | No | One original quest transfer to check inventory behavior | [Fresh Full EN copy, one diary transfer](reports/2026-12-30_coord49.md#full-english) |
| D2 | No | New chest keeps its own scriptless identity | Static winner and owner control plus d20 separate chest and crate focus |
| B0 | No | The original bust recipient keeps its own quest program | Static recipient and script checks. Transfer is not a live pass |
| B3 | No | The copied cupboard has no quest script | Static final record, lock and ownership checks |
| Full-EN | No | Full English launches with the correct menu and language | [Version, Feedback, one load and English prompts](reports/2026-12-30_coord49.md#full-english) |
| Fixed-RU | No | Fixed Russian launches with the correct menu and language | [Title, Russian speech, exact load and System exit](reports/2026-12-30_coord49.md#fixed-editions) |
| Fixed-EN | No | Fixed English launches with the correct menu and language | [Title, English speech, exact load and System exit](reports/2026-12-30_coord49.md#fixed-editions) |
| PERF | Yes | Frame time, FPS, memory and save growth versus 0.5.0 | One matched foreground comparison series, required holds and controls |
| PAGE | Yes | Actual bilingual release page, guide, README and required media | Check localized controls, content, visuals, links and release review. Reuse checked files |
| PACKAGE | No | Download links, final identities, installation and repair | [161 hashes and launch links](reports/2026-12-30_coord49.md#delivery-verification), [d20 R1–R4](reports/2026-12-30_coord48.md#delivery-on-the-isolated-launcher). Check the public download after release |
| PUBLIC-PAGE | After | Open the published page, both languages, media and download links | Only after owner authorization and publication |
| PUBLIC-INSTALL | After | Download and install as a player from the actual publication | Only after owner authorization and publication |

### Edition guard

Integration, 30 December 18:13 Minsk. Maintain the protected operator path for the three outstanding starts. Only coord061 changes the installation. These checks do not add release groups.

- [x] Match d20 catalog and last private RU pair with the [installed evidence](reports/2026-12-30_coord48.md). Fixed EN original / SynthVoiceRu 53 / 125, RU 64 / 136. Full EN original / SynthVoiceRu 806 / 878.
- [x] Run inert templates and protected driver dry checks, including a different voice. Verify the selector, the two distinct reviews, the 30 s hold and the System exit bindings. Never reuse a previous boot.
- [x] Reject wrong catalog, Full on Fixed, wrong voice or language, stale copy, changed file, lost or busy lease, missing original, failed settings capture and duplicate selection. Verify recovery with fresh inputs.
- [x] Refuse an expiring lease before setup or Play. Recheck both private receipts at each load approval, including a change between approval reads. Preserve a safe exit for an active game.
- [ ] Hand off the commands. Only an observed launch, language and safe exit pass the corresponding Play row. Check every installed hash, both receipts, 64 originals including 18 saves and both settings backups. Restore Full RU SynthVoiceRu after the series.

The operator triggers binding for one catalog, run, variant and independent receipt pair. Pin static inputs, recheck mutable evidence at each authority boundary. Hash all installed files before Play and after recovery, never per menu or gameplay frame. Time the preparation separately from the required world hold. There is no mod or frame handler change.

### Scope of the evidence

H6 closed by the [19:39 owner decision](../PROJECT_HISTORY.md#after-uninstall). Keep removal and integrity checks. Do not test or promise continued play on an existing pack save after removing the pack. In-pack quests and save protection remain in scope.

The detailed register preserves earlier attempts and coverage. The earlier recommendation to defer frequencies, variants and rare events came from an agent. KRINIK did not give that instruction. On 30 December at 19:40 Minsk he explicitly selected M33 and M34 for the current release checks. At 19:41 he required in-game checks of the primary mechanics. That also puts M31 and M32 back on the live list. Verify actual behavior, the encounter, reopening and totem return. Do not infer the timing of other observations from the table. [House rule 63](../HOUSE_RULES.md#the-release-gate-stays-short). [M4 findings and H6 decision](reports/2026-12-30_coord49.md#review-follow-up).

## Execution

- Coord062 owns the game and machine lease. Coord49 owns integration, acceptance tracking and the release candidate. Play60 supplies scenarios to coord062. Only the operator runs the installed game and release transactions.
- Begin with the installed profile and matching hashes. Follow [protected setup](tools/komp-scene/ROUTE_STAND.md), [title decisions](tools/komp-scene/ROUTE_LOAD.md) and [exit](tools/komp-scene/ROUTE_EXIT.md). Require both settings archives, the save guard, matching process, control and 30 s at rest after each load or reposition. Stop on mismatch. Use a fresh copy for independent branches. Confirm restoration and record media before leaving.
- Run the main action first. Then vary actor, language, permission, item count, boundary, cancellation and reload as specified. Keep timing and load tests separate. Compare the same foreground route on 0.5.0 and the candidate. Keep launch failure, data loss and blocked progression first. Investigate confirmed defects before affected release steps. Review remaining risks against the release checklist. The number of cases is not the number of blockers.
- Update a status only against a dated report and matching observation. A failed observer leaves the case unresolved. Keep prior runs for comparison. Recompute the table from the case cells below and record scope changes. After approval check both languages, downloads and public installation.

## Current reconciliation

| Area | Planned | Passed | Open | Partial | No full evidence | Failed | Blocked |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fix | 69 | 29 | 40 | 22 | 17 | 0 | 1 |
| Full | 49 | 15 | 34 | 17 | 17 | 0 | 0 |
| Install | 20 | 16 | 4 | 1 | 2 | 1 | 0 |
| Release | 15 | 5 | 10 | 5 | 5 | 0 | 0 |
| total | 153 | 65 | 88 | 45 | 41 | 1 | 1 |

The open column is the sum of the four columns after it. Two open checks are post-publication. D8 checks the offline harness only. Q0 is the old negative control. Catalog is an offline artifact check. The first count at 17:05 had 40 passed and 113 open. Crediting the recorded Rumare return brought that to 41 and 112. Scope and evidence include earlier builds. The total is not a d20 pass count.

## Case register

Suffixes: `+` passed within the stated scope, `~` some evidence, `?` no complete result located, `-` observed failure, `!` blocked. The next column identifies the action and oracle. The source defines variants. Report references are prior observations, not proof of completion for open cases.

| Area | Basis | Cases | Action and expected observation | Source | Evidence |
|---|---|---|---|---|---|
| Fix | 189/1,12 | W17+ W10+ W10-light~ W11? W12? W13? | Water retry, reflection presence, highlight parity, performance, missing RT, English | [Cases](TC_komp_water_rays.md) | [Run](reports/2026-12-28_coord35.md) |
| Fix | 189/2 | C3-safe+ C3-interrupt! C4+ | Discarded exit state, actual interruption excluded under rule 46c, slider reset through two starts | [Cases](../bugs/303_DONE_komp_first_start_mark_before_numbers.md) | [Run](reports/2026-12-28_coord35.md) |
| Fix | 189/3 | Q0+ Q1+ Q2+ Q3+ Q4+ Q5+ Q6+ Q7~ Q8+ Q9+ Q10+ Q11+ Q12+ Q13+ Q-EN? | Quick weapon. Q7 still needs spell and potion. Repeat the main action in English | [Cases](TC_komp_quick_weapon.md) | [Run](reports/2026-12-28_coord35.md) |
| Fix | 189/4 | D1~ D1a~ D2~ D3~ D4~ D5~ D6~ D7~ D8+ D9? D10? D11? | Native deletion. D8 checks executable guards offline only. Retain the full device, selection and cancellation conditions | [Cases](TC_komp_magic_delete.md) | [Run](reports/2026-12-28_coord34.md) |
| Fix | 189/5 | name-spell+ name-staff+ name-potion+ | Read all three exact Russian names after a cold start | [Cases](../bugs/173_DONE_komp_altar_name.md) | [Run](reports/2026-12-28_coord34.md) |
| Fix | 189/6,8 | gem~ list~ | Read 450/1600 on the actual inventory row and the complete descriptions in the mod list | [Cases](../STATUS.md) | [Run](reports/2026-12-28_coord35.md) |
| Fix | 189/9 | icons-RU+ icons-EN+ | Inspect the ale, mead and beer list icons, not the models | [Cases](TC_komp050_icon_review.md) | [Run](reports/2026-12-30_coord46.md) |
| Fix | 189/10 | rumare-pose+ rumare-loot+ rumare-return+ | Two fixed bodies, actual search and loot, then repeat after leaving and returning | [Cases](../bugs/319_komp_rumare_skeleton.md) | [Run](reports/2026-12-29_coord37.md) |
| Fix | 189/11,13 | breath~ wet~ bow-shadow~ | See breath at Bruma, drops after rain, and first versus third person bow shadows across load and travel | [Cases](../bugs/312_komp_first_person_bow_shadow.md) | [Run](reports/2026-12-29_coord41.md) |
| Fix | 189/14 | desk-a+ desk-b+ | Reopen both home desks and verify the deposited items. Closed by owner | [Cases](../bugs/316_DONE_komp_basement_chests_empty_themselves.md) | [Run](reports/2026-12-28_coord34.md) |
| Fix | 189/15,16 | expulsion1? expulsion2? servant? hook-pad~ | Both guild returns, servant after two days, unaffected script mods at start without Hook Pad | [Cases](../STATUS.md) | [Run](reports/2026-12-30_coord47.md) |
| Fix | 189/17,19 | stone24? stone73? feeding? guards? | Check absence at 24 h, reset with enemies and chest at 73 h, midnight feeding and guard inventory | [Cases](../STATUS.md) | [Run](reports/2026-12-29_coord41.md) |
| Fix | Altar | C1~ C2~ C3~ C4~ C5~ C6? C7~ | Use only current prices and exact debits. Earlier prices are obsolete | [Cases](TC_komp_altars.md) | [Run](reports/2026-12-28_coord33.md) |
| Fix | Combat | damage+ training? combat-cost? | Compare bow, blade and blunt damage. Verify training and cost separately | [Cases](reports/2026-12-28_komp060_combat30.md) | [Run](reports/2026-12-28_komp060_combat30.md) |
| Full | 28,29,30,31 | forest~ hunt? spirit~ deep~ shore~ SQ09? behavior~ | Identify lists in three biomes and actual hunting drops. Compare spirits, fish at depth, crabs in shallows, quest fish and live AI behavior | [Cases](../STATUS.md) | [Run](reports/2026-12-29_coord49.md#visual-checks) |
| Full | 32,33,34 | daedra~ gates~ tribes~ | Natural quest transitions, gate timer and story control, goblin raid and staff return | [Cases](../STATUS.md) | [Run](reports/2026-12-29_coord41.md) |
| Full | 36 | accept+ retry+ diary? body-focus+ inspect+ no-key+ transfer+ truth~ comfort? chapel~ tavern-exit+ | First and renewed offer, diary and cave, actual HUD, inspect without transfer, conversation without key, real pickup, two endings with journal and cold reload, chapel round trip, System exit | [Cases](../bugs/326_DONE_komp_agni_journal.md) | [Run](reports/2026-12-30_coord061.md) |
| Full | 37 | A-in+ A-out+ A-back~ B-in+ B-out+ B-back? | Check the actual door, title, dry deck, movement and return for both links | [Cases](../bugs/327_DONE_komp_anvil_exit.md) | [Run](reports/2026-12-30_coord49.md#hillridge) |
| Full | 37 sales | manor-cancel? manor-short? manor-buy~ tower-cancel? tower-short? tower-buy? | For each property try cancellation, one coin short and payment. Require single key, ownership and retained storage | [Cases](../STATUS.md) | [Run](reports/2026-12-30_coord49.md#hillridge) |
| Full | 36,37 guild | D2-focus+ D0+ D1? D2~ B0? B1? B2? B3? | Resolve chest and crate separately. Test the actual seven interactions from independent seeds with exact recipient and counts | [Cases](../bugs/325_DONE_komp_settlement_quest_containers.md) | [Run](reports/2026-12-30_coord49.md#full-english) |
| Full | 38,40,41,42 | grave~ lights? fireflies+ bowls+ lodge~ trade~ unmarked~ boards? | Read the correct slab, light cycle, insects, four bowls, lodge stay and purchase, no extra map marker and board event | [Cases](../STATUS.md) | [Run](reports/2026-12-30_coord49.md#visual-checks) |
| Install | Launcher | R0? R1-full+ R1-fixed+ R2-full+ R2-fixed+ R3+ R4-full+ R4-fixed+ R5? | Old clean control, upgrades, repairs, clean EN Fixed, removal and clean RU Full. D20 passed both installed RU variants and clean Fixed EN original on the local stand | [Cases](tools/komp_updates_real.py) | [Run](reports/2026-12-30_coord48.md) |
| Install | Profiles | catalog+ parity~ hashes-RU+ saves+ settings+ | Compare all eight variants and shared components. Verify installed Full RU files, originals and settings after exit | [Cases](../HOUSE_RULES.md) | [Run](reports/2026-12-30_coord48.md) |
| Install | Play | Full-RU+ Full-EN+ Fixed-RU+ Fixed-EN+ original-voice+ Cyrillic-EN- | Check four current title screens, load a disposable save, speech and both alphabets. D20 EN blank Cyrillic group headings in both editions, issue 49 | [Cases](../researches/oblivion/KOMP_RELEASE_NOTES.md) | [Run](reports/2026-12-30_coord49.md#full-english) |
| Release | Performance | world96~ frames? memory? save-size? | Revisit the affected route. Compare equivalent foreground runs with 0.5.0 for frame times, memory and save growth | [Cases](../HOUSE_RULES.md) | [Run](reports/2026-12-29_coord41.md) |
| Release | Before publish | manifest+ reuse+ changes~ notes~ buttons+ media~ readme~ guide+ download+ | Check final asset sizes and digests, reuse, change coverage, bilingual text, both language controls, every media item, README, guide and download links with Defender report | [Cases](../researches/oblivion/KOMP_RELEASE_NOTES.md) | [Run](reports/2026-12-30_coord49.md#delivery-verification) |
| Release | After approval | published? download-install? | Open the public page and check the delivered download and player installation after authorization | [Cases](../researches/oblivion/KOMP_RELEASE_NOTES.md) | [Run](reports/2026-12-30_coord48.md) |
