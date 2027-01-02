# Oblivion Remastered · start here before a game operation

Full RU d56, 2 January 2027: a mod that trades things by level is tried in four minutes, `cmd player.setlevel N`, twelve seconds in the world, `have player Oblivion:FORM 1`, .work/coord73/rewards.sh. `delete NAME | Да | leave` of play.py confirms the deletion of a spell, leave closes Magic at once. A menu runs at 160 frames a second and more, `cmd t.MaxFPS 60` tells whether a fault hangs on the frame rate. .work/coord73/fotm.py RUN dNN reads the variables of a quest script of the running game. [Evidence](../../testcases/reports/2027-01-02_coord73.md)

Full RU d54 and d55, 2 January 2027: in the saddle the read of play.py fails and locks the channel, lua_once.py alone works there, so it was until 06:12, since then screen.lua asks the rider and play.py reads, walks and opens menus on a horse. A horse without an owner: `cmd player.placeatme 0001F11E 1 250 0`, its number by trial/beasts.lua 12, then `cmd "FF000806".activate player 1` mounts and dismounts, seven seconds each. A horse of a stable belongs to somebody, the guard comes at once. The real wheel: komp_front.ps1 first, a browser may stand in front, then trial/wheel.ps1 -Notches:N. trial/camera_now.lua beside it reads view, state, length and the lens. [Evidence](../../testcases/reports/2027-01-02_coord72.md#rider)

Full RU d54, 2 January 2027: a random gate draws its world of Oblivion at the entry, the same save led to L_OblivionRD007 and to L_OblivionRD006. The death of the hero without a hand: `cmd player.kill`, five seconds, trial/menu_rows.lua names the slots of the menu of the death, load_menu_row.lua quicksave, then `message Вы уверены, что хотите загрузить эту игру? | Да | load`. A case that needs a save at a place in a game started anew: copy quicksave.sav out of one run, put it over quicksave.sav as the first thing of the next. `cmd tgm` switches, two of them leave the hero mortal. [Evidence](../../testcases/reports/2027-01-02_coord72.md#gate)

Full RU d50, 2 January 2027: `cmd ShowRaceMenu` opens the character editor in a loaded world, six seconds, no new game needed. .work/coord71/editor.lua reads and presses its tabs and buttons. In short: a button of the character editor takes its default text back when it enters a window, and ShowRaceMenu opens the editor in a loaded world. Look at the picture too, «{ID}» stood where «Импорт» belongs and every count was right. [Evidence](../../testcases/reports/2027-01-02_coord71.md#editor)

Full RU d49, Bruma, 2 January 2027: exactly one body of ours may stop people at one place, every second one that touches it throws whoever stands in both. Every new body is swept before it is composed: `bash .work/coord71/sweep.sh RUN MAIN.lua PLACE` puts the hero on 36 to 50 points, one behind the other, and prints the bad ones in under a minute. aside.sh stands him inside first and lets the module come, guest.lua does it with a citizen. K2_TeleportTo refuses a height inside the ground without a word, K2_SetActorLocation by inside.lua does not. BP_InventoryPlayer is the doll of the menu and no person. [Evidence](../../testcases/reports/2027-01-02_coord71.md#sweep) · [the rule](GAME_ARCHITECTURE_INTERNAL_MAP.md#how-people-walk)

Full RU d49, Bruma, 2 January 2027: two overlapping bodies throw the hero into the sky when he stands inside them, one alone pushes him out gently. inside.lua of .work/coord70 puts him at a point and takes his speed away, hero.lua reads distance and height. First case of every new body: who can already stand there at a load. [Evidence](../../testcases/reports/2027-01-02_coord70.md#inside)

<!-- declared by shift 70 as: a wall nobody sees leads people round a tree --session 36cb8f81-0033-4b91-8d6f-0c10ca036adf -->
Full RU d48, Bruma, 2 January 2027: a wall nobody sees leads people round a tree. The game takes them straight from one point of the path grid to the next wherever nothing stands in the way, and needles are nothing: 54 cm from the trunk through the crown, although no line of the grid came nearer than 377 cm. A hidden cylinder that answers the channel of pawns alone keeps them 255 cm away, nobody stood still before it. `walkers.lua «paths R»` gives the way of everyone who came near, .work/coord70/edges.py the lines of the grid round a point. [Evidence](../../testcases/reports/2027-01-02_coord70.md#crown) · [how people walk](GAME_ARCHITECTURE_INTERNAL_MAP.md#how-people-walk)

<!-- declared by shift 69 as: a race of two threads is asked under load --session 51848095-471d-4695-8c1b-9d5b74f70b42 -->
Full RU d47: a race of two threads is asked under load, `bash .work/coord69/under_load.sh RUN LOADS 12`, 12 of 16 processor threads busy, the game presses the quick load by itself through many.lua and another process watches the pairs by ReadProcessMemory. Runs d47ruloads69a to k, 1 and 2 January 2027, a race of two threads is asked under load, a witness outside the game tells it. Without load 135 loads held, with it the crash of bug 340 came behind load 3. The remote waits 45 s and is no driver under load. A run that ended before its world is brought back by recover.sh, a refusal keeps the lease. [Evidence](../../testcases/reports/2027-01-02_coord69.md) · [the cause](../../bugs/340_komp_ninth_quick_load.md#the-cause)

Full RU d47: a plugin of ours can lie beside the others for one run, `bash .work/coord68/series5.sh RUN LOADS probe=MODE`, it goes in behind the word prepared and out when the game is closed, the files are held until then. A plugin that answers «not loaded» stops the game at a window of the loader. OblivionPerfFix has hooks of its own at the start of some functions and in five tables of commands, turn the calls and not the start. A pair of the old engine holds windows of the menu too. recover.sh ends the waiting processes of a start and the launcher of a run without a world. Runs d47ruloads68a to o, 1 January 2027. [Evidence](../../testcases/reports/2027-01-01_coord68.md) · [the pair of a thing](GAME_ARCHITECTURE_INTERNAL_MAP.md#the-pair-of-a-thing)

Full RU d47: loads in a row are tried by one command from the start of the game to the free lease, series4.sh of .work/coord67, and a save made at a place replaces the journey: put it over quicksave.sav, quick.lua load. Runs d47ruloads67a to j, 1 January 2027. UninstallMod of UE4SS 4.0 takes a Lua mod out of the running game, but one call of it changes more than that mod, a harmless mod taken out kept the game alive too. To leave a Lua mod out of a comparison move its enabled.txt away before the start and back behind it. [Evidence](../../testcases/reports/2027-01-01_coord67.md) · [bug 340](../../bugs/340_komp_ninth_quick_load.md)

Full RU d47: a console line for one reference wants its number in quotes, a control chest refills only when the hero has left its cell, made things are named made:80E in play.py. Run d47ruletter66b, 1 January 2027. The line reads `cmd "{OuterSuburbs_AIO:5922}".additem 00000C0C 1`, without the quotes nothing happens and nothing is said. A control chest in the cave where the hero waits while the days run proves nothing. made:80E is FF00080E. Another date goes to the tree module alone, mod_trial.py with a changed `os.date`, never to the clock of the machine. Nine quick loads in a row at the Broken Barrel ended the game, [bug 340](../../bugs/340_komp_ninth_quick_load.md). [Evidence](../../testcases/reports/2027-01-01_coord66.md)

Full d45: the row of a soul gem is joined by the table sentence LOC_AS_KrinikGemCharge, «{0}  {1}», UMG keeps both spaces, and pick of play.py wants both, seen in both languages, the table is ST_AltarStaticTexts: `pick Великий камень душ  450/1600`. A gem of 450 by three rats in one command: .work/coord65/gems65.py RUN N, then ChangeTab(false) twice. [Runs](../../testcases/reports/2027-01-01_coord65.md#gem-gap)

The protected stand runs on the visible desktop with KOMP_FRONT=1, 4K at 60 frames by gfxcapture; InstancedStaticMeshComponent from Lua dresses a spawned spruce; foliage answers no ray but the trunk. Both in short below.

The window of a book takes its text as lines: VBookMenuViewModel.Properties.FormatedBookText goes through WBP_Modern_Menu_Book UpdateBookOrScrollText into the native VLegacyBookMenu SplitTextIntoTextLines, AllTextLines holds one WBP_Legacy_MenuBookLine for a line with SetRichText(FText) and GetRichText. Read from the files, no game run. [Evidence](GAME_ARCHITECTURE_INTERNAL_MAP.md#book-window)

Full RU d41 and d42, Bruma: citizens leave the line of the path grid by up to 120 cm and the game straightens a way between two points that see each other, so a thing beside a way is checked by walkers.lua and walked.py and not by the grid alone. A reference in the old axes turns z, y, x, each clockwise, leaning() of krinik_tree.py gives the three angles for a slope, measured to the third digit. [Evidence](../../testcases/reports/2027-01-01_coord64.md#ways)

**The real shape of a mesh, and the ways of people,** D40 Full RU, 1 January, [shift 63](../../testcases/reports/2027-01-01_coord63.md). A SceneCapture2D from Lua with CaptureSource 4, a render target of format 6 and ExportRenderTarget writes a depth picture as EXR: an eye gets the real needles of Nanite, a flat camera the plain copy, CustomNearClippingPlane leaves the upper layers out. Foliage moves in the wind until SetEvaluateWorldPositionOffset(false). DisableLinkedPathPoints and EnableLinkedPathPoints switch points of a path grid tied to a thing by PGRL, 260 grids of the game have such. `testcases/tools/komp-tree/bruma_lap.py run RUN N LABEL` runs the hero through Bruma and counts frames by stretch, `table` compares laps.

**A film in real time,** D40 Full RU, 1 January. `SEAT=coord61 KOMP_FRONT=1 trial.sh start RUN` plays the same protected run on the visible desktop, komp_front.ps1 puts it in front, HDR of the desktop off before it by hdr.ps1. gfxcapture takes the window in 4K at 60 frames, 660 of 660, the slow film of the stand waits by .work/tmp/no_snap. A camera before a face that keeps the breath alive: .work/coord61/face.lua. The day guard 000C87B6 sits in the barracks at 10:30, `placeatme 000C87B4` puts one into the street. [Run](../../testcases/reports/2027-01-01_coord61.md#breath)

**Materials and shapes for things of our own,** Full RU d40, 1 January: M_BaseMaterial takes UVParameters at run time and ignores BaseTint, M_Prop_Crystal takes Silhouette_Color, FirstLayer_ColorB, SecondLayer_ColorB and EmissiveLayers_Intensity, so a Varla stone shines in any colour; the basic shapes of the engine are in the cooked game, Cube, Cone, Sphere, Cylinder and Plane of /Engine/BasicShapes. Eleven 4K views by one operation of a run: testcases/tools/komp-tree/tour.py. [Run](../../testcases/reports/2027-01-01_coord62.md#dress)

**A place behind the gate of Bruma,** D40 Full RU, 1 January. The snow beside the brazier, UE 38430 -210200, ground 36599, is flat and 99 cm off the path grid of the citizens, the line from the gate to the chapel passes 37350 -209150. `testcases/tools/komp-tree/paths.py X Y RADIUS` says it for any point of the world of Bruma, `ground.lua` reads heights, `cams.py` takes 4K stills from a list of points. Three spruces turned round one trunk make one thick tree, 144 components, 72 flames and 264 pearls take 185 ms with the loading. First note of 13:30, its 90 cm were a guess, measured are 39 cm there and 99 cm at -210200: Full RU d40, BrumaWorld: the snow patch beside the brazier behind the city gate, UE 38430 -210140 36599, is free and lies 90 cm off the path grid of the citizens; three spruces round one trunk make a thick tree; 144 single components, 72 flames and 264 pearls are made in 185 ms at the first time. [Run](../../testcases/reports/2027-01-01_coord62.md#place)

**Things of our own in the world without a record,** the same run. A StaticMeshActor by BeginDeferredActorSpawnFromClass, on it InstancedStaticMeshComponent by AddComponentByClass and AddInstance, PointLightComponent and NS_Static_Candle_01, all from Lua. 65 copies and 21 flames take 4 ms once the models are loaded and 181 ms with their loading. A spruce answers rays with its trunk alone, its branch ends come out of the cooked mesh. [Run](../../testcases/reports/2027-01-01_coord61.md#tree)

D40 Full RU, Vilverin03, `go coc Vilverin03`: the Welkynd stone 1EDC and the Varla stone 1ED1 of slot 31. `near` finds no place beside a glowing stone, its sphere counts as its size, use trial/stand_by.lua 31001EDC. The Varla stone stands in a cage, `"31001ED1".activate player 1` takes it. Anutwyll02 has its stones over a pit, do not move the hero there by offsets. In Full EN original d40 the stones plugin has slot 2D, in RU 31, and an English run ends only by route_end.py with --voice original. The prompt is Welkynd Stone, Activate. Look at its end before trial.sh lang, [the recovery](../../testcases/reports/2027-01-01_coord60.md#the-english-d40-and-its-recovery). [Runs d39rustones60a to d40rufinal60d](../../testcases/reports/2027-01-01_coord60.md#stones).

Nerussa offered barter on day 1 after 11:00, with SQ08 at 0. No barter was offered at about 02:00. [Wawnet](../../testcases/reports/2027-01-01_agent_tools.md#wawnet). On a fresh disposable branch use WawnetInnTavern, verify cell 31349, Nerussa BB9CC on BB9CB and no 185DCD. Pair near with dialogue before she walks away. Reject a stale name without the right reference. Check the original service and actual button.

Agni has bBarter false during her opening quest conversation. After declining, the inactive dialogue model had bBarter true but an empty speaker. [Agni check](../../testcases/reports/2027-01-01_agent_tools.md#agni). Use an actual available merchant and verify all current conditions before input.

On d39 approach ShipKeyBarrel 4E8A from inside AnvilTheFocsle through 4E86, then MoveTo the loaded barrel with offsets -85 0 70. [Two successful visits](../../testcases/reports/2027-01-01_agent_tools.md#barrel-and-fence). Direct cow to the quay and distant console placement by the door can leave the hero under water. Do not retry those routes.

In d39 Full RU the same container widget remained allocated after Close with bIsActive false. [Drawer A9D7](../../testcases/reports/2027-01-01_agent_tools.md#drawer-in-withers-lodge). Use `go coc KrinikWitherHome`, check WithersLodge:805, separate merchant DB1D from player storage.

After a quick load and return to TestMegan03, a trip via Tamriel and back cleared 779 duplicate references and allowed both cupboard transfers. [D39 Full RU](../../testcases/reports/2027-01-01_coord59.md#paid-homes). Check the current form, access and counts again after travel.

Full RU d39, opening copy 30BC with staged access left TG03 active at 50 and one bust with the player. [Copy](../../testcases/reports/2027-01-01_coord59.md#copy). Use a new disposable save for each recipient.

Use player.moveto 0006D93C for the lake by Fort Homestead. In d38 the running GoblinWarAuto quest is 640015A6, dayCount is variable 15. [Lake and quest](../../testcases/reports/2027-01-01_coord58.md#lake-and-quest).

On the chestnut horse use facial_c_skin_nosetip_jnt for breath. WaterDrop_SourcePos defaults to 350 cm above the component. [Stable probes](../../testcases/reports/2027-01-01_coord58.md#stable).

NS_Static_GasCloud_01 has a 400 by 400 by 150 SystemLocation by default. A vector of 8 by 8 by 4 confines the cloud to the mouth. [Guard, d37 probes](../../testcases/reports/2027-01-01_coord58.md#gas-cloud).

A far travel inside Tamriel goes by `jump player.moveto REFERENCE`, never by cow or positionworld: the game holds the hero until the land is there, the console lets him fall and drown, three times on 1 January. [Seventeen rides](../../testcases/reports/2027-01-01_coord57.md#the-rides).

D35 RU, 1 January, played. player.positionworld ignores its heading, the camera keeps the one it had, turn it by SetControlRotation with one argument, trial/look_at.lua X Y Z. A journey by the map without a hand: `cmd tmm 1`, `menu Map`, trial/map_click.lua NAME, trial/box.lua for the words, then `message WORDS | Да | load`. A quick save and quick load by QuickSaveInput and QuickLoadInput of the controller, control after 6 s, every thing of a plugin has a hidden twin then. Fixed of d35 is the one of d20, no file differs. [Runs d35rupace57a and b](../../testcases/reports/2027-01-01_coord57.md).

D33 RU, 1 January, played. An answer with ERROR closes the client of a run for good, so a new Lua read stands in pcall, and ExecuteConsoleCommand wants four arguments. After a return to a place play.py can meet two actors of one reference, the old one is hidden, [bug 335](../../bugs/335_komp_hidden_twins.md), a load through an interior clears them. At the inn the door is LI_EmpireHeart:20FE, `go cow Tamriel 4 6`, then `jump player.positionworld 15400 43805 303 0 Tamriel`. [Runs d33rupacing56a and b](../../testcases/reports/2027-01-01_coord56.md).

D30 and D31 RU, 31 December, played. After a start, a load, an entry or an exit UE4SS.log says `[Wildlife] encounters=1 refused=0 …` once and then `stage= rate= selectors=28 changed= code=0`. The chance is 1, 4, 8, 4 and 2 of a hundred, all five seen. A jump of the console inside Tamriel is no load and changes nothing, go through an interior, `go coc TestIst4`. MQ15 at 100 opens the popup «Зажечь Драконьи огни», close it by `continue`. Daedra, animals, a bear and an arrow of the hero by trial/beasts.lua. An animal of placeatme can land inside a slope and stand there in combat, `moveto player -600 -300 60` frees it. [Runs d31rudaedra54a and d30rucand55a](../../testcases/reports/2026-12-31_coord55.md).

Full RU d30 and d32: the statics Empire Heart places round the Imperial City make 51 of 70 hitches of the measured lap, barrels and plants cost nothing when made, an animal 6 ms. [Six laps and the probes](../../testcases/reports/2026-12-31_coord55.md#what-may-leave).

D25 RU, 31 December. StartCombat and ForceFlee in one frame make a quiet animal run without a fight, ForceFlee alone does nothing and courage 0 does not make it run. ModDisposition Player 100 keeps it quiet beside the hero. [The orders of the engine to an animal](../../testcases/reports/2026-12-31_coord53.md#the-orders-of-the-engine-to-an-animal).

D24 RU, 31 December. Disable and Enable are ignored for a reference that has an enable parent. 18877A under 014F01 kept its flag, root marker 188850 changed at once. This is why the d24 reopening left 188742 broken. Ask `getparentref` first and switch the topmost parent. [Table of the flags](../../testcases/reports/2026-12-31_coord53.md#the-marker-with-a-parent)

The [d24 starting gate](../../testcases/reports/2026-12-30_coord51.md#d24-starting-site) counted 10 → 9 → 10 but 188742 still used Broken_A. Do not extrapolate 18884F to the ten MQ03 sites. Its walk of 1.2 s may pass the prompt, then `turn` and `walk 0.3` bring it back, d24rucontrol52a op038 to op043.

D23 automatically restored 18884F on the first successful visit. Entry reached L_OblivionRD007 and closure returned to Tamriel. [Automatic return and passage](../../testcases/reports/2026-12-30_coord51.md#d23-trial). Use GATE_1 through GATE_4 with the current receipt and exact active reference.

D23 Full keeps Kvatch and Bruma scripts separate. MQ03 seeds ten ordinary sites on parent 014F01. [Story isolation](../../researches/oblivion/krinik_gates.md#story-isolation). Treat the two opening paths separately.

D22 Reset3DState left 18884F broken. Switching 188850 off and on restored the mesh but focus still named rock 1812BD. [D22 gate control](../../testcases/reports/2026-12-30_coord51.md#d22-world). Verify the engine mesh and current focus before entering.

Stock 18884F has inverse rock children 1812F1 and 1812BD. After a diagnostic parent toggle both carried a stale gate prompt. [Stock hierarchy and d21 identity check](../../researches/oblivion/krinik_gates.md#parent-graph). Do not activate from text alone.

The gate compiler matches the stock 981-byte gate only with SCRV and SCRO kept in their shared order. [Gate extension and controls](../../testcases/reports/2026-12-30_coord50.md#gate-compiler). Keep local refs distinct from external form IDs.

Full RU d20 random gate 18884F was ruined on days 7 to 9 and visibly open again on day 10. [Recorded returns](../../testcases/reports/2026-12-30_coord50.md#random-gate). The file named gate_reopened_4k shows ruins.

D20 GoblinHeadScript checks home before forceUpdateLocation in all four Full variants. [Evidence](../../testcases/reports/2026-12-30_coord50.md#totem-order). Check theft, pursuit and delivery separately.

For d20 Fixed EN to Fixed RU on one volume, 21 shared payloads account for 10.43 GiB and 65 copies account for 0.92 GiB before original backups. [Scope and temporary space](../../testcases/reports/2026-12-30_coord49.md#fixed-editions). Budget staged originals separately.

Full RU d20 and 0.5.0 have identical region data at Tamriel 006655, including CyrodiilBorderRegion 06EF2F. [Comparison and limits](../../testcases/reports/2026-12-30_coord49.md#shore-notice). Do not use the op114 shot with the boundary warning as a release image.

D20 Ghosts list 000806 has a level-zero null outside the modeled picks from level one. List 000811 is a separate optional sword. [Inputs and limits](../../testcases/reports/2026-12-30_coord48.md#ghost-weapon-lists).

D20 RU loaded all 18 plugins for the 13 additions and reported 42 unchanged phase-zero encounter selectors after cave travel. [Two runtime lists](../../testcases/reports/2026-12-30_coord48.md#load-order-and-wildlife).

D20 RU Reman 6F004775 displays Осмотреть with one chapel key on him and none on the hero at stage 30. [Contact and scope](../../testcases/reports/2026-12-30_coord48.md#first-contact).

Read this route with `node .kaif/hooks/work-area-knowledge.mjs read oblivion`. Use the game-knowledge skill. Check [current order](../../STATUS.md) before repeating a case. Start from the verified result and say which input changed.

1. [Installation, files, saves](GAME_STRUCTURE_EXTERNAL_MAP.md) · [mechanics and callers](GAME_ARCHITECTURE_INTERNAL_MAP.md) · [instance notebook](../../../OblivionRemastered/researches/132_instances.md) · [remote commands](../../testcases/tools/komp-scene/REMOTE.md). Search all four by the action, class and visible word. Check the mod dossier and the actual tool source. Treat a failed instrument as missing evidence.
2. One operator. Before changing the stand check the lease, idle game, pending recovery and free space. Follow [settings retention](../../HOUSE_RULES.md#retained-settings-backups), capture and verify with komp_settings_backup.py, protect saves separately. Use the launcher transaction in komp_switch.ps1. Compare both receipts and all installed digests. A language round trip can change receipt writeTime. Keep the fresh receipt. Never substitute an old session or a hash.
3. [Manual entry, camera and exit](../../testcases/reports/2026-12-30_coord45.md). Start via Play, hold the loaded scene still for 30 s. Verify the current process, widgets and actual player. EN uses New and Load even when engine culture is ru. Check MSPR by the game text Steal. Publish reviewed decisions by closed sibling rename once. Never replay a lost response. In System use Exit Game, check both warning lines and buttons. Verify the original process, guard, saves, settings, launcher and payload.
4. [Drink portraits](../../testcases/reports/2026-12-30_coord45.md#bank-45b). Use komp_items_shoot.py with the verified clock hold. Apply weather while time advances, then hold time. Never rewind into the weather start. Verify both ray flags and all light readings.
5. [Empire Heart](../../bugs/326_komp_agni_journal.md) owns Agni. [Outer Suburbs](../../bugs/327_komp_anvil_exit.md) owns the Anvil pier. Only two [furniture checks](../../bugs/325_komp_settlement_quest_containers.md) need the inn. [Four bowls](../../testcases/reports/2026-12-27_komp060_d5.md) and [desk deposits](../../testcases/reports/2026-12-28_coord34.md) are closed. Do not schedule them again on unchanged inputs.

6. Use the built catalogue directory for komp_perffix_latest.py, not a source worktree. [D19 and installation](../../testcases/reports/2026-12-30_coord45.md#english-45d-and-d19).

7. [Inventory](../../testcases/reports/2026-12-30_coord46.md) · prepare ordinary items through the remote on the disposable hero and verify counts. [Full d19 RU inventory H uses IA_UI_Specific_Keyboard_InventoryContainerMenu_HideShowDetails. Match the highlighted form to inv_item_details and resolve list positions separately from InventoryIndex.](../../../OblivionRemastered/researches/132_instances.md#inventory-details-in-full)

After closing Inventory in d19ru46a, IsMenuVisible stayed true with the HUD alone. See operations 024 to 038. [Evidence](../../testcases/reports/2026-12-30_coord46.md).

8. Full RU d19 accepted Agni's first offer at stage 10 without the key. System Exit Game from the tavern returned 0. [First acceptance](../../testcases/reports/2026-12-30_coord46.md#first-acceptance). Keep the earlier shutdown incident distinct.

9. Full d19 EN Inventory uses Miscellaneous for the newspaper. Left icons and right 3D models require separate evidence. [Verified and accepted thumbnails](../../testcases/reports/2026-12-30_coord46.md#english-text-with-synthvoiceru). Do not repeat this path for identical inputs.

10. [Guild furniture](../../../OblivionRemastered/researches/132_instances.md#guild-furniture-base-rows) · Steam 1.512.105.0 Full RU d19: CONT 0x17 base rows at +0x58, actor +0x88 invalid for furniture. Verified six bases against guild exports. [Run](../../testcases/reports/2026-12-30_coord47.md).

11. D19 RU D0: 0003566E uses native base 0001E116 and UE CGChest01 00159835 with a red Easy prompt. [D0 access](../../testcases/reports/2026-12-30_coord47.md#d0-access).

12. Full RU d19 Wool-Watcher: chest 6F002138 overlaps crate 6F00303A. Both have visible meshes and collision. [D2 obstruction](../../testcases/reports/2026-12-30_coord47.md#d2-obstruction).

13. D19 RU UE preview at (3239.4, -3829.9, 8284.2) gave independent aim and contact on chest and crate. [Preview only](../../testcases/reports/2026-12-30_coord47.md#placement-preview).

14. D20 RU: GameRoute closed the diary popup and resolved chest and crate independently. Both had stealing=true, only the chest had a lock. [Installed test](../../testcases/reports/2026-12-30_coord47.md#installed-d20). Use this route for the two focus checks. The gameplay action and transfer remain open.

15. Steam 1.512.105.0: the checked GetQuestRunning Eval tests bit 0 of QUST +0x78. Verify the executable, descriptor, identity and stable reads. This is a predicate, not a received command response. [Read-only checks](../../testcases/tools/komp-pair47/PAIR.md#native-getquestrunning).

16. D20 RU two-client passive check: both TG03 predicates returned false at stage 0, flags 4. Both processes exited 0 and one guard restored 64 originals. [Pair and memory](../../testcases/reports/2026-12-30_coord47.md#passive-pair). No parallel travel or joint save test.

17. A console move inside Tamriel gives no KrinikStatus after load line, d20ru60a op056 waited 120 s for it. play.py go knows this and holds 45 s. [Run](../../testcases/reports/2026-12-30_coord060.md).

18. Full RU d20: E on a door that needs a key opens the message with the name of the key used, WBP_ModernMenu_Message_C with a trailing space, and only its button starts the load, no second E. The load event came 13 s after the button. play.py enter with the word key does all of it. [Run d20ru61a, op060 to op063](../../testcases/reports/2026-12-30_coord061.md)

19. Full EN d20: a console line for one object needs its number in quotes, "0003566E".setownership. An owned chest shows neither the red prompt nor its lock word, the hero opens his own chest without a key. The side of the hero in a container opens by IA_UI_Specific_ContainerMenu_Search, then FocusInventory, the handler of the view model does nothing. [Run d20enfull61a](../../testcases/reports/2026-12-30_coord061.md#found)

20. Behind an opened page of the hero, the map of markers or a menu, the System exit refuses with «no independent closed-inventory evidence» and blocks the session. End such a run by route_end.py, a fallen one goes back by route_recover.py. [Runs d20ru61a op217 and d20enfull61a op250](../../testcases/reports/2026-12-30_coord061.md#runs)

21. The stand sends tcai and tai at entry, nobody walks, fights or raids until both are sent once more. `begin OnLoad` of a reference comes only when its place was out of memory, `pcb` in an interior unloads the outside. Goblins far away walk in real time, about 100 units a second, a fast clock does not move them. [Run d20rumech62a](../../testcases/reports/2026-12-30_coord062.md)

22. The launcher links a file of 64 MB and more to the payload on the same drive, KrinikOblivionInstall.cs MayShare. Such a file takes no room on D and gives none back, count copies and links apart before a switch. [Evidence](../../testcases/reports/2026-12-30_coord49.md#fixed-editions)

23. D21 RU, site 18884F, SM_obliviongate_Broken_A. A reopened random gate shows the broken arch although its script, prompt and door say open. The mesh of BP_OblivionGateBase.Gate is text, and only disable and enable of its parent marker brings the whole arch. Facts of d21rugate63b and the tools of 30 December stand in the notes, testcases/reports/2026-12-30_coord063.md. Never take the text of the prompt for the look, ask the actor by trial/gate_state.lua. `"00188850".disable` and `.enable`, its parent marker, bring SM_OblivionGate and the portal, a repeated playgroup equip does not. The front of a gate lies where its heading points, 18884F is entered from 5150 -6170 and closed behind it by closecurrentobliviongate. [Run d21rugate63b](../../testcases/reports/2026-12-30_coord063.md#gates)

24. D21 RU goblins: a stolen totem lies at the enemy marker, a delivered one stands at home at any hour, a theft comes at midnight alone. AutoGoblinWar stops for good when a draw of two equal tribes meets midnight, read dayCount of 0015A6 before calling the wars dead. [Totems](../../testcases/reports/2026-12-30_coord063.md#totems)

Record a new fact here with its evidence link. Put details in the responsible map or notebook. Run the work-area record command. For unchanged results use a reasoned repeat.
