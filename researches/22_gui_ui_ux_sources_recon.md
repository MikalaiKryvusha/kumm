# Research 22 — sources for the sphere gui_ui_ux: design authorities · Godot · Unreal

> **Created:** 2026-10-19 · on the owner's word (chat ≈ 15:07 «можешь нагуглить и накачать сырья сам…»; ≈ 15:10 «по gui ui ux важно
> скомбирировать: - общий дизайнерский опыт от "акул" из мира дизайна - лучшие практики Godot, так как мы непосредственно с ним работаем -
> лучшие практики Unreal Enginee, так как в меню автор его выбрал»)
> **Parent:** `plans/55_DONE_epic51_p4_summaries_hooks.md` step 5a · epic `plans/51_DONE_EPIC_manuals_knowledge_base.md`
> **Status:** ✅ 2026-10-19 — web recon by a scout (every source read at its URL; stars from the GitHub API 2026-10-19); downloads follow
> **Outbound:** —

## Layer 1 — design authorities

| # | Source | Facts (as the scout read them) | Download |
|---|---|---|---|
| 1 | Game Accessibility Guidelines — https://gameaccessibilityguidelines.com/full-list/ (coordinated by Ian Hamilton) | ≈ 108 guidelines Basic/Intermediate/Advanced + an .xlsx checklist adaptable «No restrictions are placed on its use, beyond republishing it under a different name» (verbatim, re-read 2026-10-19) (https://gameaccessibilityguidelines.com/?p=3164); items «interactive elements large and well spaced», «Allow interfaces to be resized», font size, contrast | the page + the .xlsx |
| 2 | Xbox Accessibility Guidelines 101–123 — https://learn.microsoft.com/en-us/gaming/accessibility/guidelines | v3.2 (2023-06-08), index updated 2026-08-14; no open licence; XAG 101: PC text ≥ 18 px at 1080p, mobile text 72 px at 400 DPI, text scaling to 200 %, icons scale with text | 23 pages (Markdown-backed) |
| 3 | Touch targets — Android https://developer.android.com/guide/topics/ui/accessibility/apps («at least 48dp×48dp. Larger is even better.», updated 2026-09-22) · Apple HIG accessibility JSON https://developer.apple.com/tutorials/data/design/human-interface-guidelines/accessibility.json (44×44 pt default, 28×28 pt minimum) | Material 3 page renders by JavaScript — not read | pages |
| 4 | Nielsen Norman Group «10 Usability Heuristics» — https://www.nngroup.com/articles/ten-usability-heuristics/ | 1994, reviewed 2024-01-30; use with credit; reprint online needs permission | the page (local reading only) |
| 5 | Celia Hodent — https://celiahodent.com/resources/ | no free book (all paid); free articles only | one article at most |
| 6 | Game UI Database — https://www.gameuidatabase.com/ | ≈ 55k screens of 1 341 games; 403 to fetch; screenshot rights unclear | browse online, not raw |

## Layer 2 — Godot 4 UI

| # | Source | Facts | Download |
|---|---|---|---|
| 7 | Godot docs UI — https://github.com/godotengine/godot-docs (CC BY 3.0, 5 830★, pushed 2026-10-19, RST ≈ 660 MB whole) | Containers, Size and anchors, GUI skinning, Theme type variations, Focus navigation, Multiple resolutions (canvas_items + expand, 1280×720 mobile landscape, `content_scale_factor` as a player option, DPITexture for SVG icons); «latest» shows 4.7 | sparse `tutorials/ui/` + `tutorials/rendering/multiple_resolutions.rst` |
| 8 | Maaack/Godot-Menus-Template — MIT, 486★, pushed 2026-09-10 | the most-starred open menu/options/loader template; GDScript — read for structure | clone |
| 9 | Inspiaaa/ThemeGen — MIT, 267★, pushed 2026-05-02 | a Theme generated from code with semantic colours and variants — our tokens → ThemeBuilder idea | clone |
| — | not found | a well-starred Godot 4 UI/settings template in C# | — |

## Layer 3 — Unreal Engine 5 UI (docs on UE 5.8, free to read, no open licence, no public source repo)

| # | Source | Facts |
|---|---|---|
| 10 | Common UI — https://dev.epicgames.com/documentation/en-us/unreal-engine/common-ui-plugin-for-advanced-user-interfaces-in-unreal-engine · quickstart https://dev.epicgames.com/documentation/en-us/unreal-engine/common-ui-quickstart-guide-for-unreal-engine | input routing for layered UIs; style data assets apart from widgets; platform button icons; gamepad cardinal navigation; UI-only input-action tables; video «Introduction to Common UI» (https://forums.unrealengine.com/t/647052) |
| 11 | UMG optimisation — https://dev.epicgames.com/documentation/en-us/unreal-engine/optimization-guidelines-for-umg-in-unreal-engine | Invalidation Boxes, Retainer Panels; «Never use raw attribute binding»; one root Canvas Panel at most; Spacers over Size Boxes; layout-changing animations cost most; talk «Optimizing and Building UI for AAA Games» (Unreal Fest Online 2020) |
| 12 | Lyra game settings — https://dev.epicgames.com/documentation/en-us/unreal-engine/lyra-sample-game-settings-in-unreal-engine | `UGameSettingRegistry` → `UGameSettingCollection` (headers) → `UGameSettingPanel`; every setting has `DescriptionRichText`; an edit condition disables a setting and tells why (Resolution disabled in Windowed); Lyra is UE-only content — read the docs only |

The scout's mapping onto Godot ([AI], its own reading): Common UI activatable stack → a screen stack of Control scenes under `App`; input
routing → `_gui_input` / `accept_event()` and focus; style data assets → Theme + type variations from tokens; invalidation → static Controls,
no per-frame `_process`; GameSettings registry → our `settings.json` schema; edit condition → a disabled row with its reason in the (i) popup.

## Layer 4 — design tokens

| # | Source | Facts | Download |
|---|---|---|---|
| 13 | W3C DTCG format — https://www.designtokens.org/TR/2025.10/ (first stable version 2025-10-28) · repo design-tokens/community-group 2 152★ | the standard JSON shape for `tokens.json` | clone |
| 14 | Style Dictionary — https://github.com/style-dictionary/style-dictionary (Apache-2.0, 4 867★, pushed 2026-10-16) | tokens transformed per platform — our tokens → Godot Theme role | clone (docs inside) |

## Decision for raw/ ([AI])

Download 1, 2 (pages), 3, 4 (pages), 7 (sparse), 8, 9, 10–12 (pages), 13, 14. Not raw: 5 (paid books), 6 (403, rights unclear). Epic, Apple,
Microsoft, NN/g pages have no open licence — local reading only, as every raw is.
