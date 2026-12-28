# 325 · Settlement furniture inherits Thieves Guild actions

**Status** Open, high release risk. Full d8, all four language and voice variants. Static data, no confirmed live activation.

## Evidence

Five new references use original quest containers. The activation script refers to an original quest object even when it runs on another placed copy. The stock and AltarESPMain extracts include the winning script and its form references. The full audit used 13 master extracts, 954 container IDs and 18,624 placed or merchant IDs with their overrides.

| Settlement references | Script in the winning template | Risk to check |
|---|---|---|
| OuterSuburbs_AIO 004F47 and LI_EmpireHeart 002138 | 01E111 | Activating with one diary may move it into the original Methredhel chest |
| OuterSuburbs_AIO 006709, 004F14 and LI_EmpireHeart 0030BC | 12F6D8 | An active TG03Elven and one bust may move the bust to the original cupboard and advance the quest to 60 |

## Reproduction and correction

Recheck the shipped data on copies. For the live test use separate protected heroes before and during each quest. Inspect the original reference along with each accessible new one. Record item counts on both sides, stage, prompt, ownership and actor identity before and after each interaction. Never advance an owner's quest as a probe.

The candidate in .work/coord30/vault30/quest_furniture.patch gives just the five copies their own templates. Preserve the original quest objects and scripts. Retain the meshes, sounds, contents, ownership, keys, locks, transforms, activation and SyncMap. The coordinator replayed questfix_check.py against d8 copies. Five groups passed and the resulting mapping counts were 68 and 25. No change has entered installed d8. Review the composer, retry controls, build and run the live tests before accepting.
