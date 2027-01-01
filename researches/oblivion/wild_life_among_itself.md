# Wildlife among themselves · D44 field study

1 January 2027, Minsk · [Owner brief and acceptance](../../ideas/oblivion/46_wild_life_among_itself.md) · [Existing player behaviour](krinik_ai.md) · [Russian decision sheet](../../reports/komp_wild_life_ru.md). Research for a later version. No AI, plugin, save or game change. The rates below are proposals. KRINIK decides.

## Decision in brief

Start with wolves and mountain lions pursuing ordinary wild deer, one decision per encounter. A frightened deer can get away. Keep a passing animal, defence of young, feeding on a carcass and pursuit of living prey separate. Preserve the player's first contact, quest actors, mounts, farms and the contents of every corpse. Compare a rare hunt and a guaranteed demonstration before tuning anything.

The main design risk is **opportunity**. At a 20 m radius only 26 of 1,175 sampled land centres even have a possible wolf and ordinary deer combination at the initial draw. A patrol can bring them together later. Increasing every animal's aggression would change the player encounter and would do little for separated spawns. Measure opportunities and decisions separately.

## Evidence and population boundary

**[D44]** in every table means the accepted copied KOMP 0.6.0 catalogue `ff3f2a6ac6df6a346380eea30353541441cea4199d040f1532145ebf24f61056`, Oblivion Remastered 1.512.105.0, private pack ad3dcdc. I ran a read-only Python extraction on the four Full load orders under `.work/komp051/d44`, with archived stock data in `.work/team21/stock`. [The comparison record](../../.work/ft_creature_generator/testcases/reports/2027-01-01_gen64.md#d44-input-for-the-passive-operator) covers the order hashes. Fixed is outside this behaviour proposal.

| Full text and voice | Listed plugins | SHA-256 prefix of the ordered inputs, including Plugins.txt | Result |
|---|---:|---|---|
| EN original | 111 | 40b4d6c985a0 | [D44] reference rows |
| EN SynthVoiceRu | 112 | 75927dcd6d18 | [D44] same animal inputs |
| RU original | 114 | c2aee2dc3198 | [D44] LittleLocationsRU wins Vainglory's horse |
| RU SynthVoiceRu | 115 | 828dd40a54fb | [D44] same RU exception |

1. Read each profile's own Plugins.txt, check the ordered list and the payload hashes. Resolve record headers and links against each file's masters using `tools/pack050/plugin_file.py`. Use `place_audit.py` for the enclosing world. Replace earlier records by their last override, honor deletion, retain repeated list entries. The reference method is [wild21_density.py](../../.work/ft_060_d16/tools/pack050/wild21_density.py). For the broad placement count omit initially disabled references (0x0800). Retain persistent references (0x0400).
2. Found **1,080 winning CREA records, 847 LVLC lists**. Read the skeleton path in MODL and check unusual records against NIFZ body parts, FULL in ST_FullNames, CNTO items and the nested lists. The 10 animal model folders are horse 99, dog 46, rat 24, sheep 19, bear 16, mountainlion 14, slaughterfish 11, deer 8, boar 8 and mudcrab 8. Their 253 records include pets, corpses, named and scripted variants. Another 67 animal-like fantasy records use elytra 35, murkdweller 17, baliwog 10 and landdreugh 5. All 320 appear in the ledger. The other 760 records cover humanoid factions, undead, Daedra, bosses, magical plants, fantasy monsters and five empty model templates. No ecology is inferred for them. The 27 rows below are a reporting set of recurring templates, **not an eligibility flag**.
3. Reconcile aliases. `000ADA` is Trophy Buck despite a boar skeleton, with antlers, deer skin, venison and trophy hide. `037669` is Snow Wolf despite TestCreaturesDogSkeleton and dog parts. Test and TG09 in an editor ID do not prove a dormant record. The water add-on creates its own local 0800–0802. Never collapse an ID to its low 24 bits across files.
4. For each CREA read the first two AIDT bytes in order, signed byte 4 of each SNAM after its four-byte form link, SCRI, ACBS, PKID and CNTO. Read FACT XNAM as a directed form and signed 32-bit modifier. Compare per form across all four variants. Actor ID, AI pair, affiliations, script, inventory and simple placement counts agree for the study set. For the wider ledger the only winner change was LittleLocations.esp 006E6C in RU. Faction reaction data and the density results were equal. The ledger reports the EN original owner for that row.

5. Cross-check the rendered ledger through the separate whole-file walker in plugin_file.py. I compared the saved editor ID, source, model directory, AI pair, signed faction ranks and attached script against the winners and resolved each XNAM again. All 320 detailed animal rows and 66 faction rows matched. The placement and expectation figures remain static estimates.

## Predator, prey and defence

Ecology sources consulted 1 January 2027. A real animal is an analogy for a game template. Seasons, densities and species differ between ecosystems. Feeding evidence does not establish a Cyrodiil encounter rate. Every transfer to a game species, especially a fantasy creature, is a **design hypothesis**.

| D44 actor or family | Living prey and foraging | Company, young and territory | Consequence for the design and evidence |
|---|---|---|---|
| Wolf, Timber Wolf, Snow Wolf | Deer are plausible prey. Packs can hunt large ungulates. Boar piglets are more plausible than a full-grown trophy boar. Carrion also matters. | Packs defend territory, carcasses and pups. Individuals can switch to solitary hunting of smaller prey. Season and prey vulnerability matter. | One group choice. Allow failed pursuits. All three coats sharing the same diet is a hypothesis. [Yellowstone wolf ecology](https://home.nps.gov/yell/learn/nature/wolf.htm), [seasonal hunting study](https://www.nature.com/articles/s42003-023-05419-4), [wild boar prey selection](https://www.sciencedirect.com/science/article/pii/S2351989416301160). |
| Mountain Lion | Stalk and ambush deer. Rodents are a secondary possibility. Some populations also take feral horses. | Generally solitary, except for mating and dependent young. A territory is not a warrant to attack every passer-by. | Prefer one short ambush. Exclude horses. [NPS cougar diet](https://www.nps.gov/olym/learn/nature/cougar.htm), [Puma concolor](https://animaldiversity.org/accounts/Puma_concolor/), [Colorado National Monument](https://www.nps.gov/colm/learn/nature/mammals.htm), [horse predation study](https://esajournals.onlinelibrary.wiley.com/doi/10.1002/ecs2.4919). |
| Black Bear | Omnivore. Plants, insects, carrion, very young deer when available. Vulnerability falls after the first weeks. | Usually solitary or a mother with cubs. Avoid most confrontations. | No pursuit of healthy adult deer in the proposed first pass. [Pennsylvania Game Commission](https://www.pa.gov/agencies/pgc/wildlife/discover-pa-wildlife/black-bear), [NPS black bears](https://www.nps.gov/articles/black-bears.htm). |
| Brown Bear | Plants, small mammals, fish, carrion, calves. Food availability affects diet. | Usually solitary outside family groups. Defence near a carcass or young is distinct from feeding. | No pack pursuit. Never appropriate the SQ06 bear family. [Yellowstone bear ecology](https://www.nps.gov/yell/learn/nature/bear.htm), [NPS brown bears](https://www.nps.gov/subjects/bears/brown-bears.htm), [Alaska wildlife guidance](https://www.adfg.alaska.gov/static/species/livingwithwildlife/bears/pdfs/framework_bear_safety_messages_alaska.pdf). |
| Wild Boar and Trophy Boar | Mostly plant food, also eggs, rodents, carrion and occasional small livestock. | Related females and young travel together, sows cooperate in protecting young. Mature males often forage alone. | Two passing boars ignore one another. Defence requires an observed threat. [Animal Diversity Web](https://animaldiversity.org/accounts/Sus_scrofa/), [USDA](https://www.aphis.usda.gov/web/operational-wildlife-activities/feral-swine/identification). |
| Dog, including feral-looking dogs | Some free-ranging dogs scavenge, others take sheep or prey on deer in groups. | Ownership, feeding and social context are decisive. A loose dog is not necessarily feral. | No autonomous hunting until a positively identified wild population exists. [Free-ranging dog diet](https://pmc.ncbi.nlm.nih.gov/articles/PMC5981278/), [Mediterranean deer study](https://doi.org/10.25225/fozo.v65.i2.a8.2016), [livestock evidence](https://link.springer.com/article/10.1007/s10344-023-01740-9). |
| Rat and Field Rat | Omnivores take seeds, snails, insects and small vertebrates. | Shared shelter does not establish cooperative big-game hunting. Nest defence in game would be a hypothesis. | Scavenging only in a proposed later scene. No active pursuit of adult D44 animals. [New Zealand Department of Conservation](https://www.doc.govt.nz/nature/pests-and-threats/animal-pests-and-threats/rats/). |
| Mudcrab, Large, Elder, King | Fantasy animal. Freshwater crabs range from detritus feeders to active insect predators. Small crabs can be prey too. | Individual shoreline foraging and cover use are hypotheses. No support here for packs. | Scavenging or investigating stranded remains only in a later pass. [Freshwater crab feeding study](https://www.jstage.jst.go.jp/article/pbr/7/4/7_159/_article). |
| Slaughterfish, Fry, Slaughterling, Giant | Fantasy animal. An ambush fish such as northern pike takes smaller fish and sometimes crayfish. | Individual submerged ambush is a hypothesis. There is no verified parent relation. | Consider smaller fish only inside one connected water body, with quest and boss exclusions. [NPS northern pike](https://www.nps.gov/miss/learn/nature/northern-pike.htm), [USFWS](https://www.fws.gov/sites/default/files/documents/Ecological-Risk-Screening-Summary-Northern-Pike.pdf). |
| Deer, doe, buck, Trophy Buck | Plant eaters. Wolves and cougars can take deer. Young or impaired prey are vulnerable. | Group vigilance and flight. Hooves and antlers can defend against predators. | Living targets should flee. Exclude scripted hunts and exceptional trophies at first. [Cervus elaphus](https://animaldiversity.org/accounts/Cervus_elaphus/), [Yellowstone](https://home.nps.gov/yell/learn/nature/wolf.htm). |
| Sheep and ram | Grazing livestock. Dogs and wolves can prey on livestock. | Flock movement and flight. Rams can confront rivals. | Protect farms and quest flocks. No ownerless assumption based on the base record. [Ovis aries](https://animaldiversity.org/accounts/Ovis_aries/), [Colorado State University](https://extension.colostate.edu/resource/wolves-and-livestock/). |
| Wild Paint, Bay and Chestnut horses, mounts and other horses | Grazers. Feral horses can be taken by mountain lions. | Herd and foal protection. Flight is the first proposed response. | Protect all mounts and wild horse records. [Equus caballus](https://animaldiversity.org/accounts/Equus_caballus/), [field evidence](https://esajournals.onlinelibrary.wiley.com/doi/10.1002/ecs2.4919). |
| Elytra, scalons, baliwogs, land dreugh and supernatural lookalikes | **Hypothesis only**. No real species identity or documented D44 food chain. | No invented family, nest or prey links. | Preserve original behaviour. [D44] ledger and [scope](../../ideas/oblivion/46_wild_life_among_itself.md). |

No obligatory carrion-only species was established here. An actor assigned scavenging alone in the proposal receives that role for gameplay reasons. A wounded bear or hungry wolf is not identified by a low health or confidence byte. Hunger would need its own observed feeding history.


## What other games tried

Dates are the mod page's original upload or update, or the dated discussion. User comments are individual experiences. They are not verified defects or a vote count.

| Example | What changes | Use here |
|---|---|---|
| Oblivion, [Creatures Alive](https://www.nexusmods.com/oblivion/mods/5251), 30 June 2006, updated 7 January 2008 | XFusion added young, food searches, prey behaviour and changed actor statistics. The author describes an earlier failure in which wolves and lions never hunted and warns about conflicts with scripts and lists. | Test an actual spontaneous pursuit. Check plant and container depletion before introducing eating. Avoid replacing a winning actor script. |
| Oblivion, [Martigen’s Monster Mod](https://www.nexusmods.com/oblivion/mods/17784), listing dated 13 June 2008, updated 13 November 2016, [older description](https://www.moddb.com/mods/martigens-monster/downloads/martigen-s-monster-mod-2-0-1) | Variation within a pack can leave some wolves running after deer and others behind. Speed differences can let prey escape. | [Players, 16–17 March 2020](https://www.reddit.com/r/oblivionmods/comments/fj35fu/) valued optional additions and individual variation and discussed reducing oversized spawns. [A player, 19 June 2019](https://www.reddit.com/r/oblivion/comments/c2l2zz/) wanted denser encounters without much of the added bestiary. Keep the existing D44 population and measure any pressure on paths. |
| Oblivion, [Deer And Their Predators](https://www.nexusmods.com/oblivion/mods/54929?tab=description), 2 March 2025 | Roadside deer markers can draw weak predators. Additional deer-only locations compensate elsewhere. The author limits danger to passing NPCs. | This changes who appears. It does not by itself prove a predator follows a deer. Avoid further pressure on existing road lists. |
| Skyrim SE, [SkyTEST](https://www.nexusmods.com/skyrimspecialedition/mods/1104?file_id=5904), 28 October 2016, updated 20 January 2024, [author notes](https://www.nexusmods.com/skyrimspecialedition/mods/1104?tab=docs) | Scheduled hunting, a food chain, changes in confidence as a pack shrinks and food on successful hunters. The author reports reducing hunt opportunities for balance. | [3 December 2020](https://www.reddit.com/r/skyrimmods/comments/k5s1nr/) describes smaller hostility distances, pack responses and ingredients on grazing deer. [11 September 2023](https://www.reddit.com/r/skyrimmods/comments/16g3yzg/) praises a warning phase and the contrast between lone and grouped wolves while describing a follower attacking during a warning and a cub left beside a dead parent. Exercise companions, death and loss of the leader, and avoid giving both predator and carcass the same meat. |

## D44 hostility and records

The classic Construction Set's [Aggression](https://cs.uesp.net/wiki/Aggression) and [GetShouldAttack](https://cs.uesp.net/wiki/GetShouldAttack) give a **directed hostility test** for an unprovoked actor A considering B. A's current aggression must exceed 5 and exceed A's current disposition towards B. Equality fails. An aggression of 60 crosses a disposition of 59 but not 60. An aggression of 5 alone cannot start that fight. Retaliation, assistance and scripted orders are separate paths. [GetDisposition](https://cs.uesp.net/wiki/GetDisposition) includes current modifiers. GetShouldAttack can vary with distance and cell, and ability to detect and act matters. [Confidence](https://cs.uesp.net/wiki/Confidence) is a willingness to stay in combat. It is not a probability of starting a hunt.

The [faction documentation](https://cs.uesp.net/wiki/Faction) describes precedence for shared memberships and non-additive modifiers toward the player. [GetFactionReaction](https://cs.uesp.net/wiki/GetFactionReaction) is directional. No verified arithmetic here reconstructs Remastered creature-to-creature disposition from XNAM alone. In particular, adding +100 and −50 and calling the result a wolf's disposition would predict a fight unsupported by the observation. Treat the classic test as the working threshold, not a reconstruction of every native branch. Sample both directions, actual rank, detection, GetDisposition, GetShouldAttack, combat target and health at the same time in the first operator run.

**[D44]** CreatureFaction 000013 has self +100 and Prey 05D556 −50. Prey has self +100 and CreatureFaction −50. Common and timber wolves also have VampireFaction 033F53, whose reaction to CreatureFaction is +20, and NDPredators in Knights.esp, with self +100. The mountain lion, normal boar and both bears share CreatureFaction and NDPredators. Dogs have BanditFaction and MarauderFaction, each +20 to CreatureFaction and −100 to the other. See the [directed ledger](#directed-faction-ledger) for every recorded link of these and the other animal factions.

**The two ordinary deer need separate tests.** The buck's two SNAM rank bytes are 00. The doe's are FF, read as signed −1 in both D44 text languages. [SetFactionRank](https://cs.uesp.net/wiki/SetFactionRank) uses −1 for removal at runtime. That is cause to inspect the loaded doe, not proof of what the file loader did. Preserve both bytes. In [the D31 recording, 31 December](../../testcases/reports/2026-12-31_coord55.md#animals-among-themselves), two wolves left a **buck** alone for 25 seconds at 2–5 m. An explicit combat order on a fresh pair led to a chase and kill. It establishes capability, not a spontaneous hunt in D44.

### What can safely change after approval

1. **Keep the M31 contract.** The winning `KrinikOblivionAI.esp` overrides ten templates. Preserve the existing SCRI, AIDT, all original SNAM ranks, factions, packages, drops, quest roles, spells, health and group selection. Preserve `KrinikWorldCompatibility.esp` and the Unofficial Patch death handler on the two ordinary deer. No change to shared CreatureFaction, Prey, NDPredators, BanditFaction or any player's faction. Removing CreatureFaction or setting all wildlife aggression to zero changes many unrelated encounters.
2. **Recommended experiment, pending approval.** Start outside the original ten scripts. Let a new observer propose one actor pair from already active, eligible outdoor references. Record its reason and predicted response without issuing orders. For the first active trial direct the accepted pair alone. A separate pair-specific decision can leave every existing CREA, FACT, PACK and LVLC intact. The D31 order demonstrates only the chase. It does not establish a safe stop or an automatic response. If a data-only comparison is wanted, try new private FACT entries for hunter and prey and add SNAM only to the reviewed winning CREA copies on a disposable profile. A shared membership can still dominate and a permanent modifier cannot express a per-meeting rate. Reject this alternative if it changes any baseline or cannot select a single target.
3. **Filter by the actual reference and its source.** Allow only confirmed wild draws, in the same accessible space with a clear path. Deny missing provenance, scripted scenes, crime or combat involvement, summoned, owned, tamed, mounted, quest-bound, dead, captive or disabled actors. Exclude LegionForesterBuck/Doe, MS47, the entire SQ06 family, named mounts and all bosses. The stock rat has a reference in LLWishActivatorScript. Check the context of that reference before any extension to rats. A variant name or model alone never grants admission.
4. **Give the player priority.** The original script reads the player even during unrelated activity. A general StopCombat or ForceFlee can change the wrong target. Observe the actual target before acting. Stop issuing wildlife instructions on player interaction, third-party combat, a changed cell, lost identity, death or unload. Do not clear an unrelated fight, force hostility to the player, or chase through a door. Prefer a naturally ending pursuit. If a bounded stop cannot be demonstrated safely, leave the feature in observation mode.
5. **Explicit guard against rerolls.** Bind the choice to the encounter and both live identities. Do not spend one draw per tick, per wolf, on a missing reply, or on every reload. Count one pursuit for the group and keep one in progress per clearing. Do not scan sleeping cells. Distinguish an observed return from a replacement after death. Persistence of a cooldown over save/load is an open engineering test.

### Player regression matrix

[Recorded M31](../../testcases/reports/2026-12-31_coord53.md#m31-the-animals-on-d26), [design](krinik_ai.md) and D44 script text in `tools/pack050/krinik_ai.txt` and `krinik_ai.py` of the private pack. Preserve all five scripts, including OnLoad, OnHit Player and the existing disposition adjustments. The script's thresholds take precedence over rounded metres.

| Baseline | Keep and compare in a matched run |
|---|---|
| [D44] normal boar, dog, rat, mudcrab | Sneak, walk and run thresholds 210, 560, 1050 TES units. The small-animal decision compares the one 0–99 draw times squared distance with the species value times 44,100. Boar 35, dog 30, rat and mudcrab 100. The crab's recorded aggression is 10. |
| [D44] common and timber wolves, lion, black and brown bears, ordinary slaughterfish | Thresholds 420, 1400, 2450. Preserve detection ≥2 for a sneaking player in both groups. The snow wolf has no M31 script. |
| [M31 observations](../../testcases/reports/2026-12-31_coord53.md#m31-the-animals-on-d26) | At 30–47 m the wolves stayed quiet, one attacked at 15 m. Check Sneak 5 and 100, a walk and a run on both sides of each threshold, a single player hit, a timid animal caught, and health just below and exactly at 25%. D27 extended the flight boundary to 2100 units. |
| Proposed comparison | Repeat with another animal nearby, during pursuit, on losing the target and after a reload. Compare the chosen target, player detection and damage, follower response, flight end, crime and bounty. The player at 60 m, hidden, must not become the prey. Include a protected mount and an injured quest animal. |

## How many animals can be nearby

**[D44] static screen.** From 2,558 retained Tamriel placements, 1,897 can reach at least one of the ten model families through a direct reference or a list at some level. This reaches 97 distinct bases and includes 69 placements with enable parents. These counts include protected actors and do not describe the active population. For a reproducible wild sample I removed parent-controlled placements, required an ordinary template among possible leaves and restricted roots to LL1Wilderness*, LL1Road* or LL0Deer* on land, LL0Water* on water. This gives 1,175 land and 432 water centres.

At each centre count the centre itself and same-sample positions within the horizontal radius at 1.42875 cm per TES unit. Evaluate nested LVLO links at the stated level. Keep all eligible entries for flag 1, otherwise the highest eligible tier. Average over entries with duplicates retained, apply chance-none, multiply the child count and take the largest possible sibling, never their sum. Model a counted entry as copies of its selected leaf. An unrelated actor contributes zero to animal counts. The assumed draw is independent between markers. For co-occurrence subtract the probabilities of no wolf and no ordinary deer from one, then add the probability of neither. All three wolves count. Only the two ordinary deer count. Neither a shared disc nor an opportunity establishes line of sight. A disc centred on an animal marker is not a random player's viewpoint. Terrain, movement, spawning, level offsets, cell resets and actual AI can change the result.

| D44 sample and input level | Radius | Mean animal count | 95th percentile of each centre's maximum | Highest maximum | Centres allowing ≥8 | Centres allowing wolf and deer | Mean modelled co-occurrence |
|---|---:|---:|---:|---:|---:|---:|---:|
| Land L1 | 20 m | 1.57 | 4 | 12 | 40 | 26 | 0.08% |
| Land L1 | 40 m | 1.66 | 8 | 12 | 103 | 81 | 0.28% |
| Land L1 | 60 m | 2.06 | 12 | 20 | 325 | 305 | 1.44% |
| Land L10 | 20 m | 1.54 | 4 | 12 | 40 | 26 | 0.08% |
| Land L10 | 40 m | 1.63 | 8 | 12 | 103 | 81 | 0.28% |
| Land L10 | 60 m | 2.03 | 12 | 20 | 325 | 305 | 1.39% |
| Land L30 | 20 m | 1.40 | 4 | 12 | 40 | 26 | 0.06% |
| Land L30 | 40 m | 1.48 | 8 | 12 | 103 | 81 | 0.23% |
| Land L30 | 60 m | 1.84 | 12 | 20 | 325 | 305 | 1.18% |
| Water L30 | 20 m | 1.04 | 3 | 4 | 0 | — | — |
| Water L30 | 40 m | 1.38 | 4 | 6 | 0 | — | — |
| Water L30 | 60 m | 2.02 | 6 | 10 | 4 | — | — |

The 12-animal upper bound within 20 m comes from four nearby deer markers at 0054C2, not a hunting pack. Each draw in 0343C9 gives three does, two does or one buck. That makes eight expected deer and twelve possible. At 0A6FEE two road markers lie about 8 m apart. At input level 1 their wolf-plus-deer probability is about 8%. The all-centre mean is only 0.08%. ORWOUnleveled.esp 000813 has five entries, one timber wolf or one through four ordinary wolves. The boar list 000809 draws one or two. Use the actual nested resolution. There is no global three-animal ceiling.

**[D44] pressure on deer.** Across one simultaneous hypothetical draw per selected land marker the model gives about 376 ordinary deer at L1, 366 at L10 and 336 at L30. These are potential rolls across the map. A single kill at the four-marker example removes one eighth of its expected herd. At a lone spawn it can remove the only deer. Under the proposal, ten comparable eligible pack encounters at 40% and a hypothetical one success per four pursuits yield one expected dead deer. Varying success from zero to one gives zero to four **expected** deaths. This is sensitivity arithmetic, not a measured kill rate. Never multiply a tick chance by time spent away. Track live animals, kills, retreats and empty areas before and after each return. Keep at least one survivor in the known local herd and avoid a second wildlife kill in the same visit. A deterministic demonstration needs a guaranteed chase, not a guaranteed death.

### Loot and persistence

- **[D44]** 03154F and 031550 each declare one Venison and one DeerHide01. Their winning SCRI points to Unofficial Oblivion Remastered Patch.esp 009C71. UOPForesterDeerFixScript removes up to two venison and adds one on death. It supports the existing forester hunt. Never run it twice, replace it or treat a corpse as newly spawned loot. One ordinary kill therefore offers a potential meat and hide, subject to existing scripts and looting. Foresters may take the meat. Trophy Buck 000ADA carries two venison, a trophy hide and a treasure roll. It is not a cheap substitute.
- **[D44]** The normal crab has no CNTO in its winning record. The king crab and giant fish carry valuable rolls. A repeated free kill changes the economy even when nobody duplicates a drop. Preserve native inventory and ownership. No new corpse, no move to the predator's inventory and no second reward. In the first trial a feeding pose may investigate an existing unowned carcass only if separately approved. Damaging, stripping, hiding or deleting existing remains is outside this proposal.
- **[D44]** Actor limit and corpse fix.esp wins iRemoveExcessDeadCount 60, iRemoveExcessDeadComplexCount 21, both total actor limits 80 and the two removal times 400 and 200. These are settings, not a guaranteed lifetime for a particular body. Never depend on a body surviving travel. Check the same carcass after a partial loot, reload, normal cell reset, forester interaction and interrupted chase. Preserve original respawns and avoid accumulating permanent tracking records.

### Work per encounter and per frame

Eight animals give 28 unordered pairs or 56 directional checks before filtering. Twelve give 66 pairs, twenty give 190. An event-driven comparison should reuse the loaded local set, reject other cells and protected actors first, then check only a live candidate. Share one pack decision and cap expensive path or visibility queries. On missing geometry or exhaustion leave native behaviour intact. Never schedule a second search for each member every frame.

| Controlled CPU experiment, 1 January 2027 at 18:01 Minsk | Pairs | Median / p95 / max batch mean, µs per whole screen |
|---|---:|---:|
| 2 actors | 1 | 0.85 / 1.48 / 2.98 |
| 8 actors | 28 | 7.03 / 8.87 / 13.87 |
| 12 actors | 66 | 14.46 / 20.37 / 29.05 |
| 20 actors | 190 | 39.19 / 52.94 / 151.91 |

Source for the four rows is an isolated Python integer-distance benchmark on this machine. Positions were a four-column lattice spaced 5 m apart on one floor. Visit each unordered pair once and count squared distances ≤400 m². Aggregate 101 batches of 100 screens with perf_counter_ns. The maximum is a batch mean. There was no actor lookup, scheduling, path query, combat, physics, frame measurement or game. No live budget follows. For the matched [rule 7](../../HOUSE_RULES.md) comparison, start in the foreground with normal owner settings and hold still for 30 s after load. Compare disabled and enabled on matching fresh inputs, including eight actual animals and a dense control. Log the summed cost of all mods on the game thread, worst frame, median, p95/p99, FPS, hitches, frame times above 50 ms, queries, reaction delay and save growth. Combined gameplay work must remain below 1 ms per frame including peaks.

## Proposed rates for the owner's decision

Every row is a **design hypothesis**, not a biological frequency, a released change or an owner decision. A chance is per newly eligible meeting between groups. Require an unobserved, reachable wild target and a free hunter. One draw survives repeated callbacks, group changes and a lost reply. For example, four independent 40% draws would start a hunt 87.04% of the time. This is why the pack rolls once.

| Opportunity | Suggested start rate | Behaviour and stop |
|---|---:|---|
| Two or more free wolves and ordinary deer | 40% | One pursuit, one quarry. One wolf leads. Others may join only the same pursuit. |
| Lone wolf and ordinary deer | 20% | A short attempt, favour isolated prey and allow a missed approach. |
| Mountain lion and ordinary deer | 25% | One ambush from cover. Give up if the initial approach fails. |
| Wolf against boar, bear against an adult deer, predator against pets, mounts, sheep, trophies or quest animals | 0% | Avoid escalation. Newborn links require actual evidence and a new decision. |
| Two boars, other peaceful neighbours and unrelated predators | 0% | Pass by. Preserve existing retaliation. |
| Verified mother or den under direct threat | 0% new behaviour initially | Later hypothesis, always warn and defend only while the direct threat persists. Do not recruit the whole species. |
| Free black or brown bear, boar, dog, rat or mudcrab near an existing carcass | 0% initially | Later hypothesis, one in five eligible visits to investigate without moving the loot. |
| Slaughterfish versus fry or smaller crab | 0% initially | Later hypothesis, one in ten within connected water. No pursuit across land or through closed geometry. |

Proposed bounds for a trial are 20 m to notice prey, one group action per meeting, disengage after losing the route or 15 seconds of pursuit and rest for six game hours after a successful kill. A lone local survivor can still be frightened. If the last animal cannot be protected without altering player combat, suppress that hunt. No additional spawns. At the selected 20 m disc scale an initial wolf/deer coincidence at L1 followed by at most 40% interest yields about 0.032% of sampled centres. It says nothing about a travelling animal's later encounters. Count eligible meetings first. A larger search radius, bait or extra animals would change the question.

### Acceptance before any gameplay claim

- [ ] Use the [owner scenario](../../ideas/oblivion/46_wild_life_among_itself.md#acceptance) with an accepted decision on a controlled roll. Wolf and buck 20 m apart, hero 60 m away and unnoticed. In one minute the wolf pursues, the deer runs and two boars at the same distance ignore one another. Read distance, target, combat and health every two seconds. Repeat with a doe, a timber wolf, another valid pack size and a lion. Compare just inside and outside 20 m, exact roll boundary and an explicit refusal.
- [ ] A hidden target, blocked path, missing target, ally joining, wounded hunter, lost leader, lost answer, unload, new save and same-cell reload never issue a second order or borrow an old identity. Include a companion, a Legion forester, a mount, a farmer's sheep and a quest cub. Require the original M31 outcomes against the player in both branches.
- [ ] Inspect the meat, hide, ownership, subsequent looting and natural repopulation. Compare both variants of the same source record. A Hunt flag without visible pursuit fails. A forced demonstration never counts as a natural frequency observation.


## Recurring animal records and loot

All rows are [D44] winning CREA fields. IDs without a file prefix belong to Oblivion.esm. A / C means base aggression and confidence. Codes refer to the faction ledger and show a nonzero signed rank in parentheses. Site counts are distinct reachable Tamriel reference keys, irrespective of level or enable parent. They are **not** simultaneous spawns or weights. CNTO names include unresolved loot lists. Empty means no declared entry, not proof of no loot at runtime.

| Animal | Source form | A / C | Factions | Possible sites | Declared CNTO items and lists |
|---|---|---:|---|---:|---|
| Wolf | `06E912` | 60 / 75 | F01, F21, F66 | 1083 | WolfPelt01, LL0LootMicroTreasure15, Wolfmeat |
| Timber Wolf | `01E5F6` | 60 / 75 | F01, F21, F66 | 1086 | WolfPelt01, LL0LootMicroTreasure15, Wolfmeat |
| Snow Wolf | `037669` | 100 / 75 | F01 | 139 | LL0LootMicroTreasure15, SnowWolfPelt01, Wolfmeat |
| Mountain Lion | `01E5FA` | 50 / 75 | F01, F66 | 154 | LionHide01, LL0LootMicroTreasure15 |
| Black Bear | `097A15` | 45 / 75 | F01, F66 | 767 | BearPelt01, LL0LootMicroTreasure15, BearMeat |
| Brown Bear | `097A16` | 66 / 70 | F01, F66 | 577 | LL0LootMicroTreasure15, BrownBearPelt01, BearMeat |
| Wild Boar | `097A17` | 35 / 65 | F01, F66 | 986 | BoarMeat, BoarsHide |
| Trophy Boar | `01E904` | 100 / 100 | F01, F39 | 1069 | 2 × BoarMeat, LL0GoldChange50, TrophyBoarsHide |
| Dog | `01E5F5` | 30 / 80 | F06, F22 | 80 | LL0LootMicroTreasure15, Dogmeat, Dog Pelt |
| Rat | `025314` | 100 / 70 | F01, F21, F24, F38, F53 | 344 | Ratmeat, LL0LootMicroTreasure15, Rat Tail |
| Field Rat | `0023CF` | 100 / 100 | F01 | 336 | LL0ClutterBones75, Rat Tail |
| Mudcrab | `000B7F` | 10 / 0 | F01, F21, F24, F38, F53 | 309 | — |
| Large Mudcrab | `091FC4` | 85 / 100 | F01 | 304 | CrabMeat, LL0LootMicroTreasure15, Mudcrab Chitin |
| King Mudcrab | `0BB9DB` | 100 / 100 | F01 | 11 | LL0GoldLeveled100, LL1LootWeapon100, LL1LootArmor50, LL1LootWeapon0Magic25, LL1LootArmorAllMagic50, LL1LootPotions1Weak, KingCrabMeat, MudcrabChitinBoss |
| Elder Mud Crab | `dangerous waters.esp:000801` | 85 / 100 | F01 | 304 | CrabMeat, LL0LootMicroTreasure15 |
| Slaughterfish | `01FF21` | 100 / 100 | F01, F21, F24, F38, F53 | 133 | Scales, LL0LootMicroTreasure15 |
| Slaughterfish Fry | `04895F` | 70 / 100 | F01 | 133 | Scales |
| Slaughterling | `dangerous waters.esp:000800` | 70 / 100 | F01 | 133 | Scales |
| Giant Slaughterfish | `dangerous waters.esp:000802` | 70 / 75 | F01 | 133 | 3 × Lockpick, RepairHammer, IronGauntlets, ChainmailBoots, ChainmailHelmet, 2 × skelBigBone01, skelBoneThin01, skelPelvis01, 2 × skelRibcage01, SteelShield, 2 × skull01, Oar01, Shovel01, 12 × CrabMeat, DreughWax, 3 × Scales, LL2LootPotionsAll100, LL1LootArmorAllMagic100 |
| Deer (buck) | `03154F` | 100 / 0 | F01, F39 | 980 | Venison, DeerHide01 |
| Deer (doe) | `031550` | 100 / 0 | F01(-1), F39(-1) | 980 | Venison, DeerHide01 |
| Trophy Buck | `000ADA` | 5 / 50 | F39 | 1007 | 2 × Venison, LL0LootMicroTreasure15, TrophyBuckHide01 |
| Sheep | `0151DD` | 5 / 5 | F39 | 144 | Mutton |
| Sheep (ram) | `05D558` | 10 / 25 | F39 | 141 | Mutton |
| Wild Paint Horse | `015B93` | 100 / 10 | F39 | 164 | HorseMeat, HorseHide01 |
| Wild Bay Horse | `015B90` | 100 / 10 | F39 | 164 | HorseMeat, HorseHide01 |
| Wild Chestnut Horse | `01F11C` | 100 / 10 | F39 | 164 | HorseMeat, HorseHide01 |

## Directed faction ledger

Source for each row is the named winning FACT in [D44]. Read from left to right. Numeric modifiers are signed. The absence of an XNAM entry does not imply a final disposition of zero. Targets outside the animal faction set are named with their own form numbers.

| Key | Source form and editor ID | Winner | Recorded targets and modifiers |
|---|---|---|---|
| F01 | `000013` CreatureFaction | Oblivion.esm | F39 -50, F01 +100 |
| F02 | `009275` ICFaction | AltarESPMain.esp | MQ16DaedraFaction (0152EB) -100, F39 +50 |
| F03 | `00C0F2` NecromancerFaction | AltarESPMain.esp | WormAnchoriteFaction (00A951) +100, F03 +50, F10 -30, F21 -100, F34 +100, F40 -100, F53 +100 |
| F04 | `00CF58` NoWabbaFaction | Oblivion.esm | — |
| F05 | `016B68` SE11ApostleFaction | AltarESPMain.esp | SE11ApostleFactionPlayer (016B67) +99, F05 +100 |
| F06 | `0177E3` BanditFaction | AltarESPMain.esp | F01 +20, F06 +100, F22 -100 |
| F07 | `01D446` SalomonGeonettesHouse | AltarESPMain.esp | — |
| F08 | `01DBCD` PlayerFaction | AltarESPMain.esp | F08 +30 |
| F09 | `02228F` FightersGuild | AltarESPMain.esp | F09 +10 |
| F10 | `022296` MagesGuild | AltarESPMain.esp | F03 -30, F10 +20 |
| F11 | `028A85` ArenaYellowTeam | AltarESPMain.esp | F11 +100, ArenaCombatants (0299B9) -50 |
| F12 | `02A083` BruiantFamilyFaction | AltarESPMain.esp | F12 +20 |
| F13 | `02D595` GoblinTribeA | AltarESPMain.esp | F01 +50, F13 +80, F14 -100, F17 -100, F19 -100, F54 -100, F55 -100, F56 -100 |
| F14 | `02D596` GoblinTribeB | AltarESPMain.esp | F01 +50, F13 -100, F14 +80, F17 -100, F19 -100, F54 -100, F55 -100, F56 -100 |
| F15 | `02F860` AleswellFaction | AltarESPMain.esp | — |
| F16 | `02F872` DarkBrotherhood | AltarESPMain.esp | F16 +31 |
| F17 | `02FE36` GoblinTribeC | AltarESPMain.esp | F01 +50, F13 -100, F14 -100, F17 +80, F19 -100, F54 -100, F55 -100, F56 -100 |
| F18 | `02FF29` BlackwoodCompanyFACTION | AltarESPMain.esp | F18 +75, BlackwoodHated (06BD2F) -100 |
| F19 | `031315` GoblinTribeD | AltarESPMain.esp | F01 +50, F13 -100, F14 -100, F17 -100, F19 +80, F54 -100, F55 -100, F56 -100 |
| F20 | `0335B0` KnightsThornFaction | AltarESPMain.esp | — |
| F21 | `033F53` VampireFaction | AltarESPMain.esp | F01 +20, F03 -100, F21 +100, F40 -100, F53 +100 |
| F22 | `035FD1` MarauderFaction | AltarESPMain.esp | F01 +20, F06 -100, F22 +100 |
| F23 | `03AB39` ICWaterfrontResident | AltarESPMain.esp | ThievesGuild (024164) +5, Beggars (035E99) +10 |
| F24 | `03E9A6` DremoraFaction | AltarESPMain.esp | F01 +20, F24 +100, F37 -100, F38 +100 |
| F25 | `0437E3` SE09BattlingCreatureFaction01 | Unofficial Oblivion Remastered Patch.esp | F08 +100, SERelmynaSactumBackdoorFaction (046F5A) +100 |
| F26 | `0452FF` SEBaliwogFaction | AltarESPMain.esp | — |
| F27 | `045301` SEElytraFaction | AltarESPMain.esp | F27 +100, SEGrummiteFaction (045302) -100 |
| F28 | `045304` SEScalonFaction | AltarESPMain.esp | — |
| F29 | `04530B` SEMiriliCreature | AltarESPMain.esp | F29 +100 |
| F30 | `0477C7` MQ15WildlifeFaction | AltarESPMain.esp | F08 +30, MQ15MonsterFaction (03CD12) -50, MQ15ImmortalFaction (047221) +30, F30 +50 |
| F31 | `04980E` ICPalaceFaction | AltarESPMain.esp | F31 +100, F50 +100 |
| F32 | `04A98C` RohssansFamily | AltarESPMain.esp | F32 +100 |
| F33 | `04B90B` ConjurerFaction | AltarESPMain.esp | F01 +20, F33 +100, F38 +50 |
| F34 | `04B90C` NecromancerDungeon | AltarESPMain.esp | WormAnchoriteFaction (00A951) +100, F03 +100, F34 +100, F53 +100 |
| F35 | `04E86D` CGCreatureFaction | AltarESPMain.esp | EmperorFaction (0150BC) +100, BladesCG (01EE1E) +100, F35 +80 |
| F36 | `04F294` CGDomesticRatFaction | AltarESPMain.esp | F36 +70, CGGoblinFaction (04F295) +100 |
| F37 | `053FEC` OGSoldiers | AltarESPMain.esp | F08 +100, F24 -100, F37 +100, F38 -100, E3ArcherFaction (0980A1) +100, E3DaedrothFaction (0980B5) +30 |
| F38 | `053FED` DaedraFaction | AltarESPMain.esp | F01 +20, F24 +100, F37 -100, F38 +100 |
| F39 | `05D556` Prey | AltarESPMain.esp | F01 -50, F39 +100 |
| F40 | `05D557` LichFaction | Oblivion.esm | F03 -100, F21 -100, F53 +100 |
| F41 | `066A0A` HavilsteinFaction | AltarESPMain.esp | F41 +50 |
| F42 | `06C46B` DraconisFamilyFaction | AltarESPMain.esp | F42 +100 |
| F43 | `06D677` DarkSancDwellers | AltarESPMain.esp | F43 +100 |
| F44 | `06EF05` FCG01MountainLionFACTION | Oblivion.esm | F44 +50 |
| F45 | `072D9F` SEUshnarFaction | AltarESPMain.esp | F45 +100 |
| F46 | `0738D5` ClarabellaPirates | AltarESPMain.esp | F46 +100 |
| F47 | `073A6E` DarkShadowmereFaction | AltarESPMain.esp | F01 +100, F08 +100, F16 +30, F39 +100 |
| F48 | `074A84` GanredhelFaction | Oblivion.esm | F48 +100 |
| F49 | `08595C` BlackBowFaction | AltarESPMain.esp | F49 +30 |
| F50 | `093CC7` MothPriests | AltarESPMain.esp | F31 +100, F50 +100 |
| F51 | `093CD8` ArenaICMonsters | AltarESPMain.esp | F51 +100 |
| F52 | `098287` DAUnicornFaction | AltarESPMain.esp | F52 +100 |
| F53 | `09DB1F` UndeadFaction | AltarESPMain.esp | F21 +100, F34 +100, F40 +100, F53 +100 |
| F54 | `0AA61E` GoblinTribeE | AltarESPMain.esp | F01 +50, F13 -100, F14 -100, F17 -100, F19 -100, F54 +80, F55 -100, F56 -100 |
| F55 | `0AA61F` GoblinTribeF | AltarESPMain.esp | F01 +50, F13 -100, F14 -100, F17 -100, F19 -100, F54 -100, F55 +80, F56 -100 |
| F56 | `0AA620` GoblinTribeG | AltarESPMain.esp | F01 +50, F13 -100, F14 -100, F17 -100, F19 -100, F54 -100, F55 -100, F56 +80 |
| F57 | `0BE545` ImperialLegionFriend | AltarESPMain.esp | ThievesGuild (024164) -3, ImperialWatch (03486F) +25, Beggars (035E99) -10, ImperialLegionBattlemage (06A82C) +100, EscapedPrisoner (086577) -100, F57 +100, ImperialLegionOutside (0C4A00) +100, F62 +100 |
| F58 | `0C45B2` EvilSolo | AltarESPMain.esp | — |
| F59 | `0C6C76` MS47CreatureFaction | AltarESPMain.esp | F01 +100, F39 -50, F59 +100, MS47AncotarFaction (0C6C77) +90 |
| F60 | `0C792B` HorsePC | AltarESPMain.esp | F08 +100 |
| F61 | `14683B` ArenaICBloodworksDwellers | AltarESPMain.esp | F61 +30 |
| F62 | `18B117` ImperialLegion | Unofficial Oblivion Remastered Patch.esp | CheydinhalGuardFaction (0034B9) +90, BravilGuards (00A070) +90, AnvilGuards (00A270) +90, KvatchGuards (0224D7) +90, ThievesGuild (024164) -2, ChorrolGuardFaction (029F80) +90, SkingradGuardFaction (02A819) +90, ImperialWatch (03486F) +100, LeyawiinGuards (034E70) +90, Beggars (035E99) -10, BrumaGuardFaction (035EBD) +90, F38 -100, ImperialLegionBattlemage (06A82C) +100, EscapedPrisoner (086577) -100, F57 +100, ImperialLegionOutside (0C4A00) +100, F62 +100 |
| F63 | `dlcbattlehorncastle.esp:00B09E` DLCBattlehornCastleFaction | AltarESPMain.esp | F63 +50 |
| F64 | `dlcthievesden.esp:003EDC` DLC06DunbarrowFaction | AltarESPMain.esp | F08 +30, DLC06DunbarrowPirateFaction (dlcthievesden.esp:003EDB) +100, F64 +100 |
| F65 | `fightersguildinfinitum.esp:004025` NotoriousMonsterFaction | FightersGuildInfinitum.esp | F22 +100, F33 +100, F34 +100, F38 +100, F01 +100, F53 +100, F06 +100 |
| F66 | `knights.esp:000CEA` NDPredators | AltarESPMain.esp | F66 +100 |

## Complete animal record ledger

Every row below comes from [D44] CREA, SNAM, AIDT, SCRI and the broad placement scan described above. Entries include all variants of the selected model families, even a corpse, a test record or a model shared by a supernatural creature. Zero sites means none in this Tamriel scan. A creature may still be placed in another world, in an interior, by script or behind an initially disabled reference. Do not select actors by this ledger alone. A blank faction or script column means no corresponding nonzero link in that record. One Russian winner exception is identified above.

| Model directory | Source form and editor ID | Winner | A / C | Faction keys | Attached script | Possible sites |
|---|---|---|---:|---|---|---:|
| baliwog | `078C49` SE09Baliwog01 | AltarESPMain.esp | 100 / 100 | F25 | — | 0 |
| baliwog | `078C4B` SE09Baliwog02 | AltarESPMain.esp | 100 / 100 | F25 | — | 0 |
| baliwog | `0698BF` SECreatureBaliwog1Dead | AltarESPMain.esp | 100 / 100 | F01, F26 | — | 0 |
| baliwog | `011B6A` SECreatureBaliwog1Young | AltarESPMain.esp | 100 / 100 | F01, F26 | — | 0 |
| baliwog | `011B6B` SECreatureBaliwog2 | AltarESPMain.esp | 100 / 100 | F26, F01 | — | 0 |
| baliwog | `03BAA1` SECreatureBaliwog3Venemous | AltarESPMain.esp | 100 / 100 | F26, F01 | — | 0 |
| baliwog | `04530C` SEMiriliBaliwog2 | AltarESPMain.esp | 0 / 0 | F29 | — | 0 |
| baliwog | `0441B0` TestCreatureBaliwog | AltarESPMain.esp | 30 / 100 | F01 | — | 0 |
| baliwog | `04424C` TestCreatureBaliwogDorsal | AltarESPMain.esp | 30 / 100 | F01 | — | 0 |
| baliwog | `045416` TRAPTestBaliwog | AltarESPMain.esp | 0 / 100 | F01 | — | 0 |
| bear | `fightersguildinfinitum.esp:0015AD` aaFGBrownBear | FightersGuildInfinitum.esp | 45 / 70 | F33, F21, F53, F03, F34, F40, F56, F55, F54, F19, F17, F14, F13, F38, F01, F49, F06, F65 | aaFGMonsterRewardScript | 0 |
| bear | `097A15` CreatureBearBlack | KrinikOblivionAI.esp | 45 / 75 | F01, F66 | KrinikOblivionAIPredator | 767 |
| bear | `097A16` CreatureBearBrown | KrinikOblivionAI.esp | 66 / 70 | F01, F66 | KrinikOblivionAIPredator | 577 |
| bear | `03D799` ICArenaBear | AltarESPMain.esp | 50 / 50 | F51 | ICArenaMonsters | 0 |
| bear | `0CA002` MS47BearBlack | Unofficial Oblivion Remastered Patch.esp | 45 / 75 | F01, F59, F66 | — | 7 |
| bear | `0CA003` MS47BearBrown | Unofficial Oblivion Remastered Patch.esp | 45 / 70 | F01, F59, F66 | — | 7 |
| bear | `knights.esp:000FB0` ND03Bear | AltarESPMain.esp | 1 / 100 | F01 | ND03BearScript | 0 |
| bear | `18AE38` SQ06WestWealdBlackBear | AltarESPMain.esp | 45 / 75 | F01 | — | 10 |
| bear | `18AE3A` SQ06WestWealdBlackBearCub | AltarESPMain.esp | 45 / 75 | F01 | — | 10 |
| bear | `18AE3D` SQ06WestWealdBlackBearDenHunter | AltarESPMain.esp | 45 / 75 | F01 | — | 10 |
| bear | `18AE39` SQ06WestWealdBrownBear | AltarESPMain.esp | 45 / 70 | F01 | — | 10 |
| bear | `18AE3B` SQ06WestWealdBrownBearCub | AltarESPMain.esp | 45 / 70 | F01 | — | 10 |
| bear | `18AE3E` SQ06WestWealdBrownBearDenHunter | AltarESPMain.esp | 45 / 70 | F01 | — | 10 |
| bear | `0C8BCC` SummonBearBlack | AltarESPMain.esp | 45 / 75 | — | — | 0 |
| bear | `01D0B6` TestBear | Oblivion.esm | 45 / 50 | — | — | 0 |
| bear | `00BCE0` TestBlackBear | Oblivion.esm | 45 / 50 | — | — | 0 |
| boar | `14683E` ArenaBoar | AltarESPMain.esp | 10 / 40 | F61 | — | 0 |
| boar | `097A17` CreatureBoar | KrinikOblivionAI.esp | 35 / 65 | F01, F66 | KrinikOblivionAIBoar | 986 |
| boar | `dlcthievesden.esp:003E8F` DLCBoar | Unofficial Oblivion Remastered Patch.esp | 5 / 40 | F64 | — | 0 |
| boar | `03D79A` ICArenaBoar | AltarESPMain.esp | 0 / 75 | F51 | ICArenaMonsters | 0 |
| boar | `014F8C` SummonBoar | AltarESPMain.esp | 100 / 100 | F01 | — | 0 |
| boar | `000ADA` TestDeerBuck | ORWOUnleveled.esp | 5 / 50 | F39 | — | 1007 |
| boar | `01E904` TestJuanBoar | ORWOUnleveled.esp | 100 / 100 | F01, F39 | — | 1069 |
| boar | `magesguildinfinitum.esp:0016AE` ThrallBeast02 | MagesGuildInfinitum.esp | 5 / 65 | F08 | aaThrallDeathScript | 0 |
| deer | `03154F` CreatureDeerBuck | KrinikWorldCompatibility.esp | 100 / 0 | F01, F39 | UOPForesterDeerFixScript | 980 |
| deer | `031550` CreatureDeerDoe | KrinikWorldCompatibility.esp | 100 / 0 | F01(-1), F39(-1) | UOPForesterDeerFixScript | 980 |
| deer | `188785` DEADDeerDoe | Unofficial Oblivion Remastered Patch.esp | 10 / 0 | F01, F39 | — | 1 |
| deer | `06143F` LegionForesterBuck | Unofficial Oblivion Remastered Patch.esp | 100 / 5 | F01, F39 | UOPForesterDeerFixScript | 7 |
| deer | `061440` LegionForesterDoe | Unofficial Oblivion Remastered Patch.esp | 100 / 5 | F01, F39 | UOPForesterDeerFixScript | 6 |
| deer | `046699` MQ15DeerTemplate | AltarESPMain.esp | 0 / 0 | F30 | — | 0 |
| deer | `00C4B3` OblivionSiegeTarget | AltarESPMain.esp | 100 / 0 | F01, F39 | — | 0 |
| deer | `000E35` TestDeerDoe | AltarESPMain.esp | 5 / 0 | — | — | 0 |
| dog | `fightersguildinfinitum.esp:0015B8` aaFGWolf | FightersGuildInfinitum.esp | 60 / 75 | F65 | aaFGMonsterRewardScript | 0 |
| dog | `08FF94` BlackWoodCompanyDog | AltarESPMain.esp | 70 / 50 | F01 | — | 0 |
| dog | `01E5F5` CreatureDog | KrinikOblivionAI.esp | 30 / 80 | F06, F22 | KrinikOblivionAIDog | 80 |
| dog | `06E912` CreatureWolf | KrinikOblivionAI.esp | 60 / 75 | F01, F21, F66 | KrinikOblivionAIPredator | 1083 |
| dog | `01E5F6` CreatureWolfTimber | KrinikOblivionAI.esp | 60 / 75 | F01, F21, F66 | KrinikOblivionAIPredator | 1086 |
| dog | `066A0C` Dark15WolfPet | AltarESPMain.esp | 60 / 75 | F41, F01 | — | 0 |
| dog | `18AFCD` Dark17CrazedDog | AltarESPMain.esp | 100 / 80 | F01 | — | 0 |
| dog | `08592A` Dark17DogDead | AltarESPMain.esp | 30 / 80 | F06, F22 | — | 0 |
| dog | `06C46C` DarkPerenniaDog | AltarESPMain.esp | 10 / 80 | F42 | — | 0 |
| dog | `026B84` DASheogorathDog | AltarESPMain.esp | 5 / 80 | — | DASheogorathDogScript | 0 |
| dog | `18AE17` DeadCreatureDog | AltarESPMain.esp | 30 / 80 | F06, F22 | — | 1 |
| dog | `dlcthievesden.esp:0034A2` DL06Dog | AltarESPMain.esp | 5 / 80 | — | — | 0 |
| dog | `0A5526` DogAnvilFG | AltarESPMain.esp | 5 / 80 | F09 | — | 0 |
| dog | `dlcbattlehorncastle.esp:00C513` DogBattlehorn | Unofficial Oblivion Remastered Patch.esp | 5 / 80 | F63 | — | 1 |
| dog | `0CA873` DogBlackBowBoss | AltarESPMain.esp | 15 / 80 | F20 | — | 0 |
| dog | `071F52` DogCheydinhalFG | AltarESPMain.esp | 5 / 80 | F09 | — | 0 |
| dog | `078564` DogCheydinhalGanredhels | Unofficial Oblivion Remastered Patch.esp | 15 / 80 | F48 | — | 0 |
| dog | `078566` DogCheydinhalGanredhels02 | Unofficial Oblivion Remastered Patch.esp | 15 / 80 | F48 | — | 0 |
| dog | `07329F` DogCheydinhalKnights | AltarESPMain.esp | 15 / 80 | F20 | — | 0 |
| dog | `085739` DogICTempleDistrictSalomonsGeonette | AltarESPMain.esp | 15 / 80 | F07 | — | 0 |
| dog | `0ACF9C` DogLeyawiinBlackwood | Unofficial Oblivion Remastered Patch.esp | 5 / 80 | F18 | — | 1 |
| dog | `03D79D` ICArenaDog | AltarESPMain.esp | 30 / 80 | F51 | ICArenaMonsters | 0 |
| dog | `02C332` ICArenaWolfTimber | AltarESPMain.esp | 0 / 70 | F51 | ICArenaMonsters | 0 |
| dog | `0D399A` ImperialPetDog | AltarESPMain.esp | 5 / 80 | F02, F10, F31 | — | 0 |
| dog | `0CA000` MS47Wolf | Unofficial Oblivion Remastered Patch.esp | 60 / 75 | F01, F21, F59, F66 | — | 7 |
| dog | `0CA001` MS47WolfTimber | Unofficial Oblivion Remastered Patch.esp | 60 / 75 | F01, F21, F59, F66 | — | 7 |
| dog | `li_empireheart.esp:0011D5` Niro | LI_EmpireHeart.esp | 0 / 80 | F06, F22 | — | 1 |
| dog | `1771FB` RenaDog01 | AltarESPMain.esp | 5 / 30 | F12 | — | 0 |
| dog | `1771FC` RenaDog02 | AltarESPMain.esp | 5 / 30 | F12 | — | 0 |
| dog | `185413` SakeepaDog | AltarESPMain.esp | 5 / 100 | F15 | MS47AleswellActorScript | 0 |
| dog | `04408A` SE09DeadHound01 | AltarESPMain.esp | 30 / 80 | — | — | 0 |
| dog | `078C38` SE09SkeletalHound01 | AltarESPMain.esp | 100 / 100 | F25 | — | 0 |
| dog | `078C54` SE09SkeletalHound02 | AltarESPMain.esp | 100 / 100 | F25 | — | 0 |
| dog | `019CEE` SE09SpookDog | AltarESPMain.esp | 30 / 80 | F06, F22 | SE09SpookActorSCRIPT | 0 |
| dog | `072DA4` SE43SkeletalHound | AltarESPMain.esp | 6 / 100 | F08 | SE43SkeletalHoundScript | 0 |
| dog | `03B818` SECreatureSkinnedHound | AltarESPMain.esp | 100 / 100 | F53, F21, F01 | — | 0 |
| dog | `07929A` SECreatureSkinnedHoundGreater | AltarESPMain.esp | 100 / 100 | F53, F21, F01 | — | 0 |
| dog | `078238` SEDeadHound | AltarESPMain.esp | 100 / 100 | F21, F53 | — | 0 |
| dog | `05A26D` SEEbroccaHound | AltarESPMain.esp | 100 / 100 | F21, F53 | — | 0 |
| dog | `071FC5` SEUshnarDog | AltarESPMain.esp | 5 / 80 | F45 | SEUshnarsDogScript | 0 |
| dog | `046EC6` SpiritHound | ORWO - Ghosts and Spirits.esp | 100 / 100 | F53(1) | — | 4 |
| dog | `037669` TestCreaturesDogSkeleton | ORWOUnleveled.esp | 100 / 75 | F01 | — | 139 |
| dog | `05DAD2` TestCreatureSkeletalHound | AltarESPMain.esp | 35 / 100 | F02, F10, F31 | — | 0 |
| dog | `03E44F` TestCreaturesWolfTImber | AltarESPMain.esp | 45 / 75 | — | — | 0 |
| dog | `04A98D` TG01RohssansDog | AltarESPMain.esp | 45 / 80 | F32 | — | 0 |
| dog | `magesguildinfinitum.esp:0016AD` ThrallBeast01 | MagesGuildInfinitum.esp | 5 / 80 | F08 | aaThrallDeathScript | 0 |
| elytra | `01E417` SE04FelldewElytra1 | AltarESPMain.esp | 90 / 100 | F01, F27 | SE04ElytraHatchlingScript | 0 |
| elytra | `045643` SE04FelldewElytra2 | AltarESPMain.esp | 90 / 100 | F27, F01 | SE04ElytraScript | 0 |
| elytra | `045644` SE04FelldewElytra3 | AltarESPMain.esp | 90 / 100 | F27, F01 | SE04ElytraScript | 0 |
| elytra | `045645` SE04FelldewElytra4 | AltarESPMain.esp | 90 / 100 | F27, F01 | SE04ElytraScript | 0 |
| elytra | `045646` SE04FelldewElytra5 | AltarESPMain.esp | 90 / 100 | F01, F27 | SE04ElytraScript | 0 |
| elytra | `045647` SE04FelldewElytra5Boss | AltarESPMain.esp | 90 / 100 | F01, F27 | SE04ElytraScript | 0 |
| elytra | `01E437` SE04FelldewElytraSPECIAL | AltarESPMain.esp | 100 / 100 | F01 | SE04SpecialElytraScript | 0 |
| elytra | `011B6F` SECreatureElytraDementia1 | AltarESPMain.esp | 100 / 100 | F01, F27 | — | 0 |
| elytra | `011B70` SECreatureElytraDementia2 | AltarESPMain.esp | 100 / 100 | F27, F01 | — | 0 |
| elytra | `011B71` SECreatureElytraDementia3 | AltarESPMain.esp | 100 / 100 | F01, F27 | — | 0 |
| elytra | `011B72` SECreatureElytraDementia4 | AltarESPMain.esp | 100 / 100 | F01, F27 | — | 0 |
| elytra | `011B73` SECreatureElytraDementia5 | AltarESPMain.esp | 100 / 100 | F27, F01 | — | 0 |
| elytra | `03BA9A` SECreatureElytraDementia5Boss | AltarESPMain.esp | 100 / 100 | F01, F27 | — | 0 |
| elytra | `011B5B` SECreatureElytraMania1 | AltarESPMain.esp | 100 / 100 | F01, F27 | — | 0 |
| elytra | `011B5C` SECreatureElytraMania2 | AltarESPMain.esp | 100 / 100 | F27, F01 | — | 0 |
| elytra | `011B5D` SECreatureElytraMania3 | AltarESPMain.esp | 100 / 100 | F01, F27 | — | 0 |
| elytra | `011B5E` SECreatureElytraMania4 | AltarESPMain.esp | 100 / 100 | F01, F27 | — | 0 |
| elytra | `011B5F` SECreatureElytraMania5 | AltarESPMain.esp | 100 / 100 | F01, F27 | — | 0 |
| elytra | `03BA9B` SECreatureElytraMania5Boss | AltarESPMain.esp | 100 / 100 | F01, F27 | — | 0 |
| elytra | `07E9C2` SEMilchar02cPatrolTemplate | AltarESPMain.esp | 100 / 100 | F01, F27 | — | 0 |
| elytra | `07E9C9` SEMilchar02cPatrolTemplate02 | AltarESPMain.esp | 100 / 100 | F01, F27 | — | 0 |
| elytra | `07E9CA` SEMilchar02cPatrolTemplate03 | AltarESPMain.esp | 100 / 100 | F01, F27 | — | 0 |
| elytra | `04565B` SEMiriliElytra2 | AltarESPMain.esp | 0 / 100 | F29, F27 | — | 0 |
| elytra | `040FE3` TestCreatureElytra | AltarESPMain.esp | 50 / 100 | F01 | — | 0 |
| elytra | `045C74` TestCreatureElytralevel2 | AltarESPMain.esp | 50 / 100 | F01 | — | 0 |
| elytra | `045C75` TestCreatureElytralevel3 | AltarESPMain.esp | 50 / 100 | F01 | — | 0 |
| elytra | `043FB4` TestCreatureElytraMania | AltarESPMain.esp | 50 / 100 | F01 | — | 0 |
| elytra | `046AC2` TestCreatureElytraManialevel2 | AltarESPMain.esp | 50 / 100 | F01 | — | 0 |
| elytra | `046AC1` TestCreatureElytraManialevel3 | AltarESPMain.esp | 50 / 100 | F01 | — | 0 |
| elytra | `08EFDA` XPKnotCustomSECreatureElytraMania1 | AltarESPMain.esp | 100 / 100 | F27 | — | 0 |
| elytra | `08EFD9` XPKnotCustomSECreatureElytraMania2 | AltarESPMain.esp | 100 / 100 | F27 | — | 0 |
| elytra | `08EFD8` XPKnotCustomSECreatureElytraMania3 | AltarESPMain.esp | 100 / 100 | F27 | — | 0 |
| elytra | `08EFD7` XPKnotCustomSECreatureElytraMania4 | AltarESPMain.esp | 100 / 100 | F27 | — | 0 |
| elytra | `08EFD6` XPKnotCustomSECreatureElytraMania5 | AltarESPMain.esp | 100 / 100 | F27 | — | 0 |
| elytra | `08EFD5` XPKnotCustomSECreatureElytraMania5Boss | AltarESPMain.esp | 100 / 100 | F27 | — | 0 |
| horse | `015B90` CreatureHorseBay | ORWOUnleveled.esp | 100 / 10 | F39 | — | 164 |
| horse | `01F11C` CreatureHorseChestnut | ORWOUnleveled.esp | 100 / 10 | F39 | — | 164 |
| horse | `015B93` CreatureHorsePaint | ORWOUnleveled.esp | 100 / 10 | F39 | — | 164 |
| horse | `01EC58` DAHircineUnicorn | AltarESPMain.esp | 50 / 90 | F52 | — | 1 |
| horse | `032BF4` Dark10Horse | Unofficial Oblivion Remastered Patch.esp | 5 / 100 | F01, F08, F39, F47, F62 | HorsePCShadowmereScript | 0 |
| horse | `18AD8A` DEADCreatureHorsePaint | Unofficial Oblivion Remastered Patch.esp | 10 / 20 | F39 | — | 4 |
| horse | `18D4CD` DEADHorseBlack | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F39 | — | 1 |
| horse | `097FC8` E3Horse | AltarESPMain.esp | 0 / 100 | F37 | — | 0 |
| horse | `01F11D` HorseBay | AltarESPMain.esp | 0 / 50 | F39 | — | 8 |
| horse | `0A55ED` HorseBay0StayCurrent | AltarESPMain.esp | 0 / 50 | F39 | — | 1 |
| horse | `0538A5` HorseBay0StayPut | AltarESPMain.esp | 0 / 50 | F39 | — | 0 |
| horse | `00CF22` HorseBayClaudeMaric | AltarESPMain.esp | 0 / 50 | F39 | — | 1 |
| horse | `01F11A` HorseBlack | AltarESPMain.esp | 0 / 50 | F39 | — | 5 |
| horse | `0538A6` HorseBlack0StayPut | AltarESPMain.esp | 0 / 50 | F39 | — | 0 |
| horse | `0BE331` HorseBlackCourier1 | AltarESPMain.esp | 5 / 100 | F57 | — | 1 |
| horse | `0BE547` HorseBlackCourier2 | AltarESPMain.esp | 5 / 100 | F57 | — | 1 |
| horse | `0BE54F` HorseBlackCourier3 | AltarESPMain.esp | 5 / 100 | F57 | — | 1 |
| horse | `0BE556` HorseBlackCourier4 | AltarESPMain.esp | 5 / 100 | F57 | — | 1 |
| horse | `015B92` HorseChestnut | AltarESPMain.esp | 0 / 50 | F39 | — | 4 |
| horse | `0538A7` HorseChestnut0StayPut | BetterCyrodiilTravel.esp | 0 / 50 | F39 | — | 11 |
| horse | `01F11E` HorsePaint | AltarESPMain.esp | 0 / 50 | F39 | — | 9 |
| horse | `0914D3` HorsePaint0StayCurrent | AltarESPMain.esp | 0 / 50 | F39 | — | 0 |
| horse | `0538A8` HorsePaint0StayPut | AltarESPMain.esp | 0 / 50 | F39 | — | 0 |
| horse | `altardeluxe.esp:014DCD` HorsePCArmoredAkatoshBayBravil | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCBayBravilScript | 0 |
| horse | `altardeluxe.esp:014DCE` HorsePCArmoredAkatoshBaySkingrad | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCBaySkingradScript | 0 |
| horse | `altardeluxe.esp:014DCF` HorsePCArmoredAkatoshBlackCheydinhal | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCBlackCheydinhalScript | 0 |
| horse | `altardeluxe.esp:014DD0` HorsePCArmoredAkatoshChestnutChorrol | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCChestnutChorrolScript | 0 |
| horse | `altardeluxe.esp:014DD1` HorsePCArmoredAkatoshOldNag | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCOldNagScript | 0 |
| horse | `altardeluxe.esp:014DD2` HorsePCArmoredAkatoshPaintBruma | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCPaintBrumaScript | 0 |
| horse | `altardeluxe.esp:014DD3` HorsePCArmoredAkatoshPaintLeyawiin | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCPaintLeyawiinScript | 0 |
| horse | `altardeluxe.esp:014DD4` HorsePCArmoredAkatoshPaintWeynon | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F39 | HorsePCPriorMaborelsHorseScript | 0 |
| horse | `altardeluxe.esp:014DD5` HorsePCArmoredAkatoshShadowmere | Unofficial Oblivion Remastered Patch - Deluxe.esp | 5 / 100 | F01, F08, F39, F47, F62 | HorsePCShadowmereScript | 0 |
| horse | `altardeluxe.esp:014DD6` HorsePCArmoredAkatoshWhiteAnvil | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCWhiteAnvilScript | 0 |
| horse | `dlchorsearmor.esp:00210F` HorsePCArmoredElvenBayBravil | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCBayBravilScript | 0 |
| horse | `dlchorsearmor.esp:002110` HorsePCArmoredElvenBaySkingrad | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCBaySkingradScript | 0 |
| horse | `dlchorsearmor.esp:002111` HorsePCArmoredElvenBlackCheydinhal | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCBlackCheydinhalScript | 0 |
| horse | `dlchorsearmor.esp:002112` HorsePCArmoredElvenlChestnutChorrol | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCChestnutChorrolScript | 0 |
| horse | `dlchorsearmor.esp:0034CC` HorsePCArmoredElvenOldNag | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCOldNagScript | 0 |
| horse | `dlchorsearmor.esp:002113` HorsePCArmoredElvenPaintBruma | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCPaintBrumaScript | 0 |
| horse | `dlchorsearmor.esp:002114` HorsePCArmoredElvenPaintLeyawiin | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCPaintLeyawiinScript | 0 |
| horse | `dlchorsearmor.esp:002115` HorsePCArmoredElvenPaintWeynon | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F39 | HorsePCPriorMaborelsHorseScript | 0 |
| horse | `dlchorsearmor.esp:002116` HorsePCArmoredElvenShadowmere | Unofficial Oblivion Remastered Patch.esp | 5 / 100 | F01, F08, F39, F47, F62 | HorsePCShadowmereScript | 0 |
| horse | `dlchorsearmor.esp:002117` HorsePCArmoredElvenWhiteAnvil | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCWhiteAnvilScript | 0 |
| horse | `altardeluxe.esp:014DD7` HorsePCArmoredMehrunesBayBravil | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCBayBravilScript | 0 |
| horse | `altardeluxe.esp:014DD8` HorsePCArmoredMehrunesBaySkingrad | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCBaySkingradScript | 0 |
| horse | `altardeluxe.esp:014DD9` HorsePCArmoredMehrunesBlackCheydinhal | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCBlackCheydinhalScript | 0 |
| horse | `altardeluxe.esp:014DDA` HorsePCArmoredMehrunesChestnutChorrol | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCChestnutChorrolScript | 0 |
| horse | `altardeluxe.esp:014DDB` HorsePCArmoredMehrunesOldNag | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCOldNagScript | 0 |
| horse | `altardeluxe.esp:014DDC` HorsePCArmoredMehrunesPaintBruma | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCPaintBrumaScript | 0 |
| horse | `altardeluxe.esp:014DDD` HorsePCArmoredMehrunesPaintLeyawiin | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCPaintLeyawiinScript | 0 |
| horse | `altardeluxe.esp:014DDE` HorsePCArmoredMehrunesPaintWeynon | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F39 | HorsePCPriorMaborelsHorseScript | 0 |
| horse | `altardeluxe.esp:014DDF` HorsePCArmoredMehrunesShadowmere | Unofficial Oblivion Remastered Patch - Deluxe.esp | 5 / 100 | F01, F08, F39, F47, F62 | HorsePCShadowmereScript | 0 |
| horse | `altardeluxe.esp:014DE0` HorsePCArmoredMehrunesWhiteAnvil | Unofficial Oblivion Remastered Patch - Deluxe.esp | 0 / 50 | F60 | HorsePCWhiteAnvilScript | 0 |
| horse | `dlchorsearmor.esp:000CE5` HorsePCArmoredSteelBayBravil | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCBayBravilScript | 0 |
| horse | `dlchorsearmor.esp:001BAE` HorsePCArmoredSteelBaySkingrad | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCBaySkingradScript | 0 |
| horse | `dlchorsearmor.esp:000CE7` HorsePCArmoredSteelBlackCheydinhal | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCBlackCheydinhalScript | 0 |
| horse | `dlchorsearmor.esp:000CE8` HorsePCArmoredSteelChestnutChorrol | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCChestnutChorrolScript | 0 |
| horse | `dlchorsearmor.esp:0034CA` HorsePCArmoredSteelOldNag | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCOldNagScript | 0 |
| horse | `dlchorsearmor.esp:000CE9` HorsePCArmoredSteelPaintBruma | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCPaintBrumaScript | 0 |
| horse | `dlchorsearmor.esp:001BAF` HorsePCArmoredSteelPaintLeyawiin | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCPaintLeyawiinScript | 0 |
| horse | `dlchorsearmor.esp:000CEB` HorsePCArmoredSteelPaintWeynon | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F39 | HorsePCPriorMaborelsHorseScript | 0 |
| horse | `dlchorsearmor.esp:000CE6` HorsePCArmoredSteelShadowmere | Unofficial Oblivion Remastered Patch.esp | 5 / 100 | F01, F08, F39, F47, F62 | HorsePCShadowmereScript | 0 |
| horse | `dlchorsearmor.esp:000CEA` HorsePCArmoredSteelWhiteAnvil | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCWhiteAnvilScript | 0 |
| horse | `04DE8E` HorsePCBayBravil | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCBayBravilScript | 0 |
| horse | `04E28B` HorsePCBaySkingrad | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCBaySkingradScript | 0 |
| horse | `04DE8F` HorsePCBlackCheydinhal | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCBlackCheydinhalScript | 0 |
| horse | `04DE90` HorsePCChestnutChorrol | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCChestnutChorrolScript | 0 |
| horse | `04DE91` HorsePCPaintBruma | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCPaintBrumaScript | 0 |
| horse | `05322D` HorsePCPaintLeyawiin | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCPaintLeyawiinScript | 0 |
| horse | `04DE8D` HorsePCWhiteAnvil | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F60 | HorsePCWhiteAnvilScript | 0 |
| horse | `01F11B` HorseWhite | AltarESPMain.esp | 0 / 50 | F39 | — | 3 |
| horse | `115E38` HorseWhite0StayCurrent | AltarESPMain.esp | 0 / 50 | F39 | — | 1 |
| horse | `0538A9` HorseWhite0StayPut | AltarESPMain.esp | 0 / 50 | F39 | — | 0 |
| horse | `0700D5` ImpLegionHorseAleswell | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `0700D1` ImpLegionHorseAnvil | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `18BA8B` ImpLegionHorseChey | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `18BA8A` ImpLegionHorseChorrol | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `0700D4` ImpLegionHorseCrossroads | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `0700D7` ImpLegionHorseFalls | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `0700D8` ImpLegionHorseGottshaw | AltarESPMain.esp | 0 / 50 | F62 | — | 0 |
| horse | `18BA8C` ImpLegionHorseLey | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `0700D6` ImpLegionHorseNikel | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `0700CE` ImpLegionHorseRidge | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `0700DB` ImpLegionHorseRock | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `0700D0` ImpLegionHorseRoxey | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `0700CF` ImpLegionHorseSardavar | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `0700D2` ImpLegionHorseSlope | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `0700D9` ImpLegionHorseVirtue | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `0700DA` ImpLegionHorseWell | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `0700D3` ImpLegionHorseWellspring | AltarESPMain.esp | 0 / 50 | F62 | — | 1 |
| horse | `littlelocations.esp:006E6C` LLVaingloryHorse | LittleLocations.esp | 0 / 0 | F39 | LLHorseScript | 1 |
| horse | `0C01AD` MQHorseJauffre | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F39 | — | 1 |
| horse | `0C01AC` MQHorseMartin | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F39 | — | 1 |
| horse | `05DCC9` MQHorsePaint0WeynonPlayer | Unofficial Oblivion Remastered Patch.esp | 0 / 50 | F39 | HorsePCPriorMaborelsHorseScript | 1 |
| horse | `07B78E` MS45HorseBlossom | AltarESPMain.esp | 0 / 50 | F39 | MS45DarMaHorse | 0 |
| horse | `knights.esp:000FA8` NDPrioryHorseBay | AltarESPMain.esp | 0 / 50 | F39 | — | 1 |
| horse | `knights.esp:000FA9` NDPrioryHorseChestnut | AltarESPMain.esp | 0 / 50 | F39 | — | 1 |
| horse | `knights.esp:000FA7` NDPrioryHorsePaint | AltarESPMain.esp | 0 / 50 | F39 | — | 0 |
| horse | `02D6DE` TestHorseSkeleton | AltarESPMain.esp | 0 / 50 | — | — | 0 |
| landdreugh | `fightersguildinfinitum.esp:0015B1` aaFGDreugh | FightersGuildInfinitum.esp | 100 / 100 | F65 | aaFGMonsterRewardScript | 0 |
| landdreugh | `01FF25` CreatureLandDreugh | ORWOUnleveled.esp | 100 / 100 | F01 | — | 178 |
| landdreugh | `03D79F` ICArenaLandDreugh | AltarESPMain.esp | 0 / 70 | F51 | ICArenaMonsters | 0 |
| landdreugh | `arenainfinitum.esp:005384` InfiniteArenaMonster04 | ArenaInfinitum.esp | 100 / 100 | F11 | aaCombatantScript | 0 |
| landdreugh | `03352E` TestLandDreugh | AltarESPMain.esp | 30 / 100 | F01 | — | 0 |
| mountainlion | `01E5FA` CreatureMountainLion | KrinikOblivionAI.esp | 50 / 75 | F01, F66 | KrinikOblivionAIPredator | 154 |
| mountainlion | `0872C3` DeadMountainLion | AltarESPMain.esp | 70 / 85 | F01 | — | 1 |
| mountainlion | `036627` FGC01MountainLion | AltarESPMain.esp | 70 / 70 | F01 | FGC01MountainLion1Script | 0 |
| mountainlion | `03662D` FGC01MountainLion2 | AltarESPMain.esp | 10 / 70 | F44, F01 | — | 1 |
| mountainlion | `036635` FGC01MountainLion3 | AltarESPMain.esp | 70 / 70 | F01 | FGC01MountainLion3Script | 0 |
| mountainlion | `03D79C` ICArenaMountainLion | AltarESPMain.esp | 0 / 70 | F51 | ICArenaMonsters | 0 |
| mountainlion | `arenainfinitum.esp:005386` InfiniteArenaMonster06 | ArenaInfinitum.esp | 100 / 75 | F11 | aaCombatantScript | 0 |
| mountainlion | `witherslodge.esp:011502` KrinikLodgeTestJuanMuontainLion | WithersLodge.esp | 0 / 100 | F58 | — | 0 |
| mountainlion | `witherslodge.esp:011505` KrinikLodgeTestKurtMountainLion | WithersLodge.esp | 0 / 75 | F58 | — | 0 |
| mountainlion | `witherslodge.esp:011504` KrinikLodgeTestMountainLion | WithersLodge.esp | 0 / 50 | F58 | — | 0 |
| mountainlion | `0CA004` MS47MountainLion | Unofficial Oblivion Remastered Patch.esp | 50 / 75 | F01, F59, F66 | — | 7 |
| mountainlion | `00A2AF` TestJuanMuontainLion | AltarESPMain.esp | 35 / 100 | — | — | 0 |
| mountainlion | `014835` TestKurtMountainLion | AltarESPMain.esp | 70 / 75 | F01 | — | 0 |
| mountainlion | `00BC4E` TestMountainLion | AltarESPMain.esp | 70 / 50 | F01 | — | 0 |
| mudcrab | `fightersguildinfinitum.esp:0015B4` aaFGMudCrab | FightersGuildInfinitum.esp | 100 / 100 | F65 | aaFGMonsterRewardScript | 0 |
| mudcrab | `000B7F` CreatureMudCrab | KrinikOblivionAI.esp | 10 / 0 | F01, F21, F24, F38, F53 | KrinikOblivionAIMudcrab | 309 |
| mudcrab | `18B72E` DeadMudCrab | AltarESPMain.esp | 15 / 100 | F01 | — | 0 |
| mudcrab | `arenainfinitum.esp:005388` InfiniteArenaMonster08 | ArenaInfinitum.esp | 100 / 100 | F11 | aaCombatantScript | 0 |
| mudcrab | `dangerous waters.esp:000801` KrinikWatersTestCreatureMudCrab12 | Dangerous Waters.esp | 85 / 100 | F01 | — | 304 |
| mudcrab | `0BE345` MQ15ParadiseMudCrab | AltarESPMain.esp | 100 / 100 | F01, F30 | — | 0 |
| mudcrab | `0BB9DB` TestCreatureMudCrab | ORWOUnleveled.esp | 100 / 100 | F01 | — | 11 |
| mudcrab | `091FC4` TestCreatureMudCrab12 | ORWOUnleveled.esp | 85 / 100 | F01 | — | 304 |
| murkdweller | `04424D` SE09BattleScalon01 | AltarESPMain.esp | 60 / 75 | F25 | — | 0 |
| murkdweller | `04424E` SE09BattleScalon02 | AltarESPMain.esp | 60 / 75 | F25 | — | 0 |
| murkdweller | `078C44` SE09Scalon01 | AltarESPMain.esp | 60 / 75 | F25 | SE09Scalon01SCRIPT | 0 |
| murkdweller | `011B7E` SECreatureScalonDementia1 | AltarESPMain.esp | 60 / 75 | F28, F01 | SEScalonScript | 0 |
| murkdweller | `011B7F` SECreatureScalonDementia2 | AltarESPMain.esp | 60 / 75 | F28, F01 | SEScalonScript | 0 |
| murkdweller | `011B80` SECreatureScalonDementia3 | AltarESPMain.esp | 60 / 75 | F28, F01 | SEScalonScript | 0 |
| murkdweller | `011B79` SECreatureScalonMania1 | AltarESPMain.esp | 100 / 60 | F28, F01 | SEScalonScript | 0 |
| murkdweller | `011B7A` SECreatureScalonMania2 | AltarESPMain.esp | 100 / 75 | F28, F01 | SEScalonScript | 0 |
| murkdweller | `011B7B` SECreatureScalonMania3 | AltarESPMain.esp | 60 / 75 | F28, F01 | SEScalonScript | 0 |
| murkdweller | `08E537` SEDireWarrenScalonManiaDead01 | AltarESPMain.esp | 100 / 60 | F01, F28 | — | 0 |
| murkdweller | `04FCA3` SEKnotboneScalonPatrol01 | AltarESPMain.esp | 100 / 60 | F01, F28 | — | 0 |
| murkdweller | `04FCAB` SEKnotboneScalonPatrol02 | AltarESPMain.esp | 100 / 60 | F01, F28 | — | 0 |
| murkdweller | `05290D` SEKnotboneScalonPatrol03 | AltarESPMain.esp | 60 / 75 | F01, F28 | — | 0 |
| murkdweller | `053042` SEKnotboneScalonPatrol04 | AltarESPMain.esp | 60 / 75 | F01, F28 | — | 0 |
| murkdweller | `04565D` SEMiriliScalon2 | AltarESPMain.esp | 0 / 75 | F29, F28 | — | 0 |
| murkdweller | `045D69` TestCreaturesScalonDementia | AltarESPMain.esp | 30 / 100 | F01 | — | 0 |
| murkdweller | `01804C` TestCreaturesScalonMania | AltarESPMain.esp | 30 / 100 | F01 | — | 0 |
| rat | `047B64` CGDomesticRat01 | AltarESPMain.esp | 0 / 0 | F36 | CGDomesticRatScript | 0 |
| rat | `02509B` CGRat01 | AltarESPMain.esp | 70 / 100 | F35 | — | 0 |
| rat | `04E870` CGRatAmbushA | AltarESPMain.esp | 0 / 100 | F35 | CGRatAmbushASCRIPT | 0 |
| rat | `0CD335` CGRatMagicTutorial | AltarESPMain.esp | 70 / 100 | F35 | CGRatMagicTutorialSCRIPT | 0 |
| rat | `066A05` CGRatPassive | AltarESPMain.esp | 5 / 100 | F35 | — | 0 |
| rat | `0387D8` CGScaredyRat01 | AltarESPMain.esp | 5 / 10 | F01, F35 | — | 0 |
| rat | `0521E3` CGScaredyRat02 | AltarESPMain.esp | 5 / 10 | F01, F35 | CGScaredyRate02Script | 0 |
| rat | `025314` CreatureRat | KrinikOblivionAI.esp | 100 / 70 | F01, F21, F24, F38, F53 | KrinikOblivionAIRat | 344 |
| rat | `026F5B` DarkRatSchemer | AltarESPMain.esp | 5 / 100 | F16, F43 | — | 0 |
| rat | `08DFE8` DASheogorathRat1 | AltarESPMain.esp | 5 / 70 | F01, F21 | DASheogorathRatScript | 0 |
| rat | `08DFE9` DASheogorathRat2 | AltarESPMain.esp | 20 / 70 | F01, F21 | — | 0 |
| rat | `03571F` FGC01Rat | Unofficial Oblivion Remastered Patch.esp | 0 / 100 | F01 | FGC01RatScript | 0 |
| rat | `03D793` ICArenaRat | AltarESPMain.esp | 20 / 100 | F51 | ICArenaMonsters | 0 |
| rat | `03C9C3` MS10Rat | AltarESPMain.esp | 20 / 100 | — | — | 0 |
| rat | `185412` MS47Rat | Unofficial Oblivion Remastered Patch.esp | 20 / 70 | F01, F59 | MS47CreatureScript | 7 |
| rat | `037331` RatDead | AltarESPMain.esp | 20 / 100 | — | — | 0 |
| rat | `06D107` SE11SanctifiedRat | AltarESPMain.esp | 50 / 70 | F01, F05, F21, F24, F38, F53 | — | 0 |
| rat | `0282F8` sewerHomingRat | AltarESPMain.esp | 50 / 100 | — | — | 0 |
| rat | `02DEF2` TestBasementRat | AltarESPMain.esp | 50 / 100 | — | — | 0 |
| rat | `028CA2` TestCreatureGroveRat | AltarESPMain.esp | 5 / 100 | — | — | 0 |
| rat | `0023CF` TestCreatureRat | ORWOUnleveled.esp | 100 / 100 | F01 | — | 336 |
| rat | `02ADD3` TestToddRat | AltarESPMain.esp | 5 / 100 | F01 | — | 0 |
| rat | `098303` TG08CreatureRat | AltarESPMain.esp | 20 / 70 | F01, F50 | — | 0 |
| rat | `li_empireheart.esp:000EF6` Trabbatus | LI_EmpireHeart.esp | 0 / 0 | F36 | CGDomesticRatScript | 0 |
| sheep | `0151DD` CreatureSheep | AltarESPMain.esp | 5 / 5 | F39 | — | 144 |
| sheep | `05D558` CreatureSheepRam | AltarESPMain.esp | 10 / 25 | F39 | — | 141 |
| sheep | `08592D` Dark17SheepDead | AltarESPMain.esp | 5 / 5 | F01 | — | 2 |
| sheep | `026AFB` DASheogorathSheep | AltarESPMain.esp | 0 / 0 | F39 | DASheogorathLivestockScript | 5 |
| sheep | `098178` FGD08Sheep | AltarESPMain.esp | 5 / 5 | F39 | — | 7 |
| sheep | `03001E` SakeepaSheep | Unofficial Oblivion Remastered Patch.esp | 0 / 0 | F15, F39 | MS47AleswellActorScript | 3 |
| sheep | `03001F` SakeepaSheepRam | AltarESPMain.esp | 5 / 80 | F15, F39 | MS47AleswellActorScript | 1 |
| sheep | `07BABC` SanguineSheep | AltarESPMain.esp | 0 / 0 | F04, F39 | DASanguineRoseCreatureScript | 0 |
| sheep | `li_empireheart.esp:008B3F` SheepLoki | LI_EmpireHeart.esp | 5 / 35 | F39 | — | 0 |
| sheep | `li_empireheart.esp:008B3D` SheepLottie | LI_EmpireHeart.esp | 5 / 5 | F02, F23, F39 | — | 0 |
| sheep | `li_empireheart.esp:008B3B` SheepLucy | LI_EmpireHeart.esp | 5 / 5 | F02, F23, F39 | — | 0 |
| sheep | `094BCD` ShipSheep | AltarESPMain.esp | 5 / 5 | F39, F46 | — | 0 |
| sheep | `02500E` TestCreatureSheep | AltarESPMain.esp | 0 / 0 | — | — | 0 |
| sheep | `025740` Testsheep | AltarESPMain.esp | 0 / 0 | — | — | 0 |
| sheep | `0294A5` UurasSheep | AltarESPMain.esp | 0 / 0 | F39 | UurasSheepScript | 5 |
| sheep | `0294A6` UurasSheepRam | AltarESPMain.esp | 5 / 80 | F39 | — | 1 |
| sheep | `026D68` WabbajackSheep | AltarESPMain.esp | 0 / 0 | F39 | WabbajackCreatureScript | 0 |
| sheep | `02738A` WeynonPriorySheep2 | AltarESPMain.esp | 0 / 0 | F39 | — | 1 |
| sheep | `027388` WeynonPriorySheepRam | AltarESPMain.esp | 5 / 35 | F39 | — | 1 |
| slaughterfish | `01FF21` CreatureSlaughterfish | KrinikOblivionAI.esp | 100 / 100 | F01, F21, F24, F38, F53 | KrinikOblivionAIPredator | 133 |
| slaughterfish | `18D31D` DeadSlaughterfish | Unofficial Oblivion Remastered Patch.esp | 70 / 75 | F01 | — | 7 |
| slaughterfish | `dangerous waters.esp:000800` KrinikWatersTestCreatureSlaughterfish | Dangerous Waters.esp | 70 / 100 | F01 | — | 133 |
| slaughterfish | `dangerous waters.esp:000802` KrinikWatersTG09CreatureSlaughterfish | Dangerous Waters.esp | 70 / 75 | F01 | — | 133 |
| slaughterfish | `068827` SQ09Slaughterfish | AltarESPMain.esp | 70 / 75 | F01 | — | 0 |
| slaughterfish | `068828` SQ09SlaughterfishAdult | AltarESPMain.esp | 70 / 75 | F01 | — | 0 |
| slaughterfish | `068829` SQ09SlaughterfishBroodMother | AltarESPMain.esp | 70 / 75 | F01 | — | 0 |
| slaughterfish | `068826` SQ09SlaughterfishSpawn | AltarESPMain.esp | 70 / 75 | F01 | — | 0 |
| slaughterfish | `068825` SQ09SlaughterfishYoung | AltarESPMain.esp | 70 / 75 | F01 | — | 0 |
| slaughterfish | `04895F` TestCreatureSlaughterfish | ORWOUnleveled.esp | 70 / 100 | F01 | — | 133 |
| slaughterfish | `18BA1E` TG09CreatureSlaughterfish | AltarESPMain.esp | 70 / 75 | F01 | — | 0 |
