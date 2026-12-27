# Graphics cap · 21 December 2026

[Plan 166](../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md#next-change--fps-cap) · [Control](reports/2026-12-21_komp_sliders258.md)

HUNT: Full Graphics cap · wrong value and label clipping · focused boundary and persistence walk.
INTENT: В сборке 2 шкала начинается с нуля и заканчивается на 240. По плану 166 она должна идти от 30 до 200 с шагом 5 и заканчиваться знаком ∞.
AUTH: «я же давно ясно гоаорил, что работаем прямо в моей копии» (14 December, rule 47).

Stand. Desktop Play on verified Full RU, current protected hill save, no movement, wait 32 seconds after load. No combat or weather dependency for paused settings. Guard each run and verify files on exit. Capture only the game. Stop on remote errors.

- [x] Smoke. Open Graphics with saved zero. Expect rightmost thumb and ∞ with the same rail ends as brightness, on first and second construction. Left once gives 200, right restores zero. Read Altar and t.MaxFPS separately.
- [ ] Boundary partitions. Drag left to 30. Visit 75, 90, 195, 200, ∞ and reverse. No 205 in either engine variable. Check label stability, arrow keys and controller. Reopen after Apply. Cancel a change. Check saved state on restart.
- [x] Replay all 36 positions in both directions. Old positive values outside the range retain the real label and nearest finite thumb until an edit. Malformed bounds do nothing. Retry on valid bounds. Control is the build 2 script.
- [ ] Neighbours. FOV untouched, grass and shadow steps, Nanite, both languages, profile isolation, missing file rejection, repeat packaging. Check 720p, 1080p, 1440p and 2160p. Measure handler calls and worst time separately from whole frames.

## Follow-up · quality groups

- [x] Inspect all ten desktop quality selectors and the four ordinary values. Compare each active command with its Altar value, the corresponding sg group and the individual console values. Verify 0,1,2,3 then repeat 0 to detect carryover. A missing assignment stays unspecified. No automatic claim that a zero read is a registered variable. Record mismatches separately.
- [x] Check the parser against case changes, inline comments, duplicate values, a missing section/file, retry, Windows texture override, distinct Cine, inactive Cloth commands and existing Full controls. Verify group counts and search in the rendered table. The game guard, profile and post-exit checks above apply. Do not time game performance during remote probes.

[Results and incomplete coverage](reports/2026-12-21_komp_fps259.md).

## Five positions · architecture control

Use the same guarded save, wait and inventory. Test commands 0,4,0,3 then restore each original parent. Check whether 4 is distinct from 0, Altar accepts the command, the underlying group follows and dependent values return. Check grass and foliage discard flags before accepting any transition. Do not retain unsafe settings on the installed build. Before acceptance check old save values, default index, step labels and arrows, Apply, cancel, restart and individual overrides.

## Approved selection policy · 21 December 2026 21:58 Minsk

[Decision](../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md#graphics-decisions-and-technical-selection). For each existing group verify five distinct, reversible choices. Exercise Medium → High, both endpoints, Minimum → Low → Ultra and a cancelled Minimum followed by retry. Reopen and cold-load, then verify the effective settings against the intended profile and check for retained discard flags. For any proposed standalone control check a second representative scene and both extremes with its parent fixed. If the change is imperceptible or fails to restore, keep the parameter internal. Record visual evidence and frame time before acceptance.

## Shrub comparison

Use the guarded hill and fixed camera. Change only Foliage.CullDistanceScale between stock values 0.8 and 1.0. Verify the density, camera, weather and restoration. Hold still for at least 30 seconds before sampling. Inspect the 4K frame pair, exclude moving water, UI and animated plants from static change claims. Check five labelled video pairs and independent 10-second A-B-B-A PresentMon samples with no capture or commands during sampling. Browser case covers 0, 50 and 100 percent, close-up, accessible controls, video and mobile width. Retain the group if no distinct benefit can be demonstrated.
