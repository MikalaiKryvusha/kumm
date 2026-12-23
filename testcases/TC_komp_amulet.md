# Test cases · the amulet stays on the chest

> **Created:** 2026-12-23 · **Parent:** [card 5865](../ideas/oblivion/nexus-5865.md) · **Tool:** [run.py](tools/komp-amulet/run.py)
> **Under test:** KrinikAmulet.lua of KrinikOblivionTweaks, Full 0.5.0, `feature/amulet`

**Basis.** [OWNER] 23 December 2026 21:23 Minsk · «5865, амулет Пишем сами». The shirt holds how far an amulet follows the chest, the animation of the amulet has to hold the same number. The page of the foreign mod names the fault: after a load, a door or a fast travel the two differ and the amulet sinks into the chest.

**Dimensions.** The event that brings the fault · the view · the shirt · the sex of the hero · the amulet. Left out on purpose: jewellery of other people, amulets under robes that hide them.

| # | Kind | Steps | Expected | Status |
|---|---|---|---|---|
| A0 | control | the whole set WITHOUT the module | at least one of A1 to A6 shows two different numbers and an amulet inside the chest on the still | refuted. Run m3 of 24 December 2026 00:03: all six show 0.900 of 0.900. Run m4 of 00:40, shirts of 1.000 and 0.600: A1 to A7 and A10 hold their numbers. Run m5 of 00:47, a save made with the amulet on: A8 holds. The still of A10 shows the back of the hero, so only its number is known |
| A1 | smoke | third person, amulet on, another shirt that shows it | the two numbers are the same, the amulet lies on the shirt | |
| A2 | | the amulet off and on | the same | |
| A3 | | a shirt with another number | the number of the new shirt | |
| A4 | | first person and back | the same after the return | |
| A5 | smoke | a way into a cave | the same | |
| A6 | smoke | a travel into a town | the same | |
| A7 | | a minute among people | the same, the cost of the module read from its lines | |
| A8 | | a save made with the amulet, loaded after a new start | the same | |
| A9 | | a woman | the number for a woman | |
| A10 | | the necromancer's amulet 000146C6 | the comment on the page says it still sinks sometimes: look at the still | |
| A11 | boundary | a robe that hides the amulet, on a horse, in the water | no line «failed» in the log | |
| N1 | neighbour | the chameleon of KrinikStatus.lua in the same minute | the amulet fades with the hero | |
| P1 | cost | a minute in Bruma | the worst call under 0.1 ms, the sum of a minute under 5 ms | |
