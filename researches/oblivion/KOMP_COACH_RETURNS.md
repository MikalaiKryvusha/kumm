# One-way coach replies

## Travel interaction targets

Full RU t12, 1.512.105.0. In Oblivion.esm the groom is NPC_ 000034E0. His placed actor is ACHR 0004BF2B (TovasSelvaniRef) in CELL 0004F551 (CheydinhalBlackWatersideStables), TES position (15.858, 4.322, -72.865). No ACHR override found in the installed plugin list. This is the record's starting position. In contacts_1257 the exterior search found nobody and the interior prompt showed Tovas. The menu offered buying a horse, rumours and Cheydinhal.

BetterCyrodiilTravel.esp uses persistent REFR 00CECB, bctAnvilDocksActiRef, TES (-191875.328, -34539.465, -18.959), scale 10, yaw -0.899997 rad. Resolve the file prefix from the active order. Its ACTI 000C79A0 runs SCPT 00CECA (bctSail) on activation. Within 512 TES units the Anvil branch checks DLC06ThievesDen stage >= 11 or stage 100 done. Otherwise it displays LOC_SC_KrinikTravel_65. [Observed upper-face interaction and refusal](../../testcases/reports/2026-12-26_komp050_shadows.md). The inactive branch did not establish a successful crossing.

## Return trips and dialogue

26 December 2026 · [Bug 311](../../bugs/311_DONE_komp_spire_coach_crash.md) · Full RU 0.5.0 t11, Better Cyrodiil Travel 4.5, 1.512.105.0.

The [author](https://www.nexusmods.com/oblivionremastered/mods/1496) warns about both returns when the map marker is undiscovered. The [TES4 scripting notes](https://cs.uesp.net/wiki/Common_Bugs) advise using a variable to defer player movement from dialogue results to an NPC or quest. They describe a different symptom in the original game. Neither source identifies the null read in this build. [The two dumps](../../bugs/311_DONE_komp_spire_coach_crash.md) establish the failing dialogue path. Marker discovery was not logged in the old runs.

On t12 the Spire icon (type 13) reported FastTravelEnabled=false at 12:28:48 after arrival by coach. This measures eligibility, not a separate discovery bit. See [the t12 run](../../testcases/reports/2026-12-26_komp050_t12.md).

Only INFO CEBD and CEC2 contain immediate RemoveItem and MoveTo. Both are goodbye replies. Their destinations are 09DE86 and 09DE87. The nine ordinary replies set a short global to one. The stable scripts consume exactly one in GameMode. Use the existing Bruma and Chorrol signals (C7C7 and C7C9), with value two for the return. The existing start-enabled quest C7B6 runs C7BF in GameMode. Consume each request before the fare check. Reuse the normal refusal message. The script encoding follows 5341 and C7D2, with lengths and reference counts checked by the pack text reader. The original source is pinned by travel.py.

Trigger and cost: two short comparisons per existing quest evaluation. Gold, the destination and the movement command matter only for a pending trip. No new timers, scans, game hooks, map unlocks or per-frame handlers. Compare the generated instructions to the original and check the active trip. Foreground frame time requires a separate matched run under rule 7.
