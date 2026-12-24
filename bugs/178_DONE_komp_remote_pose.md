# KOMP remote reported a held item with empty hands on screen

> ✅ **DONE, the developer remote, never in a pack.** The section at the end says how it was verified, the status lines below are history.

Fixed and verified on two fixtures, developer harness, Full RU eb2ddcc79df0, 15 December 2026. High test priority.

[OWNER] 2026-12-15 01:31 Minsk. «Чини пульт, он тебе врет».

## Reproduction and basis

The remote main.lua distinguishes dispatch from observation. On KOMP Test at the sewer gate in first person, equip the bow, send draw and read gear. Both returned true while fp.jpg and fp2.jpg showed empty hands. A recent draw pass also occurred with the prop on the back. The setter changed a field without exercising the input route. The stock ReadyItem action moved the attachment and the prop appeared in lake3.jpg. Local evidence under .work/komp112/chameleon79.

## Acceptance before editing

Use the input route. The acknowledgement must only describe the request. Report the attachment and raw state independently and require actual frame inspection. Verify stowed, held, repeated request, stow and second item. Check first person at the lake and recheck with Chameleon active. No handler on tick.

## Result

Functional run: desktop Play and the scene CLI. In .work/komp112/chameleon79/pose.log the bow transitions from Bow_Socket to Torch_Socket and back, the sword from SideWeapon_Socket to Weapon_Socket and back. Repeating draw skipped the toggle. The new gear result names the flag, socket, camera and unchecked frame. The lake angle is −45°, FOV 80. The reported POV alone stayed 0 even after the camera drifted to a distant view. Inspect lakeempty.webp, bowoff_1.webp, swordoff_1.webp, bowbase.mp4 and swordbase.mp4 alongside run.log. A held item can disappear in the shader. No automated pixel verdict. The two observed socket pairs are guarded explicitly. Unrecognised items only report raw attachment data.

Hygiene: independent reviewer reported successful Lua checks for inconsistent flags and empty actor cases after the second revision. The empty slot and inconsistent flag guard were not exercised in a live inconsistent state after the change. No polling added.

INTENT: the old command set its own flag and returned it. The scene contract requires independent observation after dispatch. The new request uses the input path and reports the measured state separately.

TWINS: searched SetWeaponDrawn and IsWeaponDrawn in tracked Lua under testcases and tools. Both old calls were in actions.lua. No other direct setter found.
TWINS-MECH: a setter and an immediate read of the same state cannot certify an animated transition. Reviewed the scene requests and the first-person camera readback.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the command draw goes the way of the key and says only that it was sent, the pose is reported by itself.
- Where: the developer remote, never in a pack.
- How verified: two fixtures on 15 December above. The bow and the sword of the runs of 0.4.2 to 0.4.6 were drawn this way, for example [here](../testcases/reports/2026-12-24_komp046_bow.md).
