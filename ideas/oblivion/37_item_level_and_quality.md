# Idea 37 · Items with a level and a quality of their own

> **Created:** 2026-12-23 03:07 +03:00 Minsk · the owner's words in the chat with the seat `creatures`
> **Parent:** [GOAL.md, generation and inheritance](../../GOAL.md#generation-and-inheritance-in-krinik-oblivion)
> **Status:** 🔧 planned on 24 December 2026, [epic 183](../../../OblivionRemastered/plans/183_EPIC_item_quality.md), read in the game file by [research 203](../../../OblivionRemastered/researches/203_item_instances.md). The scale is decided, interview 061.
> **Outbound:** `plans/NEW_native_birth.md` of `feature/creature-generator`, the first stage · rules of Unliminium 3.6 and 6.1 to 6.4

[OWNER] 23 December 2026 03:06 Minsk · «И хочется в будущем ввести уровень предметам в игре, и уровень их качества, например, как в Сварог Дрим это сделано.» · «Будут уровни кчества вверх и вниз от нормального. Нормальное дает 0% бонуса всем характеристикам. Более высокие качества: +10%, +20%, +40%, +80%, +160%. Низкие качества - те же проценты но снижение характеристик»

## Goal and acceptance

Achieve: two swords of one kind differ, by their level and by their quality, and the player sees both on the item.

- Situation. Two steel longswords of the same level, one of normal quality, one a step above.
- Action. The player opens the inventory.
- Result. Both show their level and their quality, every number of the second one is 10 % higher.
- Check. Numbers read by the remote before and after a save and a cold start are the same.

## When an item gets its quality

[OWNER] 24 December 2026 02:59 Minsk, to the seat launcher056 · «По качеству: мы от генератора NPC мягко приходим к тому, что каждый предмет оружия и доспехов в игре будет уникальным, и генерируется в момент генерации моба, сундука или по другим событиям, и в этот момент генерации предмет получает качество. Таким образом игра наполняется уникальными разнообразными предметами»

So quality is no pass over finished items. One place makes an item, throws its level and its quality at its birth and gives it a record of its own.

- Events of birth: a creature or a person is generated, a chest or another container is filled, and further events. Which ones, for example the stock of a trader, a reward, a thing the game puts into the world by hand, is a list for the epic plan, he has not named them.
- Order: the generator of creatures comes first, [phase 140](../../../OblivionRemastered/plans/140_epic139_phase1_birth.md). Its record of a single item is the foundation, containers and the other events use the same code.
- To be proven before the plan: what a record for each item costs in a save and in memory, and that it goes when the item goes. The same question is open for creatures.

## The scale in his words

Eleven steps: normal in the middle with 0 %, five above it with +10, +20, +40, +80 and +160 %, five below it with the same per cents as a reduction.

✅ **Decided: divide.** Nikolai, [interview 061](../../interviews/interview_061_komp_people_altars_quality.md) Q3, answer A, 23 December 2026 19:41. How often a quality appears, his comment there: chance along the curve of Gauss, normal most often, the extremes rarely, «Если память не изменяет - в свароге делали ей. Но могу ошибаться.» How Svarog does it is to be read before the plan. The question was: a reduction by 160 % would leave less than nothing, by 80 % a fifth. Two readings:

| Step below normal | Per cent taken away | Divided by the same factor |
|---|---|---|
| 1 | 90 % stay | 91 % stay |
| 2 | 80 % | 83 % |
| 3 | 60 % | 71 % |
| 4 | 20 % | 56 % |
| 5 | impossible | 38 % |

[AI] Advice: divide. The scale is then a true mirror, the worst sword is about as much worse as the best is better, and every step exists. [/AI]

## How often each quality appears

[OWNER] 24 December 2026 Minsk, to the seat run045 · 00:30 «кривую гаусового распередения редкости качеств нарисуете мне?» · «и таблицы процентов распределения» · 00:35 «двавай гауса таким, чтобы ужасное и мифическое давали 0.5%». ✅ **Decided:** the curve of Gauss with a spread of 1.747 (4.5 / 2.5758). A step k takes the piece from k − 0.5 to k + 0.5, the two ends take the tails. [Page with a slider and the table](mockups/quality_curve.html), made by the seat run045.

| Step | 0 | ±I | ±II | ±III | ±IV | ±V |
|---|---|---|---|---|---|---|
| each, per cent | 22.53 | 19.21 | 11.91 | 5.36 | 1.76 | 0.50 |

## The names of the qualities

[OWNER] 24 December 2026 Minsk, to the seat run045 · 00:28 «Ну и качествам нужно дать имена» · «в карточке подробной там будет написано текстом название качетсва» · 00:29 «в свароге были названия» · «и из TESO можно брать». So the word stands in the card, the numeral in the list.

The row of the seat run045, he has accepted it:

| Step | Russian | English |
|---|---|---|
| V | Мифическое | Mythic |
| IV | Легендарное | Legendary |
| III | Великолепное | Epic |
| II | Отличное | Superior |
| I | Добротное | Fine |
| 0 | Обычное | Normal |
| −I | Сносное | Passable |
| −II | Посредственное | Mediocre |
| −III | Плохое | Poor |
| −IV | Скверное | Wretched |
| −V | Ужасное | Terrible |

- [x] ✅ **Decided.** [OWNER] 24 December 2026 00:40 Minsk, to main045b · «да, имена качеств шикартные».

## What the quality changes

[OWNER] 24 December 2026 00:22 Minsk · «качество как минимум должно влиять на - урон/защиту - вес - цену». So at least the damage of a weapon or the armor of a piece, the weight and the price. The factor of a step is the one of the scale: 1.1, 1.2, 1.4, 1.8, 2.6, below normal divided by it. [AI] A better thing is lighter, as in Svarog. By the full factor the worst daedric claymore would weigh 161, a hero carries 150, so the advice is 5 % of the weight for a step, 25 % at the ends, damage, armor and price by the full scale. [/AI]
- [x] ✅ **The weight goes by the full scale, the other way round.** [OWNER] 24 December 2026 00:41 Minsk · «давай вес по полной шкале, только в обратную сторону. Хорошие - легче, плохие - тяжелее». So the weight is divided by the factor above normal and multiplied by it below: a daedric claymore of 62 weighs 24 at V and 161 at −V, he was shown the whole row.
- **Rounding and the skill,** asked by him on 24 December 2026 00:43 Minsk · «а как округлять предлагаешь дробные?» · «Как будут две механики взаимодейтсовать?». [AI] Answered: quality changes the damage of the weapon itself, a whole number of two bytes in its record, the skill and the Strength multiply after it, so a mythic sword is 2.6 times as strong for everybody. Damage and price to the nearest whole number, at least 1, weight to a tenth. An iron dagger of 5 has 6 at I and at II, from 14 on all steps differ. The formula told to him is the one of 2006, × 0.5 × (0.75 + Strength × 0.005) × (0.2 + skill × 0.015): it gives the 4 the inventory shows for a claymore of 26, a measurement in the game comes before any code. Numbers of the game: `testcases/tools/komp_weapon_numbers.py`. [/AI]
- ✅ **Both agreed.** [OWNER] 24 December 2026 00:46 Minsk · «"Округление предлагаю простое" нравится, согласовали.» · «и формуля нравится, согласовали. Опишем её в мануале и в релиз ноутсах, и графие построим».
- [ ] With the version that brings the quality: the formula in the guide and in the notes, one sheet of charts for the whole mechanic (how often each step falls, damage by the skill for several qualities, weight and price), for the guide, the README and the notes, [OWNER] 24 December 2026 00:35 Minsk · «ну и график шикардый для маруала пользователя, ридми и релизноутсвов».

- ✅ **Quality and enchantment on one thing.** [OWNER] 24 December 2026 22:08 Minsk, to the coordinator · «качество не должно конфликтовать с зачарованием. Тот же мечь можно зачаровать, и он будет нести и эффекты зачарования и качество». How: research 203, section 4a, the cases Q of [TC_komp_items](../../testcases/TC_komp_items.md).

## Where the player reads it

[OWNER] 23 December 2026 03:09 Minsk · «Сейчас в ваниле у не зачарованного оружия и брони внизу справа нет плашки эффектов. Мы сделаем что у каждого предмета будет эта плашка, как минимум, там будет Качество каждого предмета»

- Situation. A sword without an enchantment is selected in the inventory.
- Action. The player looks at the lower right corner of the item page.
- Result. The panel of effects is there, as for an enchanted sword, with at least the line of the quality.
- Check. The widget tree read by the remote shows the panel and the line for a weapon, an armor and an enchanted sword.

**Two sections in the card,** both words to the seat run045 on 24 December 2026 Minsk. [OWNER] 00:27, with [a drawing](mockups/quality_card_his_drawing.webp): the lower right of the inventory, over the belt of the hero · «ну и вот тут внизу нужно уметь открывать карточку предмета, и там будет раздел Качество. И расписано, что оно меняет / Вес +... / Урон +... / Цена +...». 00:28 · «у зачанованных предметов будет раздел Эффекты - там про зачарование / И наш кастомной Качетсво». So an enchanted thing has «Эффекты» and «Качество», an ordinary one «Качество» alone. [AI] The way proposed to him: our section inside the card the game opens by «H · Показать подробности», no second window. [/AI]

✅ **Found, 24 December 2026:** the panel at the lower right is `WBP_OriginalMenu_InventoryDetails_Tooltip`, its `UpdateLayout` shows it only when the thing has effects, `EnchantmentEffectsNb > 0`. So «Качество» is one more list in it and that condition is what hides it today. The big card of the key H is another widget, `WBP_OriginalMenu_InventoryItemDetails`. Next: a still with the panel open on an enchanted thing, the mockup of both sections on it. Earlier candidates by name in the reflection dump of KUMM, folder `/Game/UI/Original/GameMenuLayer/Inventory/ItemDetails/Specific/`: `WBP_OriginalMenu_InventoryItemSpecificContentEffects`, `…ContentWeapon`, `WBP_OriginalMenu_InventoryEffectsTitle`. Before a mockup: [the manuals](../../manuals/README.md) and the approved component sheet, house rules 34 and 48a.

## What is known

- **Svarog's Dream** has 13 steps from Terrible (0) to Absolute (12), nothing below zero. Each step gives +5 % damage, −5 % weight and +2 to the chance of a critical hit, armor, health and mana grow too, [map](../../games/SvarogsDream/GAME_ARCHITECTURE_INTERNAL_MAP.md), [recon](../../researches/svarogs-dream/item-properties-recon.md). Nikolai's scale for Oblivion is a different one, it doubles from step to step.
- **Unliminium** has rarity instead: it multiplies the level of the item, and from the result come the number and the power of its properties, chapters 6.1 to 6.4. Whether quality stands beside rarity or takes its place is a later question.
- **The game already gives a single item a record of its own.** When the hero enchants a sword, the new sword is a record made at that moment and kept in the save, AddCreatedBaseObject in the [classic source](https://github.com/SurDno/tes4decomp-public/blob/56de3ba927dd75906d71ccd655642c3d5af9066f/src/Oblivion/Interface/Menus/EnchantmentMenu.cpp#L626). It is the same way the creature generator takes now. So level and quality can be written into the numbers of such a record. [NOT-TESTED] for this purpose, open are the size of the save with many items, stacks, repair and the shops.

## Order

1. The first stage of the creature generator runs in the game: items from the tables of the game, the level of each item from its creature. The level is kept with the item from the first day.
2. Then an epic of its own for level and quality, with the interface: where the player reads both.

## The quality in the lists, asked on 24 December 2026

[OWNER] 24 December 2026 00:04 Minsk · «по моду качества оружия и брони: прошу предложить варианты, как можно было бы качество отображать в списках. Понятно, что подробно будем писать внизу справа в карточке, но для беглого понимания качества предмета - было бы хорошо придумать, как это отображаться в списке.» · «Сварог пишет качество цифрой в скобках соответствующего цвета (1), (2) и так далее - как пример» · «В Космических рейнджерах рядом с каждым предметом есть римская цифра I, II, III, IV и так далее».

[AI] Five ways were named to him in the chat, a normal thing carries no mark in any of them: 1. a Roman numeral behind the name in the letters of the game, gold for good, dark red with a minus for bad · 2. a number in brackets in the colour of the quality, as in Svarog · 3. one to five small diamonds beside the number at the right, the menus of the game have them in their ornaments · 4. the frame of the icon · 5. the colour of the name. Advice: the first, it stands in the name and so in every list by itself, the diamonds for the card. [/AI] No answer yet.

- [x] [Six mockups](mockups/quality_in_lists.html) on a real still of the list, opened for him on 24 December 2026 at 00:09. [OWNER] 00:06 Minsk · «Качество в списках. Сверстаешь макеты, покажешь в браузере варианты приблизительные».
- [x] ✅ **Decided: a Roman numeral behind the name,** the first mockup. [OWNER] 24 December 2026 00:09 Minsk · «Уровни делаем как 1. Римская цифра после имени». Gold ink for the steps above normal, dark red with a minus for those below, nothing for a normal thing, as on the mockup. **The colours softer and closer to the game:** [OWNER] 24 December 2026 00:10 Minsk · «только цвета нужно будет подобрать нативнее к игре, мягче». [AI] «Уровни» is read as the steps of quality the mockup shows, the level of a thing, 1 and up, is another number of this idea. [/AI]
- [x] **The colours are those players know,** not our own. [OWNER] 24 December 2026 00:11 Minsk · «шкалы цветов качества нужно гуглить, какие во многих играх используют, тчобы игрокам было привычно». Read on the same night: green, blue, purple, orange upwards in [World of Warcraft](https://warcraft.wiki.gg/wiki/Item_Quality) (#1eff00, #0070dd, #a335ee, #ff8000, poor #9d9d9d, common #ffffff) and [Borderlands 4](https://www.sportskeeda.com/mmo/all-gear-rarities-borderlands-4). [The Elder Scrolls Online](https://forums.elderscrollsonline.com/en/discussion/comment/647746) has gold in place of orange and [orange for the mythic things](https://forums.elderscrollsonline.com/en/discussion/comment/6731057), both from its forum. [Diablo 4](https://charlieintel.com/diablo/diablo-4-rarity-system-all-rarity-colors-explained-256002): blue, yellow, orange, gold. Things worse than normal are grey in World of Warcraft and in [Grim Dawn](https://grimdawn-archive.fandom.com/wiki/Items). Above orange there is no common colour: red in [Vermintide 2](https://www.gamewatcher.com/warhammer-vermintide-2-red-items-get-how-to), gold in Diablo 4. Only the page of World of Warcraft was read in full, the rest comes from search results, UESP, TV Tropes and GameSpot refused.
- [x] ✅ **Decided: the scale of The Elder Scrolls Online.** [OWNER] 24 December 2026 00:19 Minsk, to its row of the table · «вот эту шкалу берем» · «белый - нормальный, ноль.» · «Отрицательные - серые и немного отличаются по темноте серого». So 0 white, I green, II blue, III purple, IV gold, V orange, −I to −V five greys. [AI] The worse, the darker, he did not say which way. [/AI] [Three scales](mockups/quality_colours.html) were opened for him at 00:15, the bright colours muted to inks. [AI] Advice: green, blue, purple, orange, red, and grey with a minus for bad things in place of the dark red of the first mockup, or red would mean two things. [/AI]
- [x] **A sign for the normal quality:** the diamond, see the acceptance below. [OWNER] 24 December 2026 00:20 Minsk · «только не понятно, как записывать нормальное качество. такой цифры как ноль нет. может символ какой-то взять». [AI] Four are on the mockup: a diamond, the menus of the game have it in their ornaments, my advice · a dot · N, the zero of the Middle Ages, nulla · nothing. [/AI]
- [x] ✅ **The mockup is accepted, with one grey.** [OWNER] 24 December 2026 00:25 Minsk, to the seat run045 · «давай все плохие качества одним серым, как у тебя -II нарисован. В остальном суппер, нравится». So −I to −V are all #6f6a63, the number tells how bad. The other inks: I #3d6b3a, II #2f5f8f, III #6b4689, IV #94700f, V #b0561a, normal white with the edge #5a463a. [AI] The page showed the diamond for a normal thing, so «в остальном нравится» is read as the diamond. [/AI]
- [ ] 🔴 **The sign is part of the name and scrolls with it.** [OWNER] 24 December 2026 00:23 Minsk · «если название длинное - игра делает для неё скролящуюся вправо-влево строку. Афикс качества должен быть частью этой строки и должен уметь с именем туда сюда скролиться». So no picture beside the name. The row of the list is `WBP_OriginalMenu_InventoryEntry`, a text of the game is `VAltarTextBlock` in `WBP_AltarTextBlock`, one colour for the whole text. ✅ **It can be done with the game's own parts,** read from the files on 24 December 2026, not seen in the game: the coloured text `WBP_AltarRichTextBlock` has the same scroll style and font as the plain one, `inv_entry_name` of the row becomes one. The name of the thing carries the sign in plain letters, so it is seen everywhere, the row of a list puts the colour on it. One change serves the inventory and the containers, the altar, the sigil stone, repair and recharge have four rows of their own. [Game map](../../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md#names-in-the-lists-and-the-panel-at-the-lower-right).
- [x] **The mockup on a whole still of the inventory,** [opened for him](mockups/quality_inventory.html) on 24 December 2026 at 00:24, all eleven steps in the letters of the game, four buttons change the sign of a normal thing. The font of the Russian menus, Kingthings Petrock Rus, has I, V, the minus, the dot and N, no diamond: it would be added to the font. He had asked for it instead of a cut list. [OWNER] 24 December 2026 00:14 Minsk · «для макетирования качесвт - лучше тебе снять скриншот инфентаря в игре». A fresh one in 4K when launcher 0.5.5 is out.
- [x] Softer inks for the numeral, done with the scale above: read the colours of the text, of the gold and of the red the menus of the game use themselves, show three pairs on the same mockup, his eye decides.
