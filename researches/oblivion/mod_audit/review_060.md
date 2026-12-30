# 0.6.0 independent preflight · quality_p

27 December 2026 Minsk. Requested by coordinator 23. This is a read-only review.
No game, launcher, save, installation, team source or pack mutation. Near-term findings
were sent to the coordinator and the affected authors. Their fixes need a second read.

## Scope and verdict

**Do not run d3.** Coordinator 23 confirmed that d3 is read-only. Recompose with the
complete 0.5.1 changes and use a disposable save copy for the next game candidate.
First reference is private
e85c909 and public 1cafa40 in .work/ft_060_places, f17 b27f6a4bcaab versus d2 dd91766a2af6.
Second reference is d3 4e5b52394557 against private 4d3c4c6 including 11e3eb9, 879375c,
81e79c1 and ac11c37. d2 contains twelve content rows. ac11c37 implements the thirteenth
and limits group sizes. 3a2c780 enables it in the composer. Latest separate home reread
is d7dc2e4 merged in a84247e. Wildlife corrections were separately read in .work/ft_wild21.
The fixes below have not been attributed to d3. Approval applies only to the scoped
offline checks, never to the live engine, an unbuilt integration or removal of content.
Paths below use the private repository, with public and KUMM paths marked explicitly.

## Release blocker · d3 is behind the 0.5.1 trial

**Confirmed, coordinator holding d3.** tools/pack050/build.py lines 37, 150–164,
294–315. The build starts from f17. d3 carries the same DeleteSpells build 1 as c1,
SHA-256 prefix 35231b4c1f90. c3 4efc80ca38f3 has build 4, 52c907f5ad3f.
The old spell selection defect can affect which spell is removed in Magic. Do not
repeat it on a player save. The old soul gem DLL 45546cb77129 also replaces the c3
150ddc42a6ca change, so the two empty gem rows can collapse again. Breath is absent.
The camera script does match. Compare payload digests, not version labels alone.

The original model gate 879375c passes the 18 changed plugin pairs against f17,
113/113 required bindings per profile, 47 inherited findings. It fails **against c3**
in all four Full variants. Missing LittleLocations BOOK 00762D and 0152F1, UORP
WEAP 0016B2. Invalid DarkBrotherhoodInfinitum 002454 and LittleLocations 008412,
008413, 008414 and 0091C3 (PotionRestoreLuckS). The player risk is missing models
in the affected locations and inventories. A check relative to an older baseline can
classify the regressions as inherited. Use the final 0.5.1 as the comparison pack.
3a2c780 line 314 passes the source directory to the updated checker.

```powershell
python -B .work/ft_060_places/tools/pack050/sync_map_check.py .work/komp051/d3 --base .work/komp051/c3 --assets .work/komp112/assets.txt --json
```

## High · saved state and progression

### H1 · Goblin totems read a different home slot from the one the quest initializes

**Fixed in the author's source, verified offline.** tools/pack050/wildlife.py at e85c909 lines 196–201,
4d3c4c6 lines 271–276, tools/pack040/review106.py lines 152–193. Both d2 languages.
The last GoblinWarsScript (Oblivion.esm 02D685) writes all seven tribes into short
variable 3, once behind init. Its SCDA has seven reference-target assignments using
s03, none to s09. Both the original and the UORP GoblinHeadScript (02D59B) declare
home at 3. EnhancedGoblinWarFreq.esp declares home at 9, drops 3 and compares s09
seven times. The independent EN/RU comparison found identical bytecode in both.
An initialized save has no reason to initialize a new index. Fresh starts still have
the old writer. A totem can miss its return branch and the UORP collision update.
Check all seven targets, not just the STAFF or the text of the script, and a save
with an already assigned home. Preserve the old assignments on repeat and rollback.
The stock staff 0AA01F remains the base of this script. The author's home_slot at
wildlife.py lines 244–274 and 307 restores the declaration and seven predicates.
Applied it in memory to both d3 ESPs. Exactly seven changed SCDA bytes out of 1,516,
each s09 → s03. Ran verify_home and addresses from test_wild21_bindings.py lines 120–182
on all four actual Full chains with this substitution. Each checked 58 external
references in six scripts, including seven home assignments. Test both a new and a
previously initialized save at all seven tribe markers on the next candidate.

