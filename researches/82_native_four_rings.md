# Four native ring positions in KOMP Full 0.5.0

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
