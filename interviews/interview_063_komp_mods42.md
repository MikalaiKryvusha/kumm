# 42 одобренных мода: хочу или не хочу

> Created: 2026-12-25 13:20 +03:00
> Status: ✅ ANSWERS RECEIVED 2026-12-25 13:28 +03:00 · 35 «хочу», 7 «не хочу» · carried into the 42 cards and the table of versions
> Source: [OWNER] 25 December 2026 13:14 Minsk, in the chat with the coordinator · «42 одобренных мода, Тоже в отдельном контуре в браузере откройте, как ты уже по модам делал подборку, с пояснением, комментарием твоим и мои выбором хочу или не хочу»

Страница с картинками, пояснениями и выбором открывается одной командой:

```
node tools/mod_choice.mjs interviews/assets/063/texts.json interviews/assets/063/mods.json --out interviews/decisions/interview_063_komp_mods42.decision.json --port 50963
```

Каждый ответ сразу записывается в `interviews/decisions/interview_063_komp_mods42.decision.json`. Повторный запуск показывает уже данные ответы.

**Адресат ответа:** [раскладка модов по версиям](../reports/komp_approved_mods_versions_ru.md), карточки модов в `ideas/oblivion/`, планы 0.4.8, 0.4.9, 0.5.0 и 0.5.1.

## Для агента

- The page asks for a choice, it does not repeat his approvals of 10 to 23 December: he asked for it himself. A mod without an answer keeps its approval.
- After «Готово»: write each answer with its comment into the card of the mod, correct the table of versions, take the refused mods out of it, then close this document.
- The facts on the cards come from `ideas/oblivion/nexus-<number>.md`, the names, pictures and counts from the public list of Nexus, 25 December 2026.
- The test of the page: `node testcases/tools/test_mod_choice.cjs <folder>`.
