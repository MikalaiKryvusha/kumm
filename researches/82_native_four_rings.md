# Four native ring positions in KOMP Full 0.5.0

## 25 December 2026 · how the game wears a ring, read in the code

Steam 1.512.105.0, static reading of the executable and of the reflection dump `.work/npcmanager/objects.txt`, no game run yet. Addresses are RVA. Tools `testcases/tools/komp_exe_full.py`, `komp_exe_native.py`, `komp_exe_vtable.py`.

### The old core: a mark on the thing, no table of fingers

- **A worn ring is a mark in the extra data of that one thing in the bag:** type 1B `Worn` is the right hand, 1C `WornLeft` the left one. The list of extras has no limit, so any number of rings can carry a mark, and the marks are what the save keeps.
- **The number two stands in one place only.** `Actor::EquipObject` 65AA960 asks nothing about rings and calls the virtual `AddWornItem` (slot 240). `Character` and `PlayerCharacter` have the wrapper 6807C70 around `Actor::AddWornItem` 659F4C0. There, at 659F577 to 659F7FD: the thing has slot 6 or 7 of the biped form, 6649B80 `(bag, left)` looks for the first ring with the mark of each hand, and
  - its own hand is free, the one the record names: it goes there,
  - its own hand is taken and the other one is free: it goes to the other one,
  - both are taken: the ring of its own hand is taken off by 65CBD90 and the new one gets its place. Most records name the right hand, see below.
- After that 66356D0 `(bag, thing, count, actor, extra, left, force)` puts the mark, and the enchantment begins through 664F260. Taking off is 65CBD90 → slot 5E0 → 65C5590 → 66478F0, and the hand is read from the mark of the thing itself, 6618550 `(extra, left)`: 0 asks for any mark, 1 for 1C.
- 6641520 `(bag, biped slot)` gives the first thing worn in a slot, 6 is a ring with 1B, 7 a ring with 1C.
- The table of the body, 16 places of 20 from +98 on, place 6 at +158 and place 7 at +178, holds one form each.

### The bridge to Unreal: two messages

- The wrapper of the player sends one message for one thing, 680CB50 `(actor, form, is worn, left, 0)`: `Character_Body_Update_Left_Ring` (handler 47386C0, slot 8 of Unreal) or `Character_Body_Update_Right_Ring` (4738780, slot 7), with the number of the form and a flag «taken off».
- The handler 47386E0 goes to `CharacterBodyPairingComponent` of the hero (+F40): 48B6B30 loads the form of that number and puts it into the slot, 48CEEE0 empties the slot.

### Unreal: a slot, an actor, a socket

- `EBipedModularBodySlot` has ten slots and `Count`, `RightRing` is 7, `LeftRing` 8. `SupportedSlotsMap` of the component (+120, rows of 38) is a map, not a table: slot, covered, form, class. A change is broadcast by `OnBodyPartPropertiesChanged`.
- `VPairedCharacter` 485CB20 answers: 484CCD0 gives the class of the ring to the child actor component of the slot (4856980: F30 right, F38 left) and takes any slot. Then for slots 7 and 8 **every child of the root mesh of the ring actor is attached to the mesh of the hero (+748) at a socket whose name stands in the ring itself**, `ThirdPersonRightRingSocketName` +340 and `ThirdPersonLeftRingSocketName` +348 of `VRingModularBodyPart`. So the finger is a socket.
- First person, `VOblivionPlayerCharacter` 4833E30: the same with two more components, +1148 right and +1150 left, sockets +350 and +358, mesh of the first person +1128. The figure of the bag, +FE0, gets the same form in the same slot by 48B6E80.
- Gloves hide rings by a flag of the glove, `VHandsModularBodyPart` +340, `SetActorHiddenInGame` on both ring actors.

### Which fingers, read in the assets

`SKEL_HumanoidSkeleton`, `BP_Generic_BDP_Ring`, 34 blueprints `BP_BDP_*_Ring`, unpacked with retoc 5.8 on 25 December 2026, read with `komp_cooked_read.py`.

