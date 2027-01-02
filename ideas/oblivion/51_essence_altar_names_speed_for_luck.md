# Idea 51 · The altar of beast essence promises speed and gives luck

**Created:** 2027-01-02 16:35 +03:00, coordinator 78, found by audit83 in the files of d70 · **Status:** ticket for the next version, S3, no blocker, [the rule](../../PROJECT_HISTORY.md#severity-and-blockers). The same in 0.5.0

Full, both languages. A player chooses «Предложить эссенцию хаоса» at the altar of Mages Guild Infinitum. Luck grows by one and three essences of chaos go, both right. The message says «(Скорость +1)», and with fewer than three it asks for essences of swiftness.

**Cause:** SCPT 000EE3 aaBeastEssenceAltarScript of MagesGuildInfinitum.esp uses the message keys L96 and L99 in two neighbouring branches, Luck and Speed. The table can hold one text for a key, the later one wins. Seen in all 32 combinations of release, language, button and number of essences, .work/audit83/essence70.log.

**Repair:** two keys of their own for the second branch in the script and in both tables of texts, Luck keeps L96 and L99. Look for the same key used for two texts in every other script, a class and not one place.

**Done when:** both offers name their own attribute and their own essence in Full RU and Full EN, and a program over all scripts finds no key with two different texts.
