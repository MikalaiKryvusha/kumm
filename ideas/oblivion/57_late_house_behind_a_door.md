# Idea 57 · A house that comes a moment after the hero, behind a door

**Created:** 2027-01-02 17:35 +03:00, coordinator 79, out of [bug 353](../../bugs/353_DONE_komp_balcony_of_hillridge.md) · **Status:** ticket for 0.7.0, S3, hardening of KrinikAnvilDock

1. The wait of 15 seconds caught the hero seven times on d65. Not seen by a player's way: the world outside is not loaded yet, the house comes later.
2. A contact whose record MSPR does not know yet, «no placed thing», ends the question at once. Where the place of the game has no floor, the wait could begin there too. Found by audit80 and in the log of d66.

**Done when:** the case of a contact without a record stands in testcases/tools/anvil_dock/production.cpp, red on build 6 and green on the next one.
