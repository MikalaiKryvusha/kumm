# Inventory header sometimes shows None next to Settings

Open · Full RU 551b8935e5d0, 15 December 02:40 Minsk. Keys175g/nowshirt.webp and hint.log. The first opening via the game action showed None in modern_header.ToggleButton_Right.InputKeyText.text_block with KeyboardOverlay visibility 4. On subsequent openings E was shown. Q stayed on the left. SetInputBrush and On Input Method Changed emitted None then E. QueryKeysMappedToAction for NextMenu returned E, None, Gamepad_RightShoulder on an E frame. Capture the mapping on the failing frame before deciding whether to suppress a missing hint or restore a real assignment. Preserve controller UI and layout. The character creation hint fix is separate.

03:13 Minsk, editor177c/wheel.webp and the live UMG tree. The right keyboard block displayed None while NextMenu had only None and Gamepad_RightShoulder. The left block displayed Q and the map had Q, None and Gamepad_LeftShoulder.

INTENT: show only assigned keyboard labels. Hide the unbound keyboard overlay, keep layout geometry, leave the input map and controller hint alone and restore the keyboard label when the engine supplies a real key. Verify first opening, wheel, subsequent opening and escape.

03:28 Minsk. Full 70336665c9c7. The first open showed left Q with opacity 1 and right None with opacity 0. The second showed E with opacity 1. The input map itself contained no E in the first case and E on the second. Keys X Z X issued one equip, exactly one MQK widget. See magic187a/headers.webp, again.webp, and header182a/clip.webp for the previous one-instance control. The guard now saves opacity by hint instance. Independent VM checks on both sides restored 0.8 and 0.45 in two interleaved instances. No controller hardware pass.
