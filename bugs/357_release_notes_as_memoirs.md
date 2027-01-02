# Bug 357 · The notes of 0.6.0 were a report of our work and not news for the player

**Status:** 🔴 OPEN · **Severity:** S1, the trust of the owner, on a public page · **Found:** 2 January 2027, 17:36 to 17:43 Minsk, by KRINIK on his phone, an hour after the release
**Made by:** coordinator 78, who read both halves twice and called the page green. The text grew through the shifts before · **Fixing:** coordinator 79, before the bugs of the backlog

[OWNER] 17:42 · «Я много … раз тебя просил писать лаконично и что приносит игроку!!! Ты … не читал прошлые релизы!! Добавлено Исправлено Реализовано И так далее! А не твои … технические мемуары» · 17:43 «Передай этот твой провал по релизноутсам координатору новому. Пусть исправит и примет меры в организации проекта. Хуки, скилы, канон и так далее.»

## What he found in ten minutes

1. A person inside the tree on the evening picture, taken on 1 January 17:28, before the repair of 2 January 02:53. Nobody had taken it again or looked at it in full size.
2. The gifts listed one by one and the letter shown, the surprise was gone.
3. «Моды меняют города», a word that frightens.
4. «В таблице состава», a phrase cut short, against a rule he has repeated many times.
5. «Дорога вдоль берега», five sentences on how the game places houses.

## Why, as far as I know it

- **The rule was there.** KOMP_RELEASE_NOTES.md holds his words of 21 and 27 December on short lines and on what a player gets. I read the checklist in part and only behind his order to release.
- **I did not open an older release** before I judged this one. 0.6.0.md had 61,665 bytes, 0.5.0.md has 22,979 and 0.4.6.md 22,897.
- **Every check counted and none read.** Pictures tracked, 57 points in each half, numbers equal, 157 links, captions. All green over this text.
- **Rule 42a pulls the other way:** everything that was added stands in the notes. Fourteen rounds of review brought a sentence for each repair, and nobody took one out.

## To do

- [ ] 1. Rewrite the page in both languages **in the style of the update notes on Steam,** his direction since December, the chapter on Valve and the studios in KOMP_RELEASE_NOTES.md. [OWNER] 17:44 · «Как ты … меня буквально воспринимать! Я тебе примеры привожу!» · «Я давно … дал направление стиля!!! Стим!» «Добавлено, исправлено, реализовано» were examples of that style, neither sections nor a formula for every line. Short, lively, what the player gets. File in main and text of the release together, the order lies in the chat of coordinator 79.
- [ ] 2. Canon: rules 35 and 42a say together that a thing is named in ONE line, and small repairs share one. Technical detail goes to the report.
- [ ] 3. Gate in `komp043_publish.py check` and `publish`, seen red on 0.6.0.md of 89734f2 and green on 0.5.0.md: words of a point, size against the last two releases, a list of words of our workshop and of words that frighten.
- [ ] 4. Hook: no Write or Edit of docs/releases/*.md before the last two releases and the checklist were read whole in the last hour, the way of `style-gate.mjs`.
- [ ] 5. Skill for the notes of a release: read the old ones, write, then a fresh reader who knows only the page says for every line what he gets. A line without an answer goes.
- [ ] 6. Pictures: each one is opened in full size, and one that is older than a repair seen in it is taken again. A program can name them by their dates.
- [ ] 7. EXPERIENCE.md, one entry with its class and its guard. A ticket to KAIF when the gap is one of the framework: a green count is no reading.

[AI] Points 2 to 7 are proposals of the one who failed. Judge them anew, the simplest set that would have stopped this page is the right one. [/AI]

## Done so far

Public main 1698053, 5f54c22, 88c2e87, aa61749 and 8ec42fc, the page of the release with them: one picture of the tree, no list of gifts, «дополняют», the table named in full, the shore road in one line. Three rules in the checklist, 9712f12a.

## ✅ The four measures, decided by KRINIK

[OWNER] 2 January 2027 Minsk · 17:47 «Как исправить наш проект, чтобы ты впредь не допускал такой ошибки, а делал сразу правильно?» · on the four points below, the same minute: «Исправляй, передай координатору новому»

They take the place of steps 2 to 6 above. Coordinator 79 carries them out, behind the page.

- [ ] 1. **One sample in place of a pile of rules.** The page of 0.6.0 in the style of Steam, once he has approved it, and five pairs «было, стало» of 2 January. The points of the checklist on text shrink into it.
- [ ] 2. **The notes are written by somebody who did not build.** A fresh chat gets the list of what a player receives, the sample and the pictures, no reports, no bugs. Into the canon and a skill.
- [ ] 3. **A gate on the text itself** in `komp043_publish.py check` and `publish` and on a Write of docs/releases: length of a point, size against the last releases, words of our workshop. Seen red on 0.6.0.md of 89734f2, green on the sample.
- [ ] 4. **He sees the page before the word «Релизим».** House rule 63, point 0: he is asked with the link to the page and never with a row «страница зелёная». A guard for it where one is possible.
- [ ] 5. README, guide and films go the same way: sample, fresh author, check, his eye.

**Why one more reminder is not enough:** at 16:19 the line «Пункт говорит, что получает игрок, и не объясняет устройство мода» stood on the screen of coordinator 78, behind his reading of the page, and he did not hold the text against it. He counted pictures, links and points.

## State, 02.01.2027 17:58 Minsk, coordinator 79

- [x] The page is written anew in both languages and public, 26 KB in place of 61, main and the text of the release are equal. Read by a fresh reader, nineteen lines changed by him. Six more remarks of KRINIK from 17:51 to 17:57 went in, [the pairs](../researches/oblivion/KOMP_RELEASE_NOTES.md#как-звучит-строка--слова-николая-от-2-января-2027).
- [x] 18:00 to 18:02: the warning stands at the top, lines without ornament, the stills weigh half, their addresses stay when only the text changes. He saw the tree load.
- [x] 18:03, «выросли новые дома»: 36 Russian lines written anew after the manuals were read, which should have come first. Coordinator 79 had looked for them at a wrong path and written without them.
- [x] 18:16, «Разговор с Илавом начинается вовремя»: eighteen repairs in Russian and seventeen in English say where, what was before and how it is now. The limit of size in the gate went from 1.3 to 1.6 for it, the refused page had 2.9.
- [ ] Why did no hook stop that? `tools/hooks/style-gate.mjs --cyrillic` asks for the manual before Cyrillic goes into a file, and a Write of .work/coord79/ru.md passed it. Let it ask for docs/releases and for every draft of them.
- [x] His yes to the page, [2 January, 18:53](../PROJECT_HISTORY.md#answers-076): it is the pattern.
- [ ] The old points of the checklist about the text are folded into the pattern.
- [x] The gate on the text, testcases/tools/komp_notes_text.py: 39 faults on the page of 89734f2, none on 0.5.0 and on the new one, test_komp_notes_text.py. It stands in `komp043_publish.py check` and `publish`.
- [ ] The same gate at a commit of docs/releases in the public repository, beside media-gate.mjs commit-msg.
- [ ] The fresh author: an order for a chat that gets the list of what a player gets, the pattern and the pictures, and no reports. A subagent is no fresh reader: the hook of KAIF makes it read the whole canon first.
- [ ] README and guide by the same rules, 0.7.0. The guide calls the chapter «За что воюют гоблины», it has to be «Войны гоблинов».