### H2 · Resettable storage among player-home furniture

**Fixed in d7dc2e4, verified offline.** tools/pack050/suburbs.py lines 85–122, 205–220, 335–433
at 11e3eb9. The lighthouse sign 004B2D charges 25,000, gives key 004B2E and leads
through 0074BE to player-faction cell 02910F. Of 64 active container references there,
0049C9–0049CB point to CONT records with DATA byte 02. Hillridge Manor sign 006DD2
charges 40,000 and gives key 006DD0. Door 0076C7 leads to cell 03E243, 17 of 39
containers have 02, including cupboards 00645E and 0064AD and counters 006AAF–006AB2.
Merchant stock 006DDA has its own owner 00771D. Preserve restocking separately.
The 02 match was checked against all 19 records of RespawningOreAmberAndClamDeposits.
This is a storage risk, no live loss claimed. Use a uniquely named item in a 02 cabinet
and a 00 control, leave the cell across its reset, save, restart, return, check both.
Use the [container respawn query](https://cs.uesp.net/wiki/GetContainerRespawns)
as terminology for the check. Verify access, including rooms below floor height.
WithersLodge.esp also has one 02 chest among 112 active containers, 00DB1D in 000805,
ChestVendorAlchemyPotionsLowI01 024497. Vendor 00DB20 links it by XMRC.
Replayed storage (suburbs.py lines 464–553) on d3 EN and RU. Eight new bases 7761–7768
clear bit 02 for three lighthouse and sixteen manor references. Among 64 + 39 + 9
containers including the chapel, only the manor trader cupboard retains it. The
006DD6 → 006DDA merchant link survives. Asset checks 66/66 Outer and 23/23 Empire Heart.
Live reset and vendor stock remain to be checked.

### H3 · Removing a home plugin removes the definitions a save refers to

**Open integration risk.** Public docs/guide/chapters.json lines 384–385 and 897–898,
tools/pack050/lodge.py lines 140–169 and suburbs.py lines 85–122, 452–487. The guide
talks only about files left on disk. A player can pay stock gold for a local key, store
loot in a plugin-local REFR and save in a new room. Without the plugin the key, door,
storage reference or room no longer resolves. Reusing an Oblivion.esm CELL does not
preserve a plugin-local chest. The lighthouse and manor sign scripts remove 25,000
or 40,000 before adding local keys. No refund or evacuation is evident in those scripts.
Do not promise a safe off/on round trip. Explain leaving the cell, moving property and
keeping the pre-change save before removal or switching to Fixed. Test a new save
outside and one inside, with tracked items and funds, then switch off, re-save, restore
and compare. For upgrade from f17 use a separate control with the same old funds,
quests, spell list, inventory and player location. New overrides need their own checks.

## Medium · access, records and checks

### M1 · A ship key in every copy of a barrel

**Fixed in d7dc2e4, verified offline.** tools/pack050/suburbs.py lines 86–95, 298–305 and 356–389
at 11e3eb9. Count CNTO of private base 00772B, ShipKeyAnvilPC 004E8B once. Resolve
active REFR bases. There are 23 instances, including 19 exterior references without
direct XOWN or XLOC. Example 0074AD at (98167, -147022, 37). The other typed use
is XLOC on 004E89 at (-201349, -35910, 194). Its interior end 004EE2 has faction
0738D5 ClarabellaPirates. These copies bypass the scarcity of a locked ship.
They do not open the two purchased houses. Check the intended single source and
the exterior barrels before and after respawn. Reread lines 474–499 on both languages.
Only 004E8A at (-201619, -35743, 373) now uses the non-refilling 00772B with one key.

### M2 · Missing enable parent

**Fixed in d7dc2e4, verified offline.** tools/pack050/suburbs.py lines 170–194 and 270–281.
OuterSuburbs_AIO.esp REFR 004B9D (Bellows01, base 010599) has XESP f44b000201000000
pointing to private 004BF4. The parent is absent from the complete resolved order.
Check visibility of the bellows and compare the linked activation state at the site.
An XTEL-only scan cannot cover XESP. Exclude the special player reference 000014.
Reread lines 499–503, the invalid parent is gone and the bellows remain at
(-90424, 100587, 16931). Confirm placement on the ground.

### M3 · Required audit aborts before checking the suburb

**Fixed in d7dc2e4, verified offline.** tools/pack050/place_audit.py lines 28, 86–87, 120–123.
Running the reader on the d2 OuterSuburbs_AIO.esp with f17 as baseline exits 1 on
NAME lookup. Deleted 06DDF3 and 0A70F1 have flag 20 and no fields. Separately, a direct
size check of all remaining base DATA fields finds five LIGH records of 24 bytes used
by 16 active placements. Example 00688F → 18AFA8. Reading four price bytes at offset
24 needs at least 28. Test both failures separately, then require a complete scan of the
actual plugin. A missed balance problem is the player risk, not a game crash in this tool.
Reran the new CLI on the same d2 plugin. Exit 0, five price-absent entries and
004B9D → 004BF4 detected. See the revised reader at lines 73–91, 107 and 153–157.

## High · changes in the stage adapter since d3

### H4 · List writes on the wrong thread and a lost transition

**Corrected in 4d15dab, merged into c21eb6b. Still needs live timing evidence.**
ac11c37 tools/pack050/wild21_stage.lua lines 10–30 calls the DLL on the UE game
thread. In wild21_stage.cpp lines 141–150 that thread walks the TES registry and
writes encounter lists. See SDK 39 msprsdk.h lines 119, 139, 144 for thread separation.
Neither a game crash nor a specific race was observed. The player risk is the first
encounter after a door, load, map transition or sleep using inconsistent weights.
The new adapter schedules a one-shot TES tick. Only onTES goes through transition
to refresh, lines 164–184. I checked the export MsprSdkGetApi in d3 hid.dll.
No stored game object pointer crosses into the next request.

The first revised Lua dispatcher still dropped ClientRestart between a completed
TES update and receiving its result. My injected event order gave one update,
expected stage 2, actual stage 0, queue empty. A third event was needed.
The accepted Lua file, lines 13–28, distinguishes already sent work and retains
one deferred event. The same test now gives two updates, stage 2 and zero pending.
The native fixture exercises rejection, stale callback after cancellation, repeat
and success. Check that the **first** actual wilderness roll uses the expected stage
on old saves, stage changes and reverse loading. Check a timeout and the next
transition. A successful scheduled request alone does not establish that timing.

### H5 · Two selector nodes sharing one address

**Corrected in 4d15dab.** ac11c37 wild21_stage.cpp lines 130–135 validated only the
entries selected to change. In the 42-rule fixture set nodes[0][90].item equal to
nodes[0][0].item before switching from one to eight guests. The unchanged alias
escaped validation. The adapter returned 294 changes, first list actually had 9
guest slots and the next update returned −7. The result was a broken probability
and failure to update at later transitions. This is a damaged-input test.
The new lines 92–95, 119–120 and 137–143 sort all 4,200 addresses and reject any
duplicate before writes. The updated test_wild21_stage.cpp lines 169–178 cover
aliases in the same list and across lists. I compiled and ran it in isolated memory
with the actual 42 rules. Cycle 1/4/8/4/2 → 1 → 8 and nine refusals passed.
The copied sources and the merged ones matched after normalizing CRLF.

### H6 · Story and AI state after uninstall

30 December 2026, 19:39 Minsk · **Closed by [owner decision](../../../PROJECT_HISTORY.md#after-uninstall), rule 63.7.** The pack supports removal. Continuing a playthrough made with the pack after its removal is outside support, verification and repair. Keep the launcher removal and file integrity checks. The earlier recommendation below is superseded for off-pack saves. [d20 evidence](../../../testcases/reports/2026-12-30_coord49.md#review-follow-up).

**Historical review, 27 December.** wild21_steps.py lines 230–235 and wildlife.py lines 99–114,
244–253 and the generated records in d3. The gate quests MQ03, MQ06, MQ15 have no
new overriding QUST here. The original OblivionGateRandomScript 084B06 variable
IDs 1, 4, 3, 5, 6, 7 remain, followed by new IDs 8–11. That protects old variables
on update. The winning script still changes MQ00.openGates, maxOpenGates,
randomGateChance and allowGatesToReopen. A local KrinikVictoryGateCount is the
source of a write to the stock quest. An absent mod cannot run its cleanup. Take a
snapshot of this stock state and a closed site before adding, after the victory
threshold, after an off-pack save, and again on return. Do not equate loss of the
private counter with a proven engine reset of MQ00.

Animal reactions 000800/000801 on 4 prey and 6 predator templates apply ModAV to
Aggression and Confidence and keep their compensating deltas in script variables.
The source has restoration on load and death while installed. Verify a save made
mid-reaction and a reload without the two scripts on a copy. Check ordinary deer
and bears for lasting aggression. Also verify the actual staff in the player's bag
during a goblin theft roll. The recurring script moves stock totems. Scene checks
must establish what happens if one is already held.

## Medium · winning data and product documentation

### M4 · Ghosts replaces protected data beyond its new actors

30 December 2026 · [Source correction](review_060_quality_p_2.md) and [all four d20 Full variants](../../../testcases/reports/2026-12-30_coord49.md#review-follow-up). The two UORP losses documented below for d3 no longer occur in these d20 records. The original list has ten level-one entries. The separate sword remains a changed record. No live drop or recharge claim.

**Open decision, raised with wild21 and coordinator 23.** ac11c37 wildlife.py lines
265–268, wild21_steps.py lines 249–254, researches/NEW_wild21.md lines 73–79.
The lich blood fields are retained and DARK 03ABF5 is stripped. This leaves:

- Ghosts wins LVLI 03FAEC over UORP. The nine level-1 weapon entries become ten
  with thresholds 5, 13, 16 and 25. Four winning consumers include SummonSkeleton4Champion,
  CreatureSkeleton4Champion, FightersGuildInfinitum 0015B6 and MagesGuildInfinitum
  001E0C. Compare the four users' low-level weapon rolls, including a level below 5.
  No entry is eligible at levels 1–4 by those thresholds. Check actual actor level
  as well as hero level. Prefer the verified UORP list if this change is unintended.
- SummonSkeleton2Guardian 0C8BD0 ACBS starts 0x1054 in UORP and 0x1044 in
  Ghosts, losing 0x10. Inspect that summon and retain the upstream bit unless an
  explicit exception applies. No claim about its visible effect from this bit alone.
- KOMP_ChargeX2 TestQASword2 0338A1 had ANAM 200 and enchantment 0338A0.
  Ghosts turns the same base into RevenantSword with 300 and 0018CB. Two new
  weapon lists and the old TestQAEnchanted chest refer to it. Inspect the revenant
  drop and its recharge. This is lower priority than 03FAEC, no ordinary vanilla
  user was identified. Check the balance against the charge policy.
- 0052B5 remains 1000 from Leveled Creature Diversity through both ORWO plugins.
  Six shamans still link to Staves. The resolved ACBS first byte changes C4 → CC.
  The two deer retain the patched script. These controls are not conflicts.

### M5 · The draft guide lags the actual set

**Attribution corrected, generated chapters still open.** owners.py lines 15–44
reported two missing owners on d3 using 1cafa40 and the pre-fix private map.
4d15dab owners.json lines 233–234 and public 6013c3c mods.json lines 883–890
now associate KrinikOblivionNPCManager and KrinikWildlifeStages with 309.
The same owners.py list run now exits 0. Public chapters.json lines 2, 494, 1007
still declare version 0.5.0 and 171/162 mods. At 6013c3c the 184 distinct rows
give 175 in English with original voices under readme_mods.py lines 73–77.
readme_builds.py fails on the missing KrinikOblivionDeleteSpells row and
readme_mods.py line 91 refuses the mismatch. These are draft release blockers,
not a reason to run d3. Update chapters and both README tables after final integration,
then verify the rendered guide delivered in the pack, including the save warning in H3.

## 46j coverage and cost · d3 and subsequent fixes

d3 SHA-256 4e5b52394557b7f2d1f5100f8190cfce0763e7e392a06bb3b1e9fce11e604fc6.
The home correction d7dc2e4 was merged at a84247e. Wildlife 4d15dab was merged at
c21eb6b and guide 6013c3c. No edits to those branches by the reviewer.

**Balance.** Rebuilt the pre-46j urban ESP bodies in memory. Both matched d2 EN/RU.
Replayed 11e3eb9 then compared the result with d3. 124 placed references removed in
Outer Suburbs, 79 in Empire Heart. The original light patches still matched. Examples
no longer present include enchanting and spellmaking stations 0052BC/D and 004C35,
Empire Heart 004D6B, DLC06FirstMateChest 00382B and the quest chest 0021E0.
Outer Suburbs removed 11,687 surplus coins, altered five stocks, six NPC inventory
rows and three purses. Empire Heart removed a fixed ring. ARMO 00772A and WEAP
00771A have no surviving direct placement or inventory user in the checked content.
Agni has 50 gold. The lodge keeper has 400 and a normal vendor chest. Check that
006000 with a bookseller chest and zero ACBS gold can trade as intended. A zero
record value alone cannot establish barter behavior.

The three smaller places are static additions in tools/pack050/places.py lines 46–73.
Pell's Gate has an ordinary iron axe. The isle has a single topaz. The gardens have
two flawed pearls and one sapphire, no stack multiplier. Wither's Lodge keeps its
ordinary fur helmet, no directly placed soul gem or crafting station. I found no
new direct grand or black gem, sigil stone, enchanted gear, quest reward or free
crafting altar left in the six place rows. Two novice scrolls in Empire Heart are
preexisting owned game references. The Arkay altar is religious. The seven nature
rows affect encounters, abilities, loot lists, scripts and markers rather than offering
free crafting stations. 309 contributes 107 LVLC only. This placement and CNTO check
does not exhaust every runtime leveled drop, ownership condition, theft, or restock.
Check the barred doors and seller inventories in the game before accepting 46j.

**Order.** All four Full variants append the same 18 plugins after the f17 prefix,
nature first, then three places, lodge, Outer Suburbs, Empire Heart and two lighting
patches. Actual Plugins.txt agreed with each catalogue and each master preceded
its dependent. Checked 48 distinct changed payload digests, no duplicated artifact
paths. On the English winners, 30,655 typed links from the new chain were checked
against the available definitions and their removed targets. Only the bellows XESP
was missing. The special player reference 000014 is excluded. No unresolved placed
base. This is not a full bytecode or condition parser. Each of four Fixed variants
differs from f17 only in version.png, no new plugins, wildlife script or stage DLL.
The 18 ESPs match the repaired urban replay, the capped wildlife records and the
initial 309 selector output. Keep the 0.5.1 baseline check above.

**Texts.** Both d3 small Full containers added 237 keys, 21 room links among them,
with zero prior key changes or deletions. The 186 referenced generated LOC_* keys
found by the review pattern all had entries. No empty additions or unexpected
Cyrillic in English. RU non-path additions had Cyrillic. Compare visible labels,
purchase messages and NPC dialogue after loading. Archive presence is not rendering.

**Frame budget.** Replayed wild21_density.py lines 40–102 and 200–213 over the actual
list deltas and all five 309 stages. The 1,651 affected outdoor points include 34
conditional parents. For 38 roots at 28 positive thresholds, zero violations of
the agreed per-point maximum. At level 30 and radius 4,096 around (81152,72032)
the aquatic peak went 10 → 58 → 10 for f17, d2, d3. At (−89183,60780) and
(−160999,9957) the land peak was 12 → 24 → 16. Expected counts under uniform
eligible draws at the first phase are 5.333 versus 8.186, a 53.5% increase even
with the peak cap. The cap bounds maxima. Do not equate it with a cap on average
load. The combined towns and places introduce another 39 outdoor actor/encounter
points and remove two stock encounters. Measure their combined scene, especially
the capital docks, in addition to the wildlife-only circles. Check the first
streaming spike and the return. The ten animal scripts still enter GameMode and
check the in-game clock before expensive LOS and detection work. Pause, time scale
and dense packs matter. The new stage callback measured 275.55 microseconds per
no-change update on 42 synthetic lists, no standing frame loop. No FPS measured.

**Live order.** Use disposable saves, stay still at least 30 seconds after each load
or placement. Check first draw and return at the shore, land and docks, then a late
save and an early save in the same process, fast travel, sleep, and two transitions
before the prior report. Check all 42 selector weights at MQ03/MQ06/MQ15/MQ16.
Repeat the home storage, merchant, totem, spell and removal cases above. Compare
save bytes, load time and actor counts with the same route on the final 0.5.1.
The review does not certify the game, live costs or a lossless uninstall.

## Creator and link cross-check

I matched the IDs and creator credits to the Nexus pages and the KUMM intake cards.
Public docs/guide/mods.json at 6013c3c, each line starts the corresponding row.
Uploader display names can differ from creator names, for example GeraldMods and Gerald.

| Line | Nexus | Creator |
| ---: | --- | --- |
| 673 | [Pell's Gate](https://www.nexusmods.com/oblivionremastered/mods/3876) | monkeyangie |
| 683 | [Elven Gardens](https://www.nexusmods.com/oblivionremastered/mods/4043) | mistressmiaura |
| 843 | [ORWO](https://www.nexusmods.com/oblivionremastered/mods/2207) | Maddensterror02 |
| 853 | [Ghosts and Spirits](https://www.nexusmods.com/oblivionremastered/mods/4028) | Maddensterror02 |
| 863 | [Dangerous Waters](https://www.nexusmods.com/oblivionremastered/mods/4173) | masoelcaveman |
| 873 | [Animal behavior](https://www.nexusmods.com/oblivionremastered/mods/2228) | Regret |
| 883 | [Better Oblivion Crisis](https://www.nexusmods.com/oblivionremastered/mods/309) | Arx Vallium |
| 893 | [Max Possible Oblivion Gates](https://www.nexusmods.com/oblivionremastered/mods/4040) | Yofigi |
| 903 | [Enhanced Goblin Wars](https://www.nexusmods.com/oblivionremastered/mods/2973) | NaiadGirl |
| 913 | [Empire Heart](https://www.nexusmods.com/oblivionremastered/mods/4405) | Drommerenn |
| 923 | [Outer Suburbs](https://www.nexusmods.com/oblivionremastered/mods/4497) | Skullzy |
| 933 | [Wither's Lodge](https://www.nexusmods.com/oblivionremastered/mods/1797) | WitherAwayyy |
| 943 | [Imperial City Isle](https://www.nexusmods.com/oblivionremastered/mods/2892) | Gerald |

Follow-up from wild21 at 16:49. The author also reports the Spriggan 01E64B
mask 1800 and Knights faction 000CEA, and doe 031550 ranks. Treat these and the
two UORP exceptions in M4 as pending a fresh winner comparison. No acceptance
of fixes in a future candidate is implied.
