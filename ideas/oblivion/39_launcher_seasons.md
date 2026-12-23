# Petals in spring and leaves in autumn, in the window of the launcher

**Created:** 2026-12-23 17:52 +03:00 · **Parent:** [KOMP mod intake](README.md) · **Status:** ordered by Nikolai on 23 December 2026, not started, no version yet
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
- [ ] The season is chosen by the local date. Cases: 19 March nothing, 20 March and 20 May petals, 21 May nothing, 19 September nothing, 20 September and 20 November leaves, 21 November nothing, and the six dates of the snow stay as they are.
- [ ] Maple, oak and birch are told apart by their outline on the window at 100 %, each in yellow, orange and red.
- [ ] The rules of cost, of minimizing and of «Show animations in Windows» of idea 38 hold for petals and leaves.
- [ ] He has seen a living window of each season and said yes.

[AI] Petals and leaves turn while they fall and sway more than a flake, so a sprite needs a few drawn phases of its turn. The layer of the snow takes the kind of the falling thing as data: sprites, count, speed of the fall, sway, turn. Wind and waves of density are shared. Both seasons fit one version of the launcher, the date to be there is 20 March 2027. Not in 0.5.4, whose file is ready and waits for his eye. [/AI]
