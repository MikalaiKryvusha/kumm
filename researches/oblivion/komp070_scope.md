# What is known before KOMP 0.7.0 is planned

> **Created:** 2027-01-02 18:14 +03:00, coordinator 80 · **Parent:** [his order of 18:07](../../PROJECT_HISTORY.md#plan-the-070)
> **Status:** rung 1 of /plan-epic, closed by [epic 190](../../../OblivionRemastered/plans/190_EPIC_komp070.md)
> **Outbound:** [epic 176, skills](../../../OblivionRemastered/plans/176_EPIC_skills_without_end.md) · [idea 44, hearing](../../ideas/oblivion/44_sound_goes_through_the_passages.md) · [idea 53, Maslenitsa](../../ideas/oblivion/53_maslenitsa_bonfire.md)

Web pages were read on 2 January 2027. «Seen in search» means that only the excerpt of a search engine was read, the page itself refused (UESP and Nexus answer 403 to programs).

## What he ordered

All of 2 January 2027, his words stand in [PROJECT_HISTORY.md](../../PROJECT_HISTORY.md#order-of-070).

| Order | Time | Part of 0.7.0 |
|---|---|---|
| Bugs of the backlog, and what auditors find that is critical or unpleasant | 17:17 | priority 1 |
| All six schools of magic | 17:17 | priority 2 |
| Mana: dearer with the strength of a spell, cheaper with the skill of its school | 17:22 | inside priority 2 |
| Block, Hand to Hand, Armorer | 17:19 | priority 2, beside magic |
| Hearing of every NPC by one simple system for every place | 17:19 | in the version, its place in the queue is open |
| Steam from the mouth wherever snow lies | 17:59 | a bug, near the top |
| Bonfire of Maslenitsa by the vineyards of Skingrad | 16:55, 17:34 | 0.7.0 or 0.8.0, public before 8 March 2027 |
| Generator of NPCs and quality of things | 16:53 | go on beside it, do not enter |

## How others rank bugs

- **User pain,** Danc Cook, [Lost Garden](https://lostgarden.com/2008/05/20/improving-bug-triage-with-user-pain/), read: «User Pain = Type * Likelihood * Priority / Max Possible Score», type 1 to 7 with 7 for a crash or lost data, likelihood 1 to 5 with 5 for all users, priority 1 to 5. Unity has written that it tracks bugs this way, the page is gone, seen in search.
- Severity is what a bug does to the player, priority is what it does to the schedule, two separate numbers, [Modern Game Testing](https://packtpub.com/en-gr/product/modern-game-testing-9781803244402/chapter/chapter-8-i-thought-i-fixed-that-how-to-write-efficient-bug-reports-10/section/severity-versus-priority-ch10lvl1sec49), seen in search. The effort of a repair never changes the severity, [Bugnet](https://bugnet.io/blog/best-practices-for-a-bug-severity-system), seen in search.
- **For us:** one list sorted by this number, «he named it himself» is the highest priority, and house rule 63 stays the gate: only a crash, a lost thing or a blocked quest holds a release.

## Magic

- The game of 2006: cost = base × (1.4 − 0.012 × min(skill, 100)), Luck shifts the skill before the formula, [UESP, Leveled Spells](https://en.uesp.net/wiki/Oblivion:Leveled_Spells) and [the Construction Set wiki](https://cs.uesp.net/wiki/FMagicCasterSkillCostBase), seen in search. That gives 140 % at 0 and 20 % at 100, the same ends as the sketch in epic 176.
- **Nobody has published the formula of the remaster.** UESP lists changes of experience and ranks alone. So it is read in our executable before any graph is called true.
- Experience of a cast, [UESP, Remastered Leveling](https://app.uesp.net/wiki/Oblivion:Remastered_Leveling), read: «( ( SpellBaseCost * [School]ExpCastMult ) / 0.75 ) + ( [School]UseValue / 1.5 )», a spell without a cost brings 0. **A cheaper spell must not bring less experience:** the formula asks for the base cost, whether our change touches it has to be read.
- Our own numbers: `fMagicCasterSkillCostBase` 0.2 and `…Mult` 1.2 in Full. SkillScalarUncapper (1846) lifts the limit of 100, by its line a spell would be free at 117.

## Block, Hand to Hand, Armorer

- Remaster, UESP, read: blocking takes 25, 50 and 75 % less stamina at the ranks Journeyman, Expert, Master. Fists take stamina equal to 50, 75 and 100 % of the damage. Hammers last twice as long at Journeyman and never break at Master.
- Block holds back 1 % a point with a shield and 0.5 % with a weapon, nothing more above 100, seen in search, [UESP, Block](https://en.uesp.net/wiki/Oblivion:Block).
- **These ranks are steps.** His choices of 30 December replace steps by smooth laws, so the texts of the perks change with them, in both languages.
- The places in the code of the hammers, 68A29C0 and 68A18E0, and of one press of «Create» stand in [research 201](../../../OblivionRemastered/researches/201_skills_beyond_100.md).

## Hearing

- Hitman, [GDC 2015](https://twvideo01.ubm-us.net/o1/vault/gdceurope2015/Boev_Stepan_Sound%20Propagation%20in.pdf), seen in search: rooms are nodes, openings are edges, about 275 rooms and 800 openings in a level, one walk through the graph for a sound. A later paper names a price of 1 ms in every frame and up to half a core for that system, seen in search.
- A bare radius «tends to produce unconvincing NPC behavior», a patent on cue-based acoustics, seen in search. That is what the pack has today: 14 metres through rock.
- Our two studies stand in .work/ft_060_combat/researches, NEW_sound_routes.md and NEW_alarm_distance.md, and [the page for KRINIK](ue5_sound_paths_ru.md). Two places in the code choose the listeners, a late check cannot bring back one the first has dropped.
- **For us:** asked once for a sound and never in a frame. 1 ms is the budget of all our mods together, so the graph of a place has to be made before the sound comes.

## A model of our own

- The game is Unreal 5.3, modders replace meshes and textures of the game, [Nexus forum](https://forums.nexusmods.com/topic/13513653-gathering-information-about-converting-mods-to-be-workable-in-remaster), seen in search. Whether a new mesh that replaces nothing shows itself was found nowhere.
- Our mods already bring new objects that use meshes of the game, by the lists of TesSyncMapInjector. So a bonfire out of things of the game is possible today, an effigy and buns of our own wait for the answer.

## The load that never ends

- The cause is known in parts, [bug 202](../../bugs/202_komp_load_hang.md): the driver of NVIDIA falls while a shader is prepared, the game opens a window about video memory that nobody sees, and the load waits for it. LTSharpe wrote on 26 December 2026 in [issue 125](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/125) that the error behind the window is not repaired in 2.1.0.
- Players name the same window in many threads, advice ranges from an empty shader cache to an older driver, [Steam](https://steamcommunity.com/app/2623190/discussions/0/604154270792578682), seen in search, nothing of it proven.

## What follows for the epic

1. The bugs are 22 rows and no longer 33: documents about our own stand, the launcher, the generator and a thing he has put off leave the list of the version.
2. Magic and the three skills begin with reading, which needs neither the game nor the screen, so it goes on beside the bugs.
3. Hearing is the only part whose design is open. It begins with a scheme and one experiment that changes nothing in the game.
4. The bonfire is the only part with a day that cannot move. Its first question, a model of our own, is small and comes early.
5. Every part can leave the version alone. So each has its own gate, and none waits for another.

## Open for KRINIK

- The ranked list of bugs, his look and his changes.
- What leaves for 0.8.0 if Maslenitsa comes nearer than the rest is ready. Proposed: the hearing.
- The curves of magic and of the three skills, by graphs, before code.
