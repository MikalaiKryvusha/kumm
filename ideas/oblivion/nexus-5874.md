# Welkynd and Varla Stone Sound Restoration

> **Created:** 2026-12-23 · **Parent:** [KOMP mod intake](README.md)
> **Status:** read on 23 December 2026 by the seat main050, never started. [AI] Advice: take it as it is, Full only. [/AI] **Decided:** 21:24 «5874, звук камней - берем».

[OWNER] 23 December 2026 Minsk · 21:15 «хочется взять»

**Source:** [Nexus 5874](https://www.nexusmods.com/oblivionremastered/mods/5874), ArcaneUniversityDropout, version 1, file 24614, 3 KB, 13 December 2026. No comments, no bugs.

**What a player gets.** Welkynd and Varla stones sound again when used. In the remaster the first is silent and the second plays the sound of a dropped item.

- **Conflicts.** One OBSE plugin, `StoneUseSound.dll`, Full has the OBSE loader already. No file of the pack has this name. Whether another library of the pack changes the same function `exe+0x66DC400` was not compared yet.
- **Adaptation.** None. It compares 104 bytes at 15 places before it changes anything, all 104 stand in our exe, read with `.work/team050/stone2.py` without running it.
- **Localisation.** No text.
- **Quality.** 6.6 KB, no timer, no file but its own log beside the plugin. If the code differs it changes nothing.

**Open.** One run: use a Welkynd stone, a Varla stone, drop one, the log line «OK».
