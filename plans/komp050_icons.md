# KrinikOblivionIcons for Full 0.5.0

## Live review batches on 26 December

Private release branch through 4fbf57e, 13:32:41 Minsk snapshot. 490 selected pictures, 21 rings, 297 retained, 203 pending. The 13:18 and 13:30 batches were 5930961 and 10f4a7e. The 13:32 batch used one snapshot of page 5 for both application and verification. Four icon checks passed each time. The live game remains on t12 until the next composition.

The owner can revise a choice while a batch is being read. On item 489 the selected shot changed from А to Д before the previous batch was staged. The older writer skips retained originals. A skip will preserve a provisional edit still on disk. Use one immutable decision snapshot per batch, compare the selected sources with each changed file, and compare retained choices against the actual original in the release tree. For 489 the restored source matches 3f298c7 and its original index entry. Reconcile later decisions as a new batch.

[OWNER] 26 December 2026 13:02 Minsk · «Сделай в KrinikOblivionIcons ленивую загрузку по порядку по одному элементу. На медленном интернете ничего загрузиться не может»

INTENT: the online review sends 46,516,185 bytes before rendering the first item. Serve a compressed index and fetch the pictures for one visible item at a time in display order. Preserve offline snapshots, identity, decisions, selection, comparison, comments, filters and detail view.

- [x] Tested a cold mobile view over throttled HTTPS. No embedded image payload in the index, one active artwork transfer, no distant cards before scrolling. Search, scroll, retry and state restoration verified in the [run report](../testcases/reports/2026-12-26_komp050_remote_icons.md).

[OWNER] 26 December 2026 12:43 Minsk · «Откроешь мне через ремоут ллм и тейлскейл сайт с иконками? Я бы дальше отсматривал»

