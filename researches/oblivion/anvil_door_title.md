# Anvil · the two writers of the door title

Created 29 December 2026 Minsk. Parent [327](../../bugs/327_DONE_komp_anvil_exit.md). Scope KOMP Full 0.6.0 d17, game 1.512.105.0. [In-game record](../../testcases/reports/2026-12-29_coord43.md#installed-door-run). Offline evidence only. Further investigation deferred to the next relevant gameplay visit.

The first entrance showed the inn name in the label. After the ordinary exit, the player saw a wooden door and the same inn name. After walking, the focus was 6E004D2A, base 0002FF95. The destination getter still named the inn. The HUD text block and screenshot said only Дверь. Looking away produced empty focus but retained both strings. Aiming back repeated the failure. No press on a generic label.

## Artifact identity

The d17 catalogue 07954cc70587 has 91 .utoc entries. Searched their verified contents for the eight bytes 1dd3789160f240ec. Only 000_InfoboxOutliner_P.utoc contained the package key. retoc list --path on the original archive mapped it to ui/modern/hud/wbp_modernhud_info.uasset. It is also the WBP_ModernHud_Info package in [Better Infoboxes](../../ideas/oblivion/nexus-222.md). All four Full variants refer to the same replacement and no Fixed variant does. The icon archive targets a texture.

The existing coord37/stock view and a fresh isolated copy of the three d17 Outliner objects using the same global data were converted separately with retoc-5.8 to-legacy --no-shaders --no-parallel --filter WBP_ModernHud_Info.uasset. Read with UAssetGUI tojson VER_UE5_3 OblivionRemasteredRun51. Combined legacy header and export digests were 0aa8cc49f40bdf56bd7c88eb95ddf924f7ef0a12ae9f7d94415810be404f22ce stock and c1031b4f6c7895e58482db67ddfad0772ef6f0a4b0a96d52deeb5b4f2b874571 Outlined. The isolated mod view had unresolved external presentation imports. This is not a complete comparison of visual properties.

## What the compiled widget does

All 16 decoded function bodies and the complete MVVMViewClass_0 binding data matched. Two distinct Immediate bindings feed the same text block. GetTargetedItemName feeds UpdateTargedItemName (original spelling). For a nonempty argument it calls InfoText.SetText with that argument directly. GetTargetedDoorDestinationName feeds UpdateTargetedDoorDestinationName. An empty argument writes the current item name. Otherwise it reads both getters and formats DoorName and DestinationName using LOC_AD_HUD_BodyText_DoorToDestination, then writes the result. Both paths update the retainer's visibility separately.

The second binding does not listen to the item name. If only that name changes, the name handler can overwrite a fully qualified title. This explains the shape of the observed failure but the notification order was not captured in the live run. Preserve the Outlined presentation and the real door. No change to the installed build.
