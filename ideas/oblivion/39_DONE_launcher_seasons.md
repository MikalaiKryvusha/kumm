# Petals in spring and leaves in autumn, in the window of the launcher

> ✅ **DONE, public since launcher 0.5.4.** The section at the end says how it was verified, the status lines below are history.

**Created:** 2026-12-23 17:52 +03:00 · **Parent:** [KOMP mod intake](README.md) · **Status:** public in launcher 0.5.4 since 23 December 2026 18:41, [run](../../testcases/reports/2026-12-23_launcher054_release.md)
**Outbound:** [snow in the window of the launcher](38_launcher_snow.md), the same layer draws all three · [house rules 41 and 49](../../HOUSE_RULES.md)

[OWNER] 23 December 2026 Minsk · 17:50 «с 20 марта мо 20 мая делаем, чтобы в игре вместо снега падали белые и розовые листики цветущих садов» · 17:51 «с 20 сентября по 20 ноября делаем, что в игре падают желтые, оранжевые, красные листья клена, дуба, березы» · 17:51 «не в игре, в лаунчере конечно же»

**Goal vector.** The window of the launcher follows the seasons. Achieve: in spring petals fall over the background picture, in autumn leaves. Maintain: text and buttons are read and pressed as before.

| By the date of the computer, both days included | What falls |
|---|---|
| 20 December to 20 January | snow, [idea 38](38_launcher_snow.md) |
| 20 March to 20 May | white and pink petals of blossoming gardens |
| 20 September to 20 November | yellow, orange and red leaves of maple, oak and birch |
| the other days | nothing |

Acceptance:
- [x] The season is chosen by the local date. Cases: 19 March nothing, 20 March and 20 May petals, 21 May nothing, 19 September nothing, 20 September and 20 November leaves, 21 November nothing, and the six dates of the snow stay as they are.
- [x] Maple, oak and birch are told apart by their outline on the window at 100 %, each in yellow, orange and red. Seen on the sheet, `komp054_snow.py sheet`.
- [x] The rules of cost, of minimizing and of «Show animations in Windows» of idea 38 hold for petals and leaves. Picture, letters and timer pass, 23 December 18:26. Leaves 1.9 ms at the peak in a calm series. Petals 2.7 ms at the peak, 23 December 18:39.
- [x] He has seen a living window of each season and said yes. 18:38 «да, нравится лаунчер».

**How it is built.** `KrinikOblivionSeasons.cs` names the days and draws the shapes once per size, `KrinikOblivionSnow.cs` moves all three kinds. A petal or a leaf rocks while it swings, turns slowly and tips over: every pixel of its oval asks the drawn shape, so the turn has no steps. Its back is darker. Quiet day about 74 petals or 36 leaves, a storm up to 160 and 78.

[AI] The plan before the work: petals and leaves turn while they fall and sway more than a flake, so a sprite needs a few drawn phases of its turn. The layer of the snow takes the kind of the falling thing as data: sprites, count, speed of the fall, sway, turn. Wind and waves of density are shared. Both seasons fit one version of the launcher, the date to be there is 20 March 2027. I had put it off to a later version, he wanted to see it first. [/AI]

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:12 +03:00)

- What was done: petals fall from 20 March to 20 May and leaves from 20 September to 20 November.
- Where: public since launcher 0.5.4.
- How verified: the borders of the dates, the cost and the pictures on the stand, [run](../../testcases/reports/2026-12-23_launcher054_snow.md). He saw a living window of each season on 23 December, 18:38 «да, нравится лаунчер».