- [x] Restore the two private review pages for the owner. Use separate Tailscale Serve HTTPS ports, preserve RemoteLLM on 8443, test the rendered pictures and saved counts, then send both links in RemoteLLM. No public listener. [Serve identity headers](https://tailscale.com/docs/features/tailscale-serve), checked 26 December. The app binds only to loopback and accepts the current device owner's login on the exact HTTPS host. Match the write origin to the accepted host. [Results and restart procedure](../testcases/reports/2026-12-26_komp050_remote_icons.md).

Created 25 December 2026 Minsk. Parent [release 186](../../OblivionRemastered/plans/186_EPIC_komp050_release.md). [Earlier work](../researches/oblivion/KOMP_CLOTHES_ICONS.md), [comparison](../reports/komp050_icons_ru.html), [cases](../testcases/TC_komp050_inventory.md).

Achieve original inventory pictures made from the models of all item families in Full, with no OblivionUI archive or art dependency. Preserve approved art, item data, language choice, Fixed and frame time. The pack carries cooked textures. No capture code, polling or game thread callbacks in the product.

[OWNER] 17:20 Minsk · «ООчень нравятся твои варианты иконок. Снимаем для всех предметов. Выкидываем мод OblivionUI» · «Делаем наш мод KrinikOblivionIcons»

[OWNER] 17:22 Minsk · «и старайся делать красиво, включай дизайнерское и художественное чувство прекрасного» · «щиты я не понял, зачем ты наклонял правда»

🔴 **How a picture is chosen, his own rule.** [OWNER] 25 December 2026 23:01 Minsk · «есть да, где пересвечено, я вижу, что я выбираю где предмет имеет глубину, фактуру, насыщенный темный, но не перетемненный». Depth, surface, a rich dark that is not too dark, nothing overexposed. Above every number and every rule of a family. A blade gleams.

📖 **The guide of the mod,** how it is shot, in which light and how a picture is chosen: [manuals/krinik_oblivion_icons](../manuals/krinik_oblivion_icons/README.md), his order of 25 December 2026 23:37 Minsk.

## Plan and gates

### All shields against the arm of the hero, 25 December 2026, 20:21 Minsk

[OWNER] 20:21 Minsk · «Все щиты полностью перепроверить, как они сидят в руке героя. Подозреваю, что ты их вверх ногами наснимал»

The truth is the arm and not the emblem. Every shield of Full is put on, raised to a block and photographed, and the axis of its model that points up is read from the component. Then the up of every picture is compared with it, the ones of t9 and the 25 repaired in 1a6ee6f. The spike of the Grummite shield points down by his earlier word, it is compared too and named to him if the arm says otherwise.

[OWNER] 20:47 Minsk · «надавал много ещё оценок и комментариев» · «работаем, чтобы обновить мне HTML». So the outcome of this batch is a renewed HTML page for him with every repaired picture beside the old one, all remarks given until then included.

[OWNER] 20:48 Minsk · «По всем поножам: мне там одни понравилось, как ты боком снял, давай все так попробуем». Every pair of greaves is taken from the side like number 144, the Imperial Watch, 60 degrees.

[OWNER] 20:50 Minsk · «что-то мог одобрить случайно, но ему нужно переснятие по комментариям, которые в других предметах давал». A remark of his is a rule for the whole family. Every one of the 1011 pictures is held against the rules below, an accepted one too, and what breaks a rule is retaken and shown to him in a group of its own.

[OWNER] 21:02 Minsk · «можешь вообще все снимки проверить, может ещё где-то не успели прогреть». The pictures were taken from the coarse geometry, EXP-0873, he has been told at 21:01. All 1011 are taken anew with a warm camera, the accepted ones from their own view: `.work/redo050/again.py`, each new picture is held against the old silhouette.

[OWNER] 21:03 Minsk · «http://127.0.0.1:50968/ этот документ считаем устаревшим, переверстаешь новый». The page on 50968 is history, its answers in `interviews/decisions/komp050_icon_review.json` stay as the task of this batch. A new page is laid out for all 1011 pictures.

[OWNER] 21:04 Minsk · «и назвать его по моду KrinikOblivionIcons», the name of the new page · «тут свет неудачно, тень большая вверху» with the shield of Akatosh and the dwarven one as Codex had turned them after the shot. 21:06 on the new shield of Akatosh of run sh1 · «вот это, например, суппер красивый свет» · «старайся сразу исправлять такие неудачные кадры, где свет неполучился». So the five lamps of `komp_icon_shot.py` stay as they are, that shield is the example, and every picture is asked for its light: a dark upper part, black holes, white spots. The light falls from above in every picture: the thing is laid the right way up before the shot, never after it.

[OWNER] 21:19 Minsk on the rings as portraits with the lamps of `studio` · «что-от нехорошо со светом у колец» · «слишком много теней» · «мне не нравятся такие тени» · «можно сделать больше рассеяного света равномерного?». 21:20 «и можно камеру чуть-чуть ниже, не так резко сверху на кольцо смотреть?» · on the signet of Indarys «да, это неправильно повернуто», its seal stands 85 degrees aside of the model. Four sets of lamps changed nothing: polished metal mirrors the sky, and its lower half is black, see below.

[OWNER] 21:21 to 21:38 Minsk on the rings · «на примере одного кольца сделай варианты расположения камеры и света» · «может нужно в каком-то особом помещении снимать?» · «полностью белом, или молочном, или еще каком-то» · on В2, the camera at 26 degrees, «то ничего так» · «в молочной комнате пересвеченное получилось» of the strengths 300 to 15000. The way: [notes on product photography](../researches/oblivion/KOMP_PRODUCT_PHOTOGRAPHY_ru.md). The rings stand upright in the world, `.work/redo050/rings3.sh <strength>`. Of the strengths 6, 15 and 30 he praised 30, 21:42 «Вот!!! Мягкие тени суппер!!!», and then took 15, 21:43 «можно даже средние тени, они чуть-чуть более выразительные».

[OWNER] 22:01 Minsk on the rings «кольца получились  ОХУЕЕННО!» · «есть идея, как стекло сделать более заметным? может в помещение поставить стеклянные объекты? или исскуственно добавить эффекта на стекло?» · 22:05 «Темный край и блики», row В of `.work/redo050/glass3.py`. The mask of a shot knows stiff things alone. The same view with a stiff stuff on every slot of the bulb gives its outline and its gleams, a dark edge is laid along the outline.

[OWNER] 25 December 2026 22:32 Minsk · «а стрелы приблизишь? ты же видел мои комментарии». He had seen a working sheet with the raw shots of the long run. All 16 arrows stand close to the head since 22:33, `near.py` cuts them from the warm shots, each checked by name. Shovel and pitchfork follow the broom, his remark 612 «Ближе к концу метлы»: long thin tools are shown close to the working end.

[OWNER] 25 December 2026 22:34 Minsk on the iron bow «тетивы пропали, плохо» · 22:35 on the bow of the Order «и тут не видно тетивы». The string is whole in the pictures, one or two dots wide and nearly black: on the parchment of the inventory it is thin, on the dark working sheet it was gone. `strings.py` draws it anew under every bow, a light core with a dark edge, along the line of its own string. Working sheets have the parchment of the inventory as their ground since then.

🔴 [OWNER] 25 December 2026 22:43 Minsk on the steel dagger, short sword and axes, old beside new · «слева лучше, блеск клинка» · «слева сильно лучше» · 22:44 «я к чему это: одинаковый алгоритм не есть одинаково хорошо для всех вещей» · «нужно оценивать субъективно по получающейся красоте». A number finds what looks suspicious and never chooses. Every picture is chosen by eye among several shots and the old one, what is more beautiful stays, the old picture too. The cause at the steel: `brighter()` of `again.py` had taken the gleam for a burnt spot and lowered the exposure by one step, and the sky of the long run was darker than at 17:30. Metal needs its gleam.

[OWNER] 25 December 2026 22:50 to 22:51 Minsk · «справа красивее» three times: greaves 144 at -4 and not -5, the brown book 607 at -5 and not -3.6, the raw diamond 476 at -6 and not -4.6. Of two lights he takes the one with the deeper shadow and the richer surface, and metal with a gleam. · 22:50 «можешь в html странице давать мне выбирать, если сомневаешься»: where the eye of the agent is in doubt, the page offers the shots themselves, first group «Выбор за вами».

[OWNER] 25 December 2026 22:51 to 22:53 Minsk · «левое самое красивое» on the violet dress 454 at -3.9 of -3.9, -3.3, -5 · «левое красивое» on the robe of the King of Worms 408 at -3.1 of -3.1, -2.5, -4 · «темные правые варинаты красивые» on the axe of madness 864 and the mace 865 at -5 · «чувствуешь класс субъективной красоты?». [AI] What his choices have in common: a deep shadow beside a light, gold glows when it is dark around it · the surface is seen, too much light makes a thing flat · blackness without a surface is no shadow, cloth has to show its weave · steel lives by one white streak. [/AI]

[OWNER] 25 December 2026 22:56 Minsk on eight weapons in six lights, `steel.py` · the battle axe «третий справа самый красивый», milk room at -5 · the dagger, the war axe and the glass hammer «второй справа», milk room at -5.6, the axe with the old picture as its equal. Each time the shot with the deepest shadow and a burning edge. The gleam had gone because noon is set once at the start of a shoot while the clock of the game goes on. `komp_items_shoot.py` sets noon before every batch now. All weapons are taken twice more in the milk room, `choose.py`. · 22:57 «чувствуешь, что я выбираю?». [AI] The thing has to look heavy, costly and real: dark warm wood, deep metal, one burning edge. [/AI]

[OWNER] 25 December 2026 23:33 Minsk · «Мо многих старых свет лучше, они светлее, фактура эфейса видна, а многие новые лучше в том смысле что прогрузилась прогретам 3D модель, но ты свет испортил» · 23:36 «нужно было предусмотреть, чтобы был свет постоянный, а ты позволил движущемуся солнцу испортить съемки» · 23:44 on the grummite mace 859 «некоторые предметы в полдне смотрятся пересвеченными, тут вот явный пример справа». 23:45 on the cleaver 857 «и этот» · 23:45 «но в стальном полдень луше» · «и многое красное оружие, дреморское - оно более устрашающее, когда чуть меньше света». The light brings out the character of the thing, the table is in the guide. All stiff things are taken at a steady noon, and once more half a step darker, `noon.py`. Which of the two stands is chosen by eye.

🔴 [OWNER] 25 December 2026 23:50 Minsk · «короче, делайте мне с прогретой геометрией несколько вариантов по свету, я буду выбирать и нажимать ПРИНЯТО». From here on he chooses the light of every thing himself. The agent advises one shot and never decides alone. A letter means the same light on every card, but for the shadow of the clouds, which changed the noon by up to 1.4 times and was taken away on 26 December 2026 at 02:06: А noon at -5, Б half a step darker, В the milk room, Г the evening of the long run, Д the picture of the pack for comparison, its model is the coarse one. A light that looks like another one of the same thing is left out. `picks_all.py` lays the shots, `page7.py` the page.

- [x] Page 2, weapons, 135 things, port 50971, opened for him at 23:57. Walked before by `walk7.cjs`, all cases pass. Answers: `interviews/decisions/KrinikOblivionIcons_2.json`. **All 135 are answered at 00:14, all accepted,** [OWNER] 26 December 2026 00:15 Minsk · «вроде сделал». Which light he took for which material stands in the guide
- [x] Page 3, port 50972, opened at 00:15: shields, rings, amulets, greaves, hoods, glass and what was turned, 201 things with one light each, beside 24 clothes he has accepted before. Walked before by `walk8.cjs`
- [x] Page 4, port 50973, opened at 00:58, 695 things, 440 open: first the 38 shields lighter and the eight things he sent back, then the red weapons and 13 weapons shot anew, then the rest, the clothes he has accepted before at the end. Helmets and metal have the soft light too, 25 black things one a step lighter. All cases of `walk7.cjs` pass. Answers: `interviews/decisions/KrinikOblivionIcons_4.json`
- [x] The shoot is over, run sh4 closed at 00:56, verified 64. Every shot is cut, a new one needs a new start
- [ ] **All 38 shields once more, lighter,** [OWNER] 26 December 2026 00:17 Minsk · «щиты темноваты», the same word stands on ten cards of page 3. Four lights each, two of noon at -4.3 and -3.6, two of the milk room at -5 and -4.4, `shields7.py`, they come on page 4
- [ ] **The tear of Garridan, 706,** [OWNER] 26 December 2026 00:22 Minsk · «было по свету лучше, давай попробуем как было, но кончиком вперед, и вообще несколько вариантов нужно». Eight shots with the tail to the viewer, `tear7.py`. 00:40 on the first five, he sees the sheets: «капли пересвеченные, нужно больше тени». The camera had gone round to the lit side. So the thing is turned and the camera stays where the old light was, `last7.json`, page 4. The lockpick 676 is turned already, `fixes7.json`
- [ ] **Page 3 is answered, 00:24 Minsk, 181 accepted, 21 sent back.** [OWNER] 26 December 2026, on the cards: 709 nirnroot «батвой вправо нужно» · 741 scythe «можно верх оставить как у лопаты, метлы» · 772 cheap wine «этикеткой к камере повернуть» · 775 pelt of the wolf «некрасиво, нужны несколько вариантов», 00:41 on the shot 20/40 with the long hair to the left «вот этот мех должен вниз смотреть» · 15 shields «темновато». Shots in `more7.py`, all of it comes on page 4
- [ ] My own faults, found on a sheet of kin and not by him: hoe 665 and rake 728 had been cut from the wrong side by the fitting of `again.py`, score 0.42 and 0.25. Below 0.6 the score says look, not take
- [ ] What he sends back with «Заменить» gets further lights and a page of its own
- [x] **Page 4, the first 70 of 440, all accepted.** [OWNER] 26 December 2026 01:09 Minsk · «немного выбрал иконок, остальные выберу позже» · 01:10 «продолжаем делать сборку». So the 341 pictures and 21 rings with his yes went into the private branch, 965ef8e, `put7.py go part`, and t10 does not wait for the other 370. The tear of Garridan: he took the old picture
- [x] Seen in the running game, t10, 26 December 2026 01:35: eight shields the right way up, nine weapons, every string, the Amulet of Kings, stills `.work/t10_look`. 892, the claymore, is thin and dark in the list, for his eye
- [x] Page 5, port 50974, 01:49: only what is open, 267 things, [OWNER] 26 December 2026 01:48 Minsk · «отсортируешь? оставишь то, что не одобрил еще». The Mysterium Xarxes, 707, «вверх ногами», stands right now
- [x] **Books seen a little from below: 16 of 17 were right already.** [OWNER] 26 December 2026 01:54 Minsk, on the card of 707 · «все книги переснять, на них нужно смотреть слега снизу, а не как тут ты смотришь слегка сверху» · 02:10 «У тебя многие книги уже были правильно сняты». The view 86/68 shows the lower edge of a book. The model of the Mysterium Xarxes, 707, has its sign upside down there, its shot was turned by 180 degrees afterwards, so the upper edge stood on top. His yes to the other 16 stands
- [x] 457 pictures and 21 rings with his yes are in trial pack t11, in his game since 26 December 2026 03:29, 52 of them seen in the bag
- [x] **Page 6, port 50975.** Three choices saved. At 12:58 Minsk on 26 December the owner selected А for 707, Mysterium Xarxes. Applied via `put7.py go part` to the release branch in fc961c3. Only this artwork and its index changed. All four test_krinik_icons.py checks passed. The installed t12 predates this choice. Keep 595 and 603. No wider change requested.
- [ ] Behind the rest of his answers: `put7.py look`, then `go`. It reads all three pages, a later page wins over an earlier one, a letter means that very shot

[OWNER] 25 December 2026, first page, answers saved until 23:49 · on 885, 967, 969 «может старый в более низком качестве, потому что не было прогрева, но свет на эфейсе луче» · 970 «в старом геометрия испорчена, но свет лучше. нужно переснимать» · 972 «не хватает света в новом, слишком темный» · 973 «новый слишком темный». So the red weapons lie between noon and the evening light, and the evening one is too dark for them.

**The rules of his remarks, 16:47 to 20:50.** [AI] Gathered from his comments on the page, the words are in `interviews/decisions/komp050_icon_review.json`.

| Family | Rule |
|---|---|
| Shields | the front to the camera, no turn, the top as on the arm of the hero |
| Greaves | from the side like number 144 |
| Helmets and hoods | the face to the right |
| Whole outfits | close, like the dresses, the legs are cut off |
| Swords, daggers, axes, arms of the gatekeeper, torches | the point or the head up to the left, the flat side seen, a curved blade with its belly down |
| Staffs and arrows | close to the head, not the whole length |
| Bows | the arc up to the left, the string below and seen on any ground, a light core with a dark edge |
| Tools, spoons, ladles, kitchen knives, oars, broom, shovel, pitchfork | the working end up to the right, close to it, the scythe at its blade too. Pickaxe, hammer and sickle stand upright, he has accepted them |
| Keys and what is shaped like one, the lockpick too | the bit up to the right. [OWNER] 26 December 2026 00:20 Minsk · «отмычка это почти ключ, так что вправо вверх должна смотреть» |
| Rolls of cloth, yarn | aslant, going away from the viewer |
| Stones of souls, welkynd and like stones | upright |
| Flat things, tablets, stars, panels | parallel to the picture |
| Amulets | the face to the camera, the chain up |
| Plants | the root down. The nirnroot with its leaves to the right |
| Bottles | the label to the camera |
| Books | seen a little from below, the lower edge shows, the sign on the cover the right way up. A model with its sign upside down is turned itself, `0 0 0 0 180 0 1`, never the finished shot |
| Pelts | the long hair down, several ways, he chooses |
| Glass | is seen: a dark edge and gleams, `glass3.py keep В` |
| Rings | portrait, the stone up, soft even light from all sides, no deep shadows |
| Light | from above, no large shadow over the upper part of a thing. A blade gleams, white on steel is no fault |
[/AI]

20:46, first two shields on the arm in the running game, run sh1 of `testcases/tools/komp_shields.py`: socket `Shield_Socket`, the Z axis of the model points to the ground, -0.96, the front is +Y. Every shot had +Z on top, so he is right, they were taken upside down.

- [x] Table: shield, up of the model in the block, angle of the picture against it, verdict. 20:58, run sh1, 37 of 37 models have the same up, the Z axis of the model points to the ground. So all pictures of t9 stood on their heads. Codex had turned 24 of them rightly, 14 were left as they were: amber, Amelion, Blackwood, Blades, chain, Chorrol, fur, grummite, Imperial Watch, iron, leather, legion, mithril, orcish. Leyawiin showed another model. Numbers in `.work/rings050/runs/sh1/shields.json`, [the method](../researches/oblivion/KOMP_CLOTHES_ICONS.md)
- [ ] Every wrong picture cut anew from its shot with the right turn, shown to him old beside new beside the arm

### Ring portraits, 25 December 2026, 20:13 Minsk

[OWNER] «по всем кольцаv предложение: давай их все попробуем в таких ракурсах переснять». Two jewellery references, a clear stone and a violet stone. Keep the actual game model and metal. The stone faces the viewer above the opening at about twelve o'clock, the band forms a tall ellipse with the bottom toward the lower left. Keep transparency and compare both the inventory size and a close view.

- [ ] Before the next scheduled shoot, read .work/team047/TO_CODEX.md. Use .work/icon_review/rings_portrait_pilot.json on the guarded hidden desktop via komp_items_shoot.py. Three poses of three real models, followed by rings_portrait1.json through rings_portrait3.json for all 34 paths. Use the specified turn in the cut. Treat the angles as candidates until seen. Correct the pose of signet rings independently. Show the comparison with existing icons and preserve the current files pending selection. Plans verified for 34 distinct labels, 9 pilot shots. No portrait capture yet.

### Full gallery review, 25 December 2026

[OWNER] 19:20 Minsk · «гоу, напиши координатору, возьми еще работы» · 19:38 «это HTML можно положить в Github и сослаться на него в README и в релизноутсах 0.5.0, и на него же сослаться в руководстве пользователя». Both coordinators received the request. The fourth coordinator's assignments and the response are in .work/team047/TO_CODEX.md and FROM_CODEX.md. [Page report](../testcases/reports/2026-12-25_komp050_icon_review.md).

[OWNER] 19:48 «просил щиты не поворачивать» · 19:52 «и по "Поножи имперской стражи" положительный комментарий, в сравнении с другими поножами» · «по ключам дал комментарии». Compare final faces with original heraldry, with the Grummite spike down as decided earlier. A profile view of Imperial Watch greaves (60 degrees) is the exemplar. The 25 shields, two keys, broom and striped cloth went into 1a6ee6f. Check each feedback entry by path, not display number. Keep both review files on the machine, out of git.

- [x] Local page at http://127.0.0.1:50968/ · 1011 paths, 987 distinct pictures. Start with `node tools/icon_review.mjs`. Its independent file copy is reports/komp050_icon_review.html. The server stores decisions in interviews/decisions/komp050_icon_review.json.
- [x] Separate revision at http://127.0.0.1:50969/ · 29 changed items. Start with `node tools/icon_review.mjs --html reports/komp050_icons_revision_01.html --out interviews/decisions/komp050_icons_revision_01.json --port 50969`. Never replace an active page or edit the owner's file.
- [x] Static gallery in gh-pages at 3c2f8d8, README on main at 8aa279c. Run `python -B -X utf8 tools/public_icon_gallery.py .work/icon_public .work/icon_review/current.html` for the corrected snapshot. [RU](https://mikalaikryvusha.github.io/krinik-oblivion-mod-pack/icons/) · [EN](https://mikalaikryvusha.github.io/krinik-oblivion-mod-pack/icons/en.html). No server-side decisions there. The 0.5.0 release and guide links are on feature/050-words at 6ac0b6e and the provisional roadmap is 4bea529. The coordinator handles release integration, no release publication from this seat.
- [ ] Read the live review files again, including comments on accepted items. See TO_CODEX.md 20:04 for the coordinator's game window and cases. At 20:07 there were 36 replace votes with the review still in progress. 695 must include the sphere and 717 its cup. Their original sample used only one mesh, as detailed in FROM_CODEX.md. Validate in front of the item in the real inventory. Continue the [partial second read](../testcases/reports/2026-12-25_komp050_review2.md) after the owner corrections.

[OWNER] 19:21 Minsk · «значки красивые, нравятся. Сверстай все значки HTML страницей с кнопками принято, и заменить и поле комментария, я все отсмотрю». Codex contacted the third coordinator and his successor. The release trial t9 (7a1b18c5ed1a) and t9_chosen (30a13062dfd5) have identical icon archives. [Page cases](../testcases/TC_komp050_icon_review.md). Review every path separately, including repeats. Keep decisions and comments outside the release.

[Trial result](../testcases/reports/2026-12-25_komp050_icons.md). The screen sample is Full RU. English asset parity was checked by digest. Foreground frame time remains part of release acceptance.

[OWNER] 18:05 Minsk · «остальное что показал - суппер получается!» · 18:09 Minsk «предметы, которые сомневаешься как красиво - показывай мне в браузере вариантами с радиокнопками выбора и полем комментария». Use the owner review page with independent choices and comments for uncertain items. [Interview 066](../interviews/interview_066_komp_icons.md) recorded at 18:12. Coin A (yaw 9, pitch -19, turn +8, lens 25), flawless ruby A (yaw 50, pitch 53) and shield D «лицом к игроку, шип вниз» (front view, yaw 90, pitch 0, turn 86 degrees to align the spike). The art sources and item_icons.json in .work/ft_047/tools/pack050 are updated.

[OWNER] 18:01 Minsk · «тоже нужно рядом размещать» and «и обувь рядом нужно размещать». The paired pass reprocessed 94 current inputs including all 35 shoe pictures. Two inherited Imperial Watch pictures without a requesting record retain their existing framing. 18:05 «остальное что показал - суппер получается!» after the [20 examples](../reports/komp050_selection_ru.html). 18:06 «монетку сможешь чуть-чуть повернуть против часовой, и верх откинуть назад?» Keep the dragon facing the camera. Use a negative camera elevation to put its upper edge farther away and turn the finished view slightly counterclockwise.

[OWNER] 17:56 «Это бы как-то рядом поместить» on the cuffs. 17:57 «вот такие фигурки нужно лицом, да» on the spectral doll, «такие вещи под углом красиво смотрятся, да» on the spiked helmet. 17:58 «такие комплекты лучше крупно делать, как платья». 18:00 «вот так вот красиво» on the dog at yaw 288. 18:01 «тоже нужно рядом размещать» on the two pairs of gauntlets and «и обувь рядом нужно размещать». 18:04 «Золотая монета - символом поворачивай, и чуть-чуть под углом». The coin now uses the dragon side at yaw 9 and pitch 6. Keep the two hands or shoes level and close together. Prefer the face of a figure and a three-quarter view where it shows the surface better. Use the upper part of full outfits.

[OWNER] 17:49 Minsk · «вот это бы повернуть к камере» with the gold coin. 17:50 «это тоже» with the dog statue of Clavicus Vile. 17:50 «это вверх ногами нужно» with the shovel, pickaxe and pitchfork. 17:51 «это наверное нужно тоже лицом повернуть» with the elven bust. Inspect faces, markings and the working ends of all tools. The painting in the same frame should show the canvas.

[OWNER] 17:43 Minsk · «тут вообще по свету А лучше» with the Dark Seducer bow, «так как видно как свет отражает материал». 17:44 «Лук Мерунеса тоже А по свету хорошо». Use the original exposure, view and reflections for these two. A quarter turn in the frame keeps the highlights on the same facets.

[OWNER] 17:42 Minsk · «с луками неоднозначно. Например Лук Акатоша, Стеклянный лук Лучше Б Лук безумия - лучше В» · «где лучше игра света и фактура получается». Lock the Akatosh and Glass bows to the frontal view with original lights, Madness to the frontal view with the new lighting. Compare the remaining bows individually, preferring visible texture, changes of light across the surface and a clear string. Decisions refer to the [actual pictures](../reports/komp050_angles_ru.html).

[OWNER] 17:32 Minsk · «луки может есть смысл в плоскость камеры помещать?» · 17:34 «холодное оружие суппер, но давай попробуем поменять наклон, чтобы верх был больше, а не низ» · 17:35 «видишь как часто делают?» with the reference of bows running from lower left to upper right · 17:36 «и свет понимаешь, как нужно поместить, чтобы предмет наиболее удачно получился освещен?» · 17:37 «покажешь мне варинаты на примере нескольких вещей» · «в браузере откроешь, пожалуйста».

[OWNER] 17:40 Minsk · «для холодного А лучше всего». [25 comparisons in the browser](../reports/komp050_angles_ru.html). Keep the first view for melee weapons, yaw 55, pitch 60, default 20 degree lens and original lights. The two other views are controls for perspective and lighting. Keep bow selection independent. The frontal views have yaw 225 and pitch 90, with the arc at the top left.

- [x] Prove the method on 12 of the current icons. See the comparison. The camera faced both shields. The mesh axes leave the ornament off vertical. Check the actual center line of each shield.
- [x] Enumerate final records and item pictures in both Full languages. Read the matching Unreal form and the model it or its blueprint names. Separate weapons from the sheath, worn armour from the ground mesh and alternate materials from duplicate models. List every shared path and missing match. Preserve the existing new ring paths.
- [x] Shoot distinct models with the developer remote. Use the approved framing for robes and dresses. Inspect at small and large sizes. Reject dark, edge-on, washed out or detached pieces. Check retries on an interrupted capture. Never accept a missing mask.
- [x] Build KrinikOblivionIcons from the stock texture shells and owned WebP files. Remove the three old archive entries from Full and the old owner entry. Test all variants, pack names, paths, coverage, mip data, clean load and upgrade. Old releases and their backups stay intact.
- [x] Inspect each family in the running inventory with ray reflections enabled. Check adjacent equipment and skill book behavior. Record the remaining exceptions, run the independent review for the batch, and update the texts in both languages.

The offline inventory walks each input once and resolves a blueprint once per path. The unit of capture is a model with its materials and chosen view. Record the number of records, unique icons, captures, failures and elapsed capture time. Nothing in that work runs on a player's frame. Check real frame cost under rule 7 before release.
