# Idea 52 · A link of the wallpaper list leads to a folder the player does not have

**Created:** 2027-01-02 16:35 +03:00, coordinator 78, found by audit83 in the files of d70 · **Status:** ticket for the next version, S3, no blocker, [the rule](../../PROJECT_HISTORY.md#severity-and-blockers). The same in 0.5.0

KrinikOblivionModPack/art/wallpapers/INDEX.md, line 3, leads to ../wallpapers_source/. That folder exists in the private tree alone. All 24 wallpapers are there, and the link to the 4K picture works.

**Repair:** the first paragraph becomes «В этой папке 24 готовых варианта обоев. Для каждой из четырёх картинок можно выбрать один из двух вариантов обработки и одно из трёх разрешений.» The sources stay private.

**Done when:** every relative link of every .md file in the eight variants leads to a file of the same variant, asked by a program.