- **Both stock rings sit on the index fingers.** `Jewelry_Ring_l_Socket` hangs on the bone `index_01_l` at (2.6, -0.04, 0.06), `Jewelry_Ring_r_Socket` on `index_01_r` at (-2.6, 0.04, -0.06) turned by 180 degrees of roll, both with a scale of 0.94.
- All rings are children of `BP_Generic_BDP_Ring`, one `StaticMeshComponent` named `StaticMesh`, and each child only names another mesh `SM_*_Ring`. The names of the sockets stand in the common parent, so they are the same for every ring of the game.
- **Every finger has bones of its own:** `middle_01`, `ring_01`, `pinky_01` and `thumb_01`, each with `_l` and `_r`. No other socket for jewellery exists. A bone takes an attached component by its name as a socket does, so a second ring needs no change of an asset, only the place relative to the bone.

### Two faults of the game itself with two rings

- **680BBD0 sends the whole outfit to Unreal anew** (from slot A8, slot B8 and slot 20 of the hero, among them the load of a save). It walks the 16 places from the last to the first and calls 680CB50 with the hand always 0, and a thing covers every place its record names. A ring names 6 and 7. So the ring of the left hand is sent as the right one, and the ring of the right hand is left out. After a load the hero shows one ring at most, on the wrong hand. That is the complaint Nexus 5871 describes. Seen in the code, not in the game yet.
- The message for a ring is chosen again in the wrapper, by the same rule as the mark but in a second copy, 6807CC3 to 6807D6A. Whoever changes the rule has to change both.

### Seen in the game, 25 December 2026, 18:25 to 18:36, runs r1 and r2 of `komp_rings.py`

Full RU, the pack t9_chosen of Codex with Redux and its scripts out, a hero with nothing on, five rings that each raise another attribute.

- **The marks are as read above.** Without any module: the first ring goes to the right hand, the second, a right one too by its record, to the left. The third takes the right one off, its effect ends.
- **The picture then lies.** The third ring has the mark of the right hand and its model hangs on the LEFT socket, the emerald that is worn there has no model any more. When the emerald goes off, no ring is on a hand while the silver one is worn. So the second copy of the rule, 6807CC3, is a fault the player sees with two rings, no load is needed for it.
- **A third fault of the game, in the first person.** 48403D0, a change of the view, calls 4830170 for the four slots with a model for the own eyes, 2, 4, 7 and 8, the set stands at 9304BF0. 4830170 makes the actor of the ring anew and does not hang its model on the arm, only 4833E30 does that behind its own call. So after a change of the view the rings of the game are gone from the hero's own hands, the model sits on the empty root of its actor. Seen in r2: `SM_jade_ruby_Ring` on `Root Skeletal Mesh` at `Jewelry_Ring_r_Socket`.
- **Raised hands need four frames.** `IA_Game_Combat_ReadyItem` with one frame of input did nothing, with four the fists came up.

### The way of a message, and a way for ours

65999F0 `(actor, name, handler, form number, flag)` puts a message with any handler into the queue of the game, 47386E0 is only one of them. The handler gets `(pairing entry, number, flag)` and D890E0 turns the entry into the actor. So a module can send its own message in the order of the game instead of keeping a queue of its own.

### The hand of a record, the figure in the bag, what an eleventh slot meets

Read on 25 December 2026, 16:27 to 16:40, the same way.

- **A record names one hand, not both.** Of the 264 rings in AltarESPMain.esp 219 name the right hand (BMDT 40), 44 the left one (80) and one both, `SE07BRingofLordshipMania`. The game puts a ring on its own hand when that is free, else on the other. With both taken it takes off the ring of the hand the new record names. So most third rings replace the RIGHT one, a third one of the 45 others the LEFT one.
- **The first person and the figure of the bag follow by themselves.** 483B6C0 walks every slot of the hero's map and puts the same form into the figure (+FE0), as long as the figure knows the slot, 48C0FE0. A change of the view, 48403D0, shows and hides the mesh of the body and the mesh of the first person with their children, and a ring is their child.
- **Slots are registered in the constructor,** 4847FA7 to 4848009 calls 48C8830 eight times. `RegisterSupportedSlot` is a function of the component that Unreal knows, so a living hero can get two more.
- **Code that asks for the actor of a slot does not look at an empty answer:** 48625F0 (the look is refreshed) and 484F710 (the list of models to load) read through the answer of 4856980 at once. A new slot without a component in that answer ends the game. 47FC530 (the naked model of a slot) answers «none» for a number above 9.
- **The core and Unreal run on two threads,** the header of the Mainspring SDK says so and offers events on both sides. Marks are changed on the thread of the core, models on the game thread.
- **A module has a corner of its own in the save,** `api->save` of the same SDK, a text of up to 64 kB under the name of the module. A save made with it loads without the module, the text stays unread.

