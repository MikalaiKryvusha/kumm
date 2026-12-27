# KOMP 0.1.0 · Full installation and New Game smoke

11 December 2026, Windows x64, Oblivion Remastered Deluxe 1.512.105.0, build 237883. The owner requested startup, New Game and a check of the game logs. Individual mod gameplay tests were outside this run.

| Case | Expected | Observed |
|---|---|---|
| Upgrade the previously issued four-file Full EN | The install journal is recognized and the new manager owns five files | The window offered the same-version local update. Full EN installed 480 files with 41 plugin entries. Full RU installed 496 files with 44 entries. Return to Fixed removed all five manager files. Clean removal and restoration matched all 496 recorded paths. |
| Launch Full and start New Game | Main menu, confirmation, opening, then character creation | On the first attempt UE4SS reported that Rabbit’s Real Lights called a four-argument engine function with three arguments. The builder now corrects 28 active calls after identifying the original by SHA-256. In the repeated Full EN run the player selected New, confirmed Yes, saw the emperor’s opening film and reached the interactive Race page. The developer remote read the character pawn and the live RacePage widgets. |
| Check the corrected loader logs | No crash or script exception preventing startup | UE4SS started the lighting mod. Its earlier exception was absent. MSPR started five modules and reported zero failures. It also reported five high-priority compatibility advisories, detailed below. |
| Repeat Full RU install with the tagged launcher | Corrected catalog installs, returns to Fixed and uninstalls | 496 files and 44 plugin entries. Full → Fixed removed the manager. Clean removal passed. All 496 paths of the original installation matched their pre-test hashes. |
| Reopen the final offline ZIP | Launcher, catalog, both PDFs, release notes and all manager files match the candidate | The normal builder verified archive CRCs. The separate readback compared the EXE, both manuals, local README, notes and exact tested catalog. The ZIP is 6,605,946,214 bytes, SHA-256 `22b52be78f1672aac842d28c98edb4ef8f9eeb4e8c3f723b587103b6b8dd934b`. |
| Anonymous launcher download | The stable asset unpacks to the versioned EXE | The download through `releases/latest/download/KrinikOblivionLauncher.zip` matched the uploaded 58,952,259-byte ZIP. The single member matched the tagged EXE byte for byte. SHA-256 of the ZIP is `9f81bdd67b4d7b52326a87a70b8d7e431a96e354d742102838d991baf39711d3`. |

![Full EN character creation after selecting New Game](2026-12-11_komp_010_character_creation.webp)

MSPR flagged the DisplayDateTimeLocation package name, the missing Bow Undraw asset trio, two CELL region-list overlaps involving UORP, Lumière and RealLightsImperialCity, and one clothing icon overlap involving UORP and RobesUnlocker. These are advisories from the active load order. The smoke confirms successful startup through character creation. A completely conflict-free load order is unverified.

The game ran under the owner's Windows account. The personal SaveGames directory was set aside for the smoke. The repeat used a copy of the account’s existing game preferences. After the game closed, personal save hashes matched their starting values. The test game installations and test-only developer remote were removed from the primary install. The first corrected-run harness had an undefined dialog variable in its final clean-removal check. Restoration was independently verified; the final repeat ran the corrected check through clean removal.

Evidence lives under `.work/komp-publish-010/`: `second/widgets-reply.txt`, `second/status-reply.txt`, `second/UE4SS.log`, `second/MSPR.log`, `final-accept/`, `release-0.1.0/SHA256SUMS.txt`. The catalog digest in the verified ZIP is `a0819d14c02ed1e5a9f845d45dbfa0e8b0779cca8a0588629b441e87ed96fea3`. The source archives are listed in [the distribution evidence](../../games/OblivionRemastered/PACK_DISTRIBUTION.md).

The storefront at product commit `a987357` was opened anonymously in Chrome. At 1,440 and 390 CSS pixels, both language pages displayed the light 275-pixel download button. Expanding each table returned 81 numbered entries and seven RU-only marks. The launcher was published with GitHub’s “make latest” option set to false. With the launcher as the only public release, GitHub currently resolves the latest-download route to that launcher. The mod-pack tag is still a draft, with seven checked attachments and the bilingual notes.

The final deliverable is under `.work/komp-publish-010/release-0.1.0/`. Temporary build trees and stand caches also remain. Automatic command review blocked the requested recursive cleanup of these disposable copies. The primary game and personal saves were restored before this cleanup attempt.
