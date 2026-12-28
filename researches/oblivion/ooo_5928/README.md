# Oscuro's Oblivion Overhaul Remastered FULL · 28 December 2026

[Request](../../../PROJECT_HISTORY.md#28-december-2026--separate-ooorf-survey) · [Nexus 5928](https://www.nexusmods.com/oblivionremastered/mods/5928) · [author tracker](https://devakm.github.io/devnull/OOO/OBR/index.html) · [release history](https://devakm.github.io/devnull/OOO/OBR/changelog.html#beta1.1).

## Scope of the survey

[Owner reply to issue 44](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/44#issuecomment-8144888621), 28 December 2026 11:54 Minsk, confirmed in chat at 15:22. Treat specific mechanics as individual proposals. Check what each one adds to the world, lore fit, implementation cost and conflicts with existing systems. The survey is not approval to include the overhaul or any particular feature. Preserve the player's feedback and the owner's reply in the original thread.

## Reproduce the private report

Run `python -B -X utf8 researches/oblivion/ooo_5928/build.py` from KUMM, using Python with BeautifulSoup and Pillow. The input snapshot is in .work/coord30/ooo. Preserve it and the resulting ooo_5928.html. The HTML template contains markers for data and images. Distribute only the assembled page through the existing private phone server under house rule 57, with the same filename. The earlier interactive decision page is independent.

* nexus.json is the public GraphQL game 7587, mod 5928 response. Nexus beta1 file 24809 contains the playable mod. The author states that GitHub beta1.1 separates diagnostics without changing the game files.
* index.html, overview.html, new-stuff.html, dependencies.html, install.html, changelog.html and spawn-danger.html are the author's pages from the tracker directory. Nine original JPEGs are retained separately with their source URLs and digests in sources.json. The gallery belongs to the author. No game assets or mod archive are included in this repository.
* [Spawn Danger](https://devakm.github.io/devnull/OOO/OBR/spawn-danger.html) supplies the JSON payloads in spawn-danger/beta1.js and spawn-danger/vanilla.js, stored locally as spawn_beta.js and spawn_vanilla.js. The builder parses data only. For each eligible point take the probability of exceeding the selected threshold. Compute one minus the product of the probabilities of no qualifying encounter, with each list repeated according to its point count. Reject invalid probabilities. Do not turn missing source locations into zeroes. A displayed zero does not establish safety. These are author-model calculations, not a result for the combined mod pack.
* Local evidence in .work/coord30/nexus30/ooo_overlap.md and .work/coord30/vault30/{OOORF,SPAWN,OOO_SAVE_CHECK}.md covers f17 and d8 Full variants. 64 d8 list names match the author's table. Of those, 55 differ between the author datasets. These counts do not measure actual record conflicts. Verify the list rules and MSPR versus the requested injector on an isolated stand before a compatibility claim.

## Acceptance

The private HTTPS response matched the generated file. Chrome at 320, 390 and 1280 pixels opened all six sections, decoded the gallery, filtered 38 cards, kept and removed a local bookmark, expanded quest hints, enlarged an image, searched 42 sets, checked all 17 sites and changed the level and threshold. All 42 group anchors exist. No browser errors or horizontal overflow in those runs. Independent level 15 checks for level 21 or above give 49.68417% in Deep Cover Cave and 71.79444% in Drowned Hopes Cave. The page rounds these to 49.7% and 71.8%. No votes or installation actions.