### Where a second ring of one hand can be missed, read on 25 December 2026, 17:46 to 17:52

- **Two walks over ten slots, table 8FAA668 = 0 to 8 and 13, take one ring of a hand each:** 65A1AB0 `(actor, worn things too)` begins the enchantment of every worn thing by the caster at +148, 65A8080 `(actor)` ends it by 673D810. They are called when an actor changes its level of processing, slots 3B8 to 3D0 and 3F8 of the table of an actor, and at the birth of a person, 6841B90 and 6847230. Whether the hero passes there at a load is not seen. If he does, the third and the fourth ring lose their effect after a load, and both walks need our own turn behind them.
- 65C3010 and 65CC180 walk the same table with 664F260 and 664F970. They only load and drop the models and sounds of an effect.
- **673D810 ends an effect by the FORM of the thing.** Two worn rings of one record share it, so taking off one ends the effect of both. That is the game's own, also with two rings.
- 6809570 counts the points of clothing by slots, 68090A0 the rating of armour. The third and fourth ring do not count there.
- A script that forces a thing on, the last argument of 65AA960, would make the game take off the form that stands in the table of the body, +158 or +178, with the data list of the first ring of that hand. With two rings on a hand these can be two different rings. So the module takes one off itself first.

### What Redux does to it

All 263 rings of its plugin have lost both slots in BMDT. The game then takes them for things without a place: no hand is asked, every ring gets the mark 1B, no message goes to Unreal, so no model. A save of 0.4.x therefore holds up to four rings with the mark of the RIGHT hand [guess until such a save is read]. When Redux leaves the pack, the records have their slots back and such a save has to be put in order once: two of the four go to the left hand.

**What the records say without Redux,** read on 25 December 2026, 18:07, in the four Full editions of t5: all 265 rings have a hand again, and `ring_pictures.py` still gives 200 of them a picture. No other plugin of the pack has Redux for a master. One ring differs between the languages, 0091C6 of LittleLocations, «Ring of The Magic Chest» in English and a key of the text table in Russian. Redux had given it one key for both, `LOC_FN_KR_ChestRing`, now `ring_pictures.py` does.

## 22 December 2026 · bare hands before Chameleon

