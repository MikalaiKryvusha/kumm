# 0.6.0 independent wildlife follow-up

27 December 2026 Minsk · quality_p / 8988c6c1 · [NOT-TESTED] in game
[Prior review](review_060.md) · [Plan 189](../../../../OblivionRemastered/plans/189_EPIC_next_versions.md)
[Merge](../../ft_060_places/tools/pack050/wildlife.py) 2aefa46 includes 866c444. Only the source and local copies are in scope.

**Correction to M4 in review_060.md.** Direct field read of 03FAEC in c3 UORP
7a98b9e99d6b gives ten LVLO rows at level 1, not nine. Five 025226, two 035DCF,
one each 035E61, 035E68 and 03E4D2. Compare multiplicities as well as IDs.
The previous report is preserved as the earlier handover.

**Verdict · source replay verified with caveats.** I found no remaining loss of UORP edits
in the four requested records. This does not certify a new 0.6.0 payload. The earlier d3
still fails both checks below. Keep it out of the game.

| Oblivion.esm ID | Evidence | Replayed winner |
| --- | --- | --- |
| 03FAEC | Stock has ten entries at 15. UORP lowers them to 1. Ghosts and d3 give 5×7, 13, 16, 25. At levels 1/4/5 this admits 0/0/7 entries by threshold. | Ghosts has 10/10/10 eligible rows with all counts, identity multiplicities, LVLD and LVLF matching UORP. The sequence of weapon identities follows Ghosts. |
| 0C8BD0 | Stock, Ghosts and d3 have ACBS 1044. UORP has 1054. | Ghosts restores 1054. All ACBS bytes after flags and all DATA bytes match Ghosts. |
| 01E64B | Stock 0340, ORWO and d3 0240, UORP 1A40. d3 lost Knights.esp 000CEA. | ORWO restores 1A40 and Knights:000CEA rank 0. SNAM slot 0A in UORP becomes 01 in ORWO. Both resolve to the same FACT. DATA and the rest of ACBS are retained. |
| 031550 | Stock and UORP both have rank 0 for 000013 and 05D556. Original ORWO has signed rank −1 for both. | KrinikWorldCompatibility keeps both −1 ranks and resolves SCRI to UORP 009C71. The rank difference originates in ORWO. No decision on gameplay intent. |
| 03154F control | Buck ranks are both 0 throughout. | Same winning plugin and resolved UORP script as the doe. |

## Checks and boundaries

- [x] Used the pinned small plugin members for 2207 and 4028, .work/team21/stock and hash-checked
  plugin payloads. Read tags, levels, counts, flags, factions and scripts independently of the
  author's test. Code sites in tools/pack050/wildlife.py lines 145–155, 245–285 and 321–365.
- [x] Replayed prepare for orwo then ghosts on each of four Full orders. Followed the three
  resulting ESPs with the remaining fifteen d3 plugins in their original order. Compared each
  actual d3 winner separately. No new pack was composed. All four Fixed orders exclude the
  three plugins. The inputs c3 (4efc80ca38f3) and c4 (9603b3d3feb5) have equal plugin orders
  and plugin catalogue entries across eight profiles. Their artifact delta is the three
  DisplayDateTimeLocation files absent in c4. Neither catalogue is assumed final.
- [x] Eight Full replays gave identical SHA-256 prefixes ac37033870b4 for ORWO,
  7b0a081422de for KrinikWorldCompatibility and 33e1a2d44742 for Ghosts.
  A substituted later provider on 01E64B or 03FAEC was refused. Clean retry returned the
  same bytes. Source lookup only, no claim of actual spawns, rolls, hostility or quest effects.
- [x] SyncMap control at 17:08:39 Minsk. The unchanged c4/c3 pairs give 0/0 changed entries,
  exit 0. The d3/c4 comparison fails all four Full variants, exit 1. Three missing bindings
  (LittleLocations 00762D, 0152F1 and UORP 0016B2) and five invalid rows
  (DarkBrotherhoodInfinitum 002454 and LittleLocations 008412, 008413, 008414, 0091C3).
  Do not infer this from the 253/286 total, which includes inherited cases. d3 still has
  DeleteSpells 35231b4c1f90 and SmartSoulGems 45546cb77129 against c4 52c907f5ad3f and
  150ddc42a6ca, respectively.
- [x] Negative candidate control at 17:09:04. Passing actual d3 as the candidate fails
  immediately on the expected all-ones 03FAEC threshold assertion. No game or install access.

## Reproduction from KUMM

[Read-only comparator](uorp_quality_p_2.py). First two replays 17:08:10 and 17:08:20 Minsk.
Replace c4 and d3 with the confirmed base and next candidate for the two final checks.
The script uses d3 as a fixed negative reference and expects the same base plugin order.
If that order changes, inspect the change before reusing this script.

```powershell
python -B -X utf8 .work/team21/quality_p/uorp_quality_p_2.py
python -B -X utf8 .work/team21/quality_p/uorp_quality_p_2.py --base .work/komp051/c4
python -B -X utf8 .work/team21/quality_p/uorp_quality_p_2.py --base .work/komp051/c4 --candidate .work/komp051/d3
python -B -X utf8 .work/ft_060_places/tools/pack050/sync_map_check.py .work/komp051/d3 --base .work/komp051/c4 --assets .work/komp112/assets.txt
```

Hygiene: source comparison and negative controls. Functional run: NONE.
- [ ] Check the actual new payload and SyncMap against confirmed final 0.5.1 when supplied. No live verification.

EXP-0640. Verify the archive identity by digest. EXP-0906. Examine what persists in a player's save.
AUTH: user said "Все отчёты и коммиты теперь напрямую с ним."
