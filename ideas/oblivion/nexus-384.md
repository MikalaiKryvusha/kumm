# Alternative Sprint

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «хочу» · «сначала смотрим, брать/не брать решим отдельно». [AI] Proposed for 0.4.8. A look in the game first, whether it is taken is decided apart. [/AI] [Issue 15](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/15), closed when a pack holds it.

[AI] 2026-12-13 · [Decisions](../../../OblivionRemastered/plans/96_mod_queue.md). Approved 13 December 13:19, Closed Palms, supersedes earlier rejection. Comments mention staff animation and visual arm problems. [Discussion](https://www.nexusmods.com/oblivionremastered/mods/384?tab=posts). Comment coverage is partial, no complete transcript.

**Created:** 2026-12-10 ? **Parent:** [KOMP mod intake](README.md) ? **Status:** 🟢 approved for Full 0.5.0, Closed Palms 1.2.2b. [OWNER] 26 December 2026 20:25 Minsk · «Бег отсмотрел, нравится.» In the combined candidate b1866ce84ae0, not in the installed t24. The withdrawal of batch 3 in December is superseded
**Outbound:** Effect, compatibility and integration evidence for this mod.

**Source:** [Nexus Mods 384](https://www.nexusmods.com/oblivionremastered/mods/384) ? [owner brief](28_oblivion_krinik_additional_mod_candidates.md)

**Author:** miken1ke, from a secondary source: [Sportskeeda, best mods of Oblivion Remastered](https://sportskeeda.com/esports/oblivion-remastered-best-mods), read through a web search on 2026-12-26 20:52 Minsk. The mod's own skeleton is named Mike_HumanoidSkeleton, which fits. The Nexus page answered 403 to an automated read. To be confirmed on the page of the mod before the notes and the guide name him.

**Effect.** Owner brief: Меняет скорость и анимацию спринта. В декабре вариант Closed Palms сняли после прогона. Николай снова вынес мод на рассмотрение.

**Compatibility.** Identify the candidate file and compare the changed records, loose paths and container chunks to the active build. Use the existing catalog evidence as the starting point.

**Integration and remaining work.** Verify the exact version, dependencies and applicable localization. Record any overlap before installing.

**Defects and verification.** Record reproducible defects from the candidate check or later gameplay. Consult the current catalog evidence. [Evidence](../../games/OblivionRemastered/PACK_CANDIDATES.md)

## The trial of 25 December 2026

[AI] The stand is written and passes offline, not run in the game: `tools/pack050/design/sprint_film.py trial`, branch `feature/mods-own-047`, cases S1 to S4 in `.work/team047/QUEUE.md`. The source on the disk is Closed Palms, 6489ba24. Three animations of the third person change, bare hands, one hand and two hands. Length and rate stay near the game: 0.533 s, rate 0.65 for bare hands, 0.7 instead of 0.65 for the other two. Bow, staff and the first person keep the run of the game. The mod brings a skeleton of its own, `Mike_HumanoidSkeleton`, which only these three name. No archive of 0.4.6 has one of the four assets. [/AI]

## Original Nexus description

Nexus API 1.2, retrieved 2026-12-13. External material, local reference only.

    [size=5]Alternative Sprint[/size]

    A simple animation replacer to change up the sprint to something I thought was more fitting.

    [quote][center][b][i]Before[/i]    ﻿   ﻿   [/b][b]   ﻿   ﻿   ﻿   ﻿   ﻿   ﻿   ﻿   ﻿   ﻿﻿   ﻿   ﻿[i]   ﻿After[/i][/b]

    [img]https://staticdelivery.nexusmods.com/mods/7587/images/384/384-1745560635-1930404317.gif[/img]﻿   ﻿[img]https://staticdelivery.nexusmods.com/mods/7587/images/384/384-1745560652-1433564973.gif[/img]﻿[/center][/quote][b]Changes:[/b][list]
    [*]Straighter posture
    [*]Faster cycles
    [*]More stabilized, taking reference from Olympic sprinters
    [/list][b]Installation:
    [/b]Unpack the .zip file into the 'Paks' directory:
    [quote]It should look like this:
    Oblivion Remastered\OblivionRemastered\Content\Paks\~mods\AltSprint\{paks}[/quote]
    To uninstall, simply remove these 6 files:

    [quote]AltSprint_Animations_P.pak
    AltSprint_Animations_P.utoc
    AltSprint_Animations_P.ucas

    AltSprint_Resources_P.pak
    AltSprint_Resources_P.utoc
    AltSprint_Resources_P.ucas[/quote]


    [quote][center][youtube]39zKNpq23jU[/youtube][/center][/quote]