In installed Full RU 0.4.1 development on Steam 1.512.105.0, Plugins.txt ends with UnlimitedRingsRedux.esp. Matching CLOT records 00038015 and 0003801F retain RingGold.NIF and RingSilver.NIF. BMDT goes from 0x40 in Oblivion.esm to zero in Redux. The [author](https://www.nexusmods.com/oblivionremastered/mods/2457?tab=description) explicitly documents hidden equipped rings. [Both hands before casting](../../OblivionRemastered/releases/0.5.0/comparison/chameleon263/rings.webp) show no jewelry despite both inventory flags, no gloves and an equipped visible gold amulet. [Runtime evidence](../../OblivionRemastered/researches/132_instances.md#видимые-модели-и-хамелеон). The installed records support the attribution. No clean-install A/B in this session.

The [original Construction Set](https://cs.uesp.net/wiki/Armor) has a Hide Rings option. Separate remaster [attachment defects](https://www.nexusmods.com/oblivionremastered/mods/5871) concern disappearing or overlapping rings after loading. Test two unmodified stock slots first, then all four fingers, including a Chameleon cast before and after equipping. The current mod remains installed pending native replacement.

> Created 21 December 2026 17:30 Minsk · Project [roadmap](../MASTER_PLAN.md) · Evidence for [epic 82](../plans/82_EPIC_native_four_rings.md) · Static research, runtime trial pending.

## Requirements

[OWNER] 2026-12-21 17:29–17:30 Minsk · «значит это план на 0.5.0. Сделать наш мод на 4 кольца, и отказаться от сломанного   Unlimited Rings Redux» · «наш мод должен работать максимально нативно, как это делаем сама игра» · «не ломать те два слома, что есть, переназвать их» · «и создать еще два слота». [Two positions per hand](../ideas/oblivion/nexus-2457.md#two-positions-per-hand--design-option). Preserve the earlier fifth-ring refusal. Apply [native design](../PHILOSOPHY.md#build-the-product-never-a-draft) and [instance identity](../GOAL.md#generation-and-inheritance-in-krinik-oblivion).

[OWNER] 21 December 2026 17:31 Minsk · «и научиться визуально 3D модели четырех колец на пальцах отображать». Four real item meshes on separate fingers are an acceptance requirement. Mapping the stock attachments and actual mesh assets belongs in the first trace.

## Existing mechanisms and evidence

[OWNER] 21 December 2026 17:32–17:33 Minsk · «там с камнями драгоценными есть, по ним будет легко понять, и уникальные всякие кольца есть» · «и нужно будет посмотреть, какие два пальца сейчас задействованны, и выбрать еще два».

### Visual controls

VERIFIED by reading CLOT fields in the 0.4.1 ESP named below. Both MODL and MOD2 refer to these files under Clothes\Ring. The identifiers describe this evidence, not hardcoded plugin inputs. Confirm which runtime mesh the remaster renders before accepting any as visually distinct.

| Form ID | Editor ID | Model reference | Role |
|---|---|---|---|
| 00038014 | JewelryRing4Silver3Ruby | RingSilverRuby.NIF | Ruby |
| 00038021 | JewelryRing4Silver5Emerald | RingSilverEmerald.NIF | Emerald |
| 0001C10A | DARingNamira | Namira.NIF | Unique silhouette |
| 00027110 | DARingKhajiiti | Khajiit.NIF | Second unique silhouette |
| 00038020 | JewelryRing4Silver4Sapphire | RingSilverSapphire.NIF | Attempted fifth, then replacement |
| 0001C4DA | MS12RingVipereye01 | RingSilverEmerald.NIF | Different record with the same model as the emerald ring |

The emerald and Vipereye controls show why geometry alone cannot establish item identity. Compare form, worn instance, effect and model. Ring names and legacy NIF paths do not identify a finger. Observe the actual hand, bone and attachment in both view modes.

### Source findings

- VERIFIED. [Redux dossier](../ideas/oblivion/nexus-2457.md#full-050--native-four-ring-investigation), including the exact 0.4.1 ESP digest and origin. All 263 CLOT entries in that plugin had both ring bits cleared and distinct script links. Inspect the final winning records separately when taking the 0.5.0 baseline. Never edit the original game data or the published 0.4.1 package.
- VERIFIED. [Bug 166](../bugs/166_DONE_komp_ring_slots.md), [equipment read](../testcases/reports/2026-12-15_komp040_rings128.md) and [EXP-0671](../EXPERIENCE.md) distinguish pre-equip refusal from removing a ring after its effect fired. The old native guard covers Redux-tagged instances only. A matching inventory row after a frame cannot prove the fifth effect never started.
- CORROBORATED. The [classic slot index](https://cs.uesp.net/wiki/GetEquippedObject) distinguishes right and left rings. Use this to design probes. It does not establish a remastered four-slot API. See the [OBSE64 interface](https://github.com/ianpatt/obse64/blob/master/obse64/PluginAPI.h) and [actor declarations](https://github.com/libxse/commonlibob64/blob/main/include/RE/A/Actor.h) for the plugin and equip/unequip interfaces. Verify the running game and installed headers before choosing an interception point.
- CORROBORATED. [Unlimited Rings Redux](https://www.nexusmods.com/oblivionremastered/mods/2457) documents loss of hand visuals. The [Ring Visibility Fix author](https://www.nexusmods.com/oblivionremastered/mods/5871?tab=description) describes attachment and left-hand persistence issues with even two rings. This calls for independent visual and gameplay observations. Neither reference proves that two additional positions can be serialized in the remaster.
- UNKNOWN. An automatic console operation may affect achievements. Use [the Steam control](../plans/komp050_achievements.md) to isolate it. A native design removes this command path without assuming the achievement issue is solved.

## Implications and open choices

Keep both stock slot identities. Locate the native conflict and assignment rules, the item-instance marker, effect application, save restoration and the visual attachments. First evaluate a native extension for two additional positions. If engine data structures are fixed, compare a plugin-owned extension using native item instances only. Never reuse another equipment type’s slot or simulate equipment by casting extra spells. One authority determines worn state. The inventory, effects and hand models consume that state.

The number and distribution are set. The exact finger names, label text and placement order need the stock visual survey. Bring a concrete choice to the owner only if alternatives change the player's experience. Preserve all earlier attributions in historical releases.
