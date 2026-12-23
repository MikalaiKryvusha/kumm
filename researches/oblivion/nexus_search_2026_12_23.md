# Search of Nexus for more good mods, December 2026

> **Created:** 2026-12-23 21:13 +03:00 · **Parent:** [index of the Oblivion researches](RESEARCH_INDEX_ru.md)
> **Status:** paused at the first sieve, by titles and summaries only. No file of a mod below was opened, nothing here is a recommendation yet.
> **Outbound:** [cards](../../ideas/oblivion/README.md) · [earlier candidates](../../games/OblivionRemastered/PACK_CANDIDATES.md) · researches 86 and 89 of OblivionRemastered

[OWNER] 23 December 2026 20:52 Minsk · «и нужно будет сделать размедку по нексусу, какие есть ещё хорошие моды, делающие полезное, улучшающие игру и удобство от игры, не конфликтные, полезные».

**Paused** for the repair of the foliage motion, which Nikolai ordered on 23 December at 21:12.

## What was looked at

- The whole public list of the game by the open GraphQL of Nexus, 23 December 2026, 21:11: 4465 mods. On 12 December there were 4433.
- 370 numbers are named somewhere in our documents, 108 of them in the guide of the pack. They were left out.
- Read by title and summary: all published since 12 November 2026 (113, of them 90 not named by us), all older ones updated since October 2026 and not named by us (126), and of the 3744 older ones those with 40 endorsements or more outside armour, weapons, bodies, faces, presets, homes and cheats.
- Not read: older mods with fewer than 40 endorsements, the categories just named, adult pages.

## Kept for the check by files

| For what | Numbers |
|---|---|
| Faults of the game | 5874 sound of Welkynd and Varla stones · 5891 gas traps that hurt the whole cell · 5759 Shield effect that wears armour out · 5865 amulet that stands off the neck · 5672 stretched skeletons near Fort Homestead · 5756 hair through helmets · 5732 windows of the captain's cabin · 5689 fire of the Anvil lighthouse · 5728 muffled voice in Nenalata · 5720 echo in the Arboretum · 4978 container and inventory menu · 4994 icons of active effects · 2195 enemies woken through walls · 4433 guards after the end of a fight · 998 Finger of the Mountain · 5262 grass on the streets of Leyawiin · 5505 dry wells · 5213 braziers without wood · 5577 and 5532 white glare of clutter and glass · 5229 glow of Nirnroot · 4676 engine side fixes |
| Convenience | 5727 marks for entered and cleared dungeons, beside it 3786 · 5767 and 5763 lines without a voice stay readable, many of our quests have none · 5876 search in the journal, inventory and magic · 5873 remembers the arrows · 2980 with 2982 unread books glow · 2369 names the key of a lock · 1222 safe containers · 3978 up and down in water by keys · 5872 and 5686 put scattered things back · 1644 fewer questions while trading · 3769 lists scroll faster · 2202 small icon for a save · 4303 placing of things · 5716 colours of soul gems · 4756 effects of plants on the HUD · 2954 filters of alchemy |
| Life of the world | 234 greetings of passers-by · 5349 idle lines of named people · 4957 sounds of containers · 4650 road signs · 5880 aged paper of notes · 4177 walk into a gate |
| Large, each a decision of its own | 5839 body in first person · 5893 and 5688 fighting from the saddle · 5884 guard against crashes of UE4SS scripts |

## State of the 31 he chose, 23 December 2026, 23:05, seat mods31

- **Page for him:** [verdicts](nexus_verdicts_ru.html), not shown to him yet. Each mod has its [card](../../ideas/oblivion/README.md#the-31-mods-he-chose-on-23-december-2026) with files, conflicts, faults and what is open.
- **Read whole, 27 and 5886:** page, comments, bugs, files. By the content: records field by field against the load order of Full, materials and forms value by value, levels object by object, sounds measured, sources of 4978, 4994, 5759 read, the guards of 5884 read in its machine code.
- **Not finished, 3:** 4676 (990 assets of its Primary archive, 18 forms), 2369 (source on GitHub), 5873 (library without a source). Of 5767 the library is not read, only its page.
- **Nothing has been in the game.** The common smoke of all «take it» waits for the queue, house rule 46. For 0.4.5 only small ones: 5532, 5720, 5728, 5262, 5732, 4433, 5891, 5689, 5577 without its alembic glass if that is gone, then 5759, 4994, 4978.
- **Files:** `.work/nexus31/zip` holds the versions made for 1.512, `zip2` the Lua of 3786, `other_versions` the wrong ones, they can go. `x/<number>` the unpacked, `pages/<number>.txt` the whole pages, `out` unpacked assets beside the game's own (`out/stock`). `scripts`: `differ.py` and `jdiff.py`, `mic.py`, `props.py` for assets, `rec.py`, `placed.py`, `gmst.py`, `scpt.py` for plugins, `sig.py`, `sites.py`, `xref.py`, `callers.py` for libraries, `cards.py` makes all cards, the index and the page from one table.
- 🔴 **The file named automatically was the wrong one for eight mods:** electionis publishes NEW for 1.512 beside OLD, two had their source on top, one another plugin.

## Next step

For each kept number: the file by `node kumm.mjs get <id> --game oblivionremastered`, its own empty folder, assets and records against Full 0.4.4 `cand5`, Posts with the author's answers, Russian text. Seven good ones for Nikolai are better than thirty. The refused ones of 86, 92, 97, 99, 102 and plan 104 stay out.
