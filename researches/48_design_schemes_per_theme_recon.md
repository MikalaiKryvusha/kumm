# Research 48 — design schemes per theme: what a scheme is, how multi-theme systems build one, how a scheme sheet looks, our tokens audited

> **Created:** 2026-10-21 (a recon subagent of the lead, on the owner's order in idea 12) · **Parent:** ideas/12_component_sheet_and_design_schemes.md
> **Status:** recon written 2026-10-21 09:20 +03:00; sources in `manuals/design_schemes/raw/` (9 downloaded + 3 already in other spheres); the sphere's
> SUMMARY/README and the hook are the lead's; every proposal below is `[AI]` and waits for the owner's word through mock-ups
> **Outbound:** to the lead — the sphere summary (`manuals/design_schemes/SUMMARY.md`), the hook row; to the owner (through the lead, as
> a KUIPS mock-up, never as text) — the look of one scheme frame and whether a semantic layer enters `tokens.json`

## 0. The owner's order (verbatim, idea 12)

«Дизайн схемы (я пишу в множественном числе, так как у нас есть темы, значит под каждую тему будет своя дизайн схема) - иди на разведку в
интернте, что это такое, напиши конспект …» · «когда мы хотим рисовать что-то новое: мы заходим в компоненты, в дизайн схему, смотрим, как
все устроено, переиспользуем многое из того, что уже есть. Чего не хватает - добавляем, и переиспользуем потом в других местах» · «таким
образом дизайны ui/ux будут согласованы, консистентны и в одном "подчерке" и стиле по всему приложению - игре».

Goal vector (Achieve + Maintain): every new screen is drawn FROM one scheme per colour theme (roles, type, spacing, surfaces, lines,
motion) and the scheme never drifts from `tokens.json`. Fit criterion for the scheme sheet (proposal): Scale — scheme frames on the
sheet; Meter — `npx kuips check` + a pair check «sheet ↔ tokens.json»; Target — 6 frames (one per theme in `tokens.json → themes`), 0
drift.

## 1. Sources

Downloaded by `bash tools/manuals/design_schemes_sources.sh` (each via `tools/manuals/page_source.py`; raw/ is off git):

| Slug (`manuals/design_schemes/raw/…`) | What | URL(s) | Licence (as recorded) |
|---|---|---|---|
| `material3-color-roles` | Material 3 scheme = roles + on-colours; tonal palettes, dynamic colour | https://raw.githubusercontent.com/material-components/material-web/main/docs/theming/color.md · https://api.flutter.dev/flutter/material/ColorScheme-class.html · https://raw.githubusercontent.com/material-foundation/material-color-utilities/main/README.md | Apache-2.0 per repos (gh api); Flutter page not verified |
| `radix-colors` | 12-step scales, a job per step; semantic / use-case / mutable aliases | https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale · …/composing-a-palette · https://www.radix-ui.com/colors/docs/overview/aliasing | MIT per repo (gh api) — not verified in page |
| `primer-color` | base → functional → component tokens; modes; high-contrast themes | https://primer.style/foundations/color/overview | MIT per repo (gh api) — not verified in page |
| `atlassian-tokens` | token name anatomy; themes; colour roles; elevation; 8 px spacing; type scale | https://atlassian.design/foundations/tokens/design-tokens · /foundations/color · /elevation · /spacing · /typography | Atlassian docs — read locally |
| `adobe-spectrum` | primitive / semantic / component tokens; contrast-generated scales per theme | https://spectrum.adobe.com/page/design-tokens/ · https://spectrum.adobe.com/page/color-system/ | Adobe docs — read locally |
| `figma-variables-modes` | collections, modes = one value per theme, aliasing | https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes · https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables | Figma Help — read locally |
| `curtis-naming-tokens` | levels of a token name; «Theme ≠ Mode» | https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676 | author's article — read locally |
| `wcag-contrast` | 1.4.3 text 4.5:1, 1.4.11 non-text 3:1, 1.4.1 not colour alone | https://raw.githubusercontent.com/w3c/wcag/main/understanding/20/contrast-minimum.html · …/21/non-text-contrast.html · …/20/use-of-color.html | W3C licence — not verified in page |
| `govuk-colour` | a real scheme page: role names, hex, usage, «do not copy hex» | https://design-system.service.gov.uk/styles/colour/ | «Open Government Licence v3.0» (in the page) |

Already on this PC (not re-downloaded — DRY): W3C DTCG format + **resolver** (themes as modifiers) —
`manuals/gui_ui_ux/raw/design-tokens__community-group/repo/technical-reports/{format,resolver}/` (https://github.com/design-tokens/community-group);
Unreal Common UI style assets — `manuals/gui_ui_ux/raw/unreal-ui/md/02_*.md`
(https://dev.epicgames.com/documentation/en-us/unreal-engine/common-ui-quickstart-guide-for-unreal-engine); Godot theme type variations —
`manuals/godot/raw/godotengine__godot-docs/repo/tutorials/ui/gui_theme_type_variations.rst`
(https://docs.godotengine.org/en/stable/tutorials/ui/gui_theme_type_variations.html).

Not found: no public UI style guide of Oblivion Remastered or any skeuomorphic RPG (searched 2026-10-21: only player threads and the 2005
Natalia Smirnova interview on UESP). m3.material.io is a JS shell (WebFetch: «only the title … no body text») — Material is read from its
code docs. www.w3.org refuses the tool's browser user agent (403) — the same Understanding pages come from the w3c/wcag repository.

## 2. What a design scheme is

Designers use several words for one thing: a **design scheme / style guide / visual language** — the set of reusable *decisions* (not
screens, not components) that every screen is drawn from. The systems read agree on its content and on one idea: a decision has a NAME
(a token) and a VALUE, and screens use the name.

- Atlassian: «Design tokens are name and value pairings that represent small, repeatable design decisions. A token can be a color, font
  style, unit of white space, or even a motion animation designed for a specific need.» — https://atlassian.design/foundations/tokens/design-tokens
- Spectrum: «Tokens can represent many kinds of design decisions, including color, spacing, typography, motion, sizing, and more.» —
  https://spectrum.adobe.com/page/design-tokens/
- A **theme** is a full set of values for the same names. Atlassian: «A theme is a collection of token values designed to achieve a
  certain look or style. Themes are how we switch color schemes and styles everywhere using a single set of tokens.» (same page). This is
  the owner's own reading — «под каждую тему будет своя дизайн схема».
- Material calls the colour part a **colour scheme**: «A color scheme is the group of key color tones assigned to specific roles that get
  mapped to components.» — material-web `docs/theming/color.md`.

### 2.1 The sections of a scheme (the union of the sources)

| Section | What it fixes | Source line |
|---|---|---|
| Colour roles | named jobs (surface, text, accent, border, state, status), not hues | Atlassian: «Color roles describe the intention behind the color.» (/foundations/color) |
| On-colour pairs | each fill has the colour drawn on it | Material: «All tokens have a corresponding `--md-sys-color-on-<token>` for content color with accessible contrast.» (material-web color.md) |
| Interaction states | default · hovered · pressed · selected · focused · disabled | Atlassian anatomy: «color.background.danger.bold.hovered» — property, then modifiers «color role, emphasis level, and interaction state» |
| Surfaces / elevation | layered backgrounds + paired shadows | Atlassian: «Elevations are layered surfaces that form the foundation of UI.» · «Always pair `elevation.surface.raised` with `elevation.shadow.raised`.» (/elevation) |
| Typography scale | a few named sizes, weight, line height | Atlassian type table: `font.heading.xxlarge` 32 px … `font.heading.xsmall` 14 px (/typography) |
| Spacing scale | one base unit and its steps | Atlassian: «Our spacing system is built around a base unit of 8 pixels.» (/spacing) |
| Radii, borders, strokes | line widths, corner shapes | Spectrum primitive example `corner-radius-75` (design-tokens page) |
| Motion | durations and easings | Atlassian and Spectrum list motion among token kinds (quotes above) |
| Materials, iconography | textures, ornament set, icon style | [AI] not in the web systems (they are flat); for us — leather, paper, cast gold, diamonds, chevrons, the (i); Unreal Common UI keeps brushes in style assets (§6) |

## 3. Primitive vs semantic tokens — and why one scheme per theme falls out of them

Every multi-theme system read uses **three tiers**; only the names differ.

| Tier | Spectrum | Primer | Material | Radix | Curtis |
|---|---|---|---|---|---|
| raw values | primitive (`blue-800`) | base | tonal palette (tones 0–100) | scale steps 1–12 | category + variant + scale |
| meaning | semantic | functional | colour role (`primary`, `on-primary`, `surface-container`) | semantic / use-case alias | concept + property + modifiers |
| one component | component-specific | component/pattern | component tokens | — | object levels (component, element) |

Key lines (verbatim):

- Primer: «**Base** color tokens are the lowest level tokens and map directly to a raw value. They are **only** to be used as a reference for
  functional and component/pattern tokens. Base color tokens don't respect color modes and should never be used directly in code or
  design.» · «**Functional** color tokens represent global UI patterns such as text, borders, shadows, and backgrounds. … Functional color
  tokens reference base color tokens under the hood, and respect color modes.» · «**Component/pattern** tokens … are limited and
  functional tokens are preferred.» — https://primer.style/foundations/color/overview
- Spectrum: «Primitive tokens … communicate values with no intent, they are typically used indirectly through semantic tokens as an
  alias.» · «Semantic tokens are the primary way consumers interact with Spectrum design tokens.» — https://spectrum.adobe.com/page/design-tokens/
- Radix: «creating semantic aliases like `accent`, `primary`, `neutral`, or `brand` can be helpful, especially when it comes to theming.»
  · mutable aliases: «you sometimes need to map a variable to one color in light mode, and another color in dark mode» — /overview/aliasing
- W3C DTCG: aliases serve «Creating semantic relationships between tokens» — `technical-reports/format/aliases.md`; syntax `{group.token}`.
- GOV.UK: «Do not copy the specific hexadecimal (hex) colour values. For example, use `govuk-functional-colour("brand")` rather than
  `#1d70b8`. This means that your service will always use the most recent colour palette whenever you update.» — /styles/colour/

**How one scheme per theme falls out.** Components reference only SEMANTIC names; a theme is a different mapping semantic → primitive.
Switching the theme swaps the mapping, every screen follows. Primer: «By inverting the scales, light and dark themes are able to share many
of the same functional color tokens without custom overrides.» Figma does the same with modes: «A mode is a list of values for a variable
in a collection, storing one value per variable. … the layer expresses the value based on the mode it's currently in» — Help Center,
variables overview. The W3C resolver standardises it: a `modifiers.theme.contexts` map whose contexts are token files; «Since order
matters, the last declaration “wins”» (`technical-reports/resolver/resolution-logic.md`) — exactly our `themes` overlay that replaces
base leaves (`src/Unliminium.Ui/DesignTokens.cs` → `WithTheme`).

**Theme ≠ mode.** Curtis: «**Principle: Theme ≠ Mode**. A *theme* may eventually require `on-light`, `on-dark` color applications.»
Our six themes are themes (hue families), all dark — a light «paper» mode would be a second axis, not a seventh theme. [AI]

**Fixed roles across themes.** Material: «Fixed roles … stay the same color between light and dark themes.» (Flutter ColorScheme). Our
title stays blue in every theme by the owner's word («НАЗВАНИЕ ОСТАВЛЯЕМ СИНИМ») — that is a *fixed brand role*, and a scheme frame shows it
as such.

**Generated vs hand-picked palettes.** Material generates a whole scheme from one seed in the HCT space (material-color-utilities README;
Flutter `ColorScheme.fromSeed(seedColor, contrastLevel …)`); Spectrum generates scales by target contrast ratios: «Spectrum colors are
generated using the Leonardo color tool, by plugging in hues and hue ranges through key colors and combined with target contrast ratios for
each color.» (/page/color-system/). Spectrum also warns: «Do not use color functions to modify Spectrum colors.» [AI] Our five non-mana
themes were derived by hand ([AI] in `tokens.json → themes.$description`); a generator by contrast targets would make the 7th theme cheap —
proposal only.

## 4. What a scheme SHEET shows (how the pages are laid out)

Read off the pages themselves (their structure, not invented):

1. **Swatches with role name, token name and hex** — GOV.UK's functional-colour table (name → hex → usage), Primer's role swatches «accent-
   emphasis … success-muted … danger-emphasis» in light and dark side by side (image captions of /color/overview), Spectrum's swatch pill
   «"accent-content-color-default" … hex value #3B63FB».
2. **The scale behind the roles** — Radix's 12-step table («Step 9 … the purest step»), Spectrum's ramp «with contrast ratio labels ranging
   from 1.06:1 to 19.5:1 at each stop», Primer's «Use the theme menu to see how the base scales change per theme.»
3. **Contrast pairs** — the ratio printed on the pair; Spectrum: «These tokens are guaranteed to meet or exceed WCAG contrast minimums when
   placed on background layer colors for each supported color theme.» Radix: «Steps 11 and 12 … are guaranteed to Lc 60 and Lc 90 APCA
   contrast ratio on top of a step 2 background».
4. **Do / don't usage** — Atlassian colour roles («Use the right color role for your situation», do/don't images), GOV.UK «Only use the
   variables in the context they're designed for».
5. **Type specimens** — Atlassian's table: specimen «Aa», token, weight, size, line height.
6. **Spacing ruler** — Atlassian's 8 px base and its scale.
7. **Surfaces and shadows** — Atlassian elevation: sunken · default · raised · overlay, each surface with its shadow.
8. **The same component in every theme** — Primer's button row with «'borderColor-{role}-emphasis' and 'bgColor-{role}-emphasis'
   annotations» in light and dark; Material's scheme images «roles are automatically assigned that map to light theme components».

[AI] One scheme FRAME per theme on a KUIPS sheet, top to bottom: header (theme name RU, id) → colour roles grid (swatch · role · token ·
hex · ratio badge against its pair) → fixed roles (the blue title) → text on surfaces (Gabriela / Manrope / Rubik Black specimens at the
token sizes) → spacing ruler and strokes (stitch, ring, underline widths) → surfaces with their shadows (dim overlay, leather panel, popup)
→ materials (leather, paper tinted by the theme) → states row (default · hover · selected/gold contour · pressed · disabled) → 3–4
components drawn in the theme (dark button, gold main button, selected tab, settings row, (i) popup) — the components themselves live on the
component sheet (idea 12 part 1); the scheme frame only shows them as proof the roles work.

## 5. Contrast checks per theme

- WCAG 1.4.3: «The visual presentation of text and images of text has a contrast ratio of at least 4.5:1»; large-scale text 3:1 (WCAG 2.2,
  https://www.w3.org/TR/WCAG22/). Large = «18 point text or 14 point bold text» (Understanding 1.4.3, raw `wcag-contrast/md/01`).
- WCAG 1.4.11: «visual information required to identify user interface components and states … must have a minimum 3:1 contrast ratio
  with the adjacent color(s)» (raw `wcag-contrast/md/02`) — our chevrons, (i) rings, frames, the selected gold contour.
- Thresholds are not rounded: «4.499:1 would not meet the 4.5:1 threshold» (raw `md/01`).
- Formula (w3c/wcag `guidelines/terms/20/relative-luminance.html`, `contrast-ratio.html`, read 2026-10-21): «L = 0.2126 * R + 0.7152 * G +
  0.0722 * B», channel «if RsRGB <= 0.04045 then R = RsRGB/12.92 else R = ((RsRGB+0.055)/1.055) ^ 2.4»; ratio «(L1 + 0.05) / (L2 + 0.05)».
- Colour is never the only signal (1.4.1, raw `md/03`) — our «!» marks already carry a glyph.
- Brand text is not exempt: «text that has insufficient contrast due to corporate identity or brand guidelines is *not* exempted» —
  logotypes are (raw `md/01`).

**Measured on our tokens today** (script in the scratchpad, translucent colours composited over `color.background` #050b1f first; 9 pairs ×
6 themes = 54 checks): **54 pass.** Weakest: blood `settings-pop-line` on the popup 3.50:1 and blood `settings-arrow` on `settings-dim`
3.87:1 (need 3:1); copper/bronze pop-line 4.88 / 4.93:1; every text pair ≥ 8.47:1. **Proxy, said aloud:** the real backdrop of the menu
and settings is the gate art or the live field under `settings-dim`, not #050b1f — the true ratios are lower and are measured only on
shots of the game (the theme sheets `art/studies/ui_colours/shoot.mjs` already shoot every theme). [AI] A scheme check should read pairs
from the scheme's own «on» table and fail under 4.5 / 3.

## 6. Game examples

- **Unreal Common UI — style assets**: Common UI widgets «reference **Common Style Assets**, making it possible to apply a consistent style
  across multiple menus and HUDs. Any changes you make to a style asset will take effect on every Common UI widget that uses it.» ·
  «Any Common UI widgets that you have not manually assigned a style will use the appropriate Template Style instead. This makes it easy to
  create a global default style for your application.» (raw `gui_ui_ux/raw/unreal-ui/md/02_*.md`, lines 111 and 125). The button style
  asset holds per-state brushes, per-state text styles, minimum sizes and sounds (UE API `UCommonButtonStyle`, search 2026-10-21) — a
  scheme + component style in one asset; a theme = a different set of style assets.
- **Godot — theme type variations** (our engine): «These work like normal theme types, but instead of being self-sufficient and standalone
  they extend another, base type.» · «The control will use a combination of both types giving priority to the type variation.»
  (`gui_theme_type_variations.rst`). Our `ThemeBuilder` already builds one `Theme` per colour theme from tokens (`manuals/godot/SUMMARY.md` 6б).
- **Oblivion Remastered / skeuomorphic RPG style guides**: none public (§1). Our own references stay `researches/24`, `researches/36`
  (Oblivion 2006 ornaments) and the owner's verdicts in `ARCHITECTURE_MANUAL.md` §9.2 (leather, cast gold, diamonds as the mark of a button,
  the gold inner contour = selected).

## 7. How it maps onto our stack

| Web practice | Ours today | [AI] Proposal |
|---|---|---|
| tokens file in DTCG shape | `game/modules/base.ui/theme/tokens.json` (`$type`/`$value`, «shaped like» DTCG — `DesignTokens.cs` header) | keep the file; add a semantic group (below) |
| theme = mapping overlay | `themes.<id>` overlays replace base leaves of the same type (strict) | themes override the semantic/primitive layer only |
| aliases `{group.token}` | not resolved — `DesignTokens.cs` has no alias step (grep 2026-10-21) | add alias resolution (DTCG: «tools MUST follow each reference») — a code change, plan + test |
| generated platform output (Style Dictionary) | `ThemeBuilder` → Godot Theme (АР14; built twice, byte-compared in `game:build`) | also emit CSS custom properties `:root[data-theme=…]` for `design/mockups.html`, so mock-ups use the same roles |
| scheme page per theme | none; `art/studies/ui_colours/` sheets shoot the game per theme | one KUIPS frame per theme, rendered from `tokens.json` by a script |

**The scheme sheet that never drifts (proposal).** A script (e.g. `tools/scheme-frames.mjs`) reads `tokens.json`, and for every id in
`themes` writes one `[data-screen="scheme-<id>"]` block between markers in `design/mockups.html` (or its own fragment file the sheet
loads): swatches, hex, the ratio of every «on» pair computed by the WCAG formula, type specimens at token sizes, the spacing ruler. Then
`npx kuips shoot` / `build` on its own manifest — `design/flow-map-schemes/flow-map.json` → `design/flow-map-schemes.html` (the owner's rule:
a topic gets its own sheet; guide note 11.3). `--check` re-renders and diffs, and the pair `tokens.json ↔ scheme frames` joins
`tools/check-pairs.mjs` — the sheet cannot drift from the tokens because it is generated from them (AGENT_GUIDE: «A mirrored/generated
surface is edited at its SOURCE and rebuilt»). The look of the frame itself is taste → mock-up variants to the owner first.

## 8. Audit of `tokens.json` today (read 2026-10-21)

Counts (node over the file): **48 colour tokens**, **89 size tokens**, 7 font-weight, 5 fonts, 6 unitless numbers; 6 themes, `mana` = base,
each other theme overrides **24** colours; no size, font or number is themed.

**Colour roles that exist** — by NAME there are almost none: the names are per-screen. Prefixes: `settings-*` 21, `settings-pop-*` 8,
`item*` 6 (main menu), `title*` 4, `shade*` 2, `fps*` 2, singles (`background`, `rule`, `separator`, `version`, `author`). Sizes:
`settings-*` 45, `settings-pop-*` 18 — mostly screen coordinates (`settings-pop-left` 930, `settings-side-left` 1000), not scale steps.
`hero-*` tokens: **0** today (plan 59 step 3 will add them) — while the accepted hero master `hcv-a-random` carries **82 distinct colour
literals** in its computed spec (`design/flow-map/specs/hcv-a-random.json`; most frequent `rgb(201,162,74)` ×21 = `#c9a24a`, which is
also gold's `settings-arrow`/`settings-pop-line`, and `rgb(176,128,72)` = `#b08048` = bronze's `settings-arrow`). `design/mockups.html`
holds **323 distinct hex literals** and only fragment-local CSS variables (`--ph-*`, `--chv-*`) — the mock-ups do not read the tokens.

**Roles hidden in equal values.** Inside one theme 48 colours have only **37 distinct values** (bronze and gold alike); the equal groups ARE
the semantic roles nobody named:

| Equal tokens (bronze = gold pattern) | De-facto role [AI] |
|---|---|
| `item` = `settings-label` = `settings-info-text` | `text.default` |
| `item-on` = `settings-tab-on` = `settings-label-on` | `text.selected` |
| `item-on-glow` = `settings-glow` | `accent.glow` |
| `item-underline` = `settings-underline` = `settings-row-bar` | `accent.line` |
| `settings-arrow` = `settings-pop-line` | `border.accent` |
| `item-alert-mark` = `settings-value` = `settings-side-title` (#fff) | `text.strong` (fixed) |
| `settings-pop-shadow` = `settings-pop-text-shadow` | `shadow.default` |

**Not themed (24) — some may be drift, for the lead to judge, not fixed here:** `background`, `settings-dim`, `settings-caption-bg`,
`shade-*` stay mana blue-black (#05…/#02… with a blue tint) in every theme; `settings-preview-line` stays blue `#5fa8ff59` and
`settings-caption` stays `#cfe3ff` in bronze — blue lines on a bronze screen unless intended; the title group is fixed by the owner (correct).

**Type and spacing scales:** 16 text-size tokens with 12 distinct values (104, 44, 28, 27, 26 ×3, 24, 22 ×2, 20 ×2, 19, 17, 15, 13) and 51 distinct size values,
25 of them on a 4 px grid — no type scale and no spacing scale. The smallest (`version` 13, `settings-caption` 15, `settings-pop-text`
17) are below the owner's phone norm for mock-up frames (≥ 28 px smallest, ≥ 38 main text — `ARCHITECTURE_MANUAL.md` §9.5 table) — the
tokens predate that norm.

**What a semantic layer could look like — PROPOSAL ONLY [AI]:**

```jsonc
// tokens.json, new groups (names follow Atlassian/Curtis: category.property.modifier)
"palette": { "bronze": { "100": …, "300": …, "500": …, "700": … }, "gold": {…}, "leather": {…}, "ink": {…}, "mana": {…} },  // primitives, never used by screens
"role": {
  "surface":  { "screen": "{palette.ink.900}", "dim": …, "panel": "{palette.leather.800}", "raised": … },     // elevation pairs with shadow.*
  "text":     { "default": …, "selected": …, "strong": …, "muted": …, "on-accent": … },
  "accent":   { "glow": …, "line": …, "fill": … },
  "border":   { "subtle": …, "accent": …, "selected": "{palette.gold.500}" },   // the owner: gold inner contour = selected
  "status":   { "alert": … },
  "brand":    { "title-top": …, "title-mid": …, "title-bottom": … }             // FIXED in every theme (the owner's blue title)
},
"color": { "settings-label": "{role.text.default}", "item": "{role.text.default}", … },   // today's names stay as component aliases
"themes": { "bronze": { "role": { … ~12 overrides instead of 24 … } } }
```

Consequences: a theme becomes ~12 role values (or one accent ramp) instead of 24 screen colours; a new screen (`hero-*`) aliases roles
and is themed for free; the scheme frame lists roles, not screens. Cost: alias resolution in `DesignTokens.cs` + tests, `ThemeBuilder`
unchanged (it reads resolved leaves). FORK: options <keep per-screen tokens | semantic layer with aliases | full DTCG resolver files> ·
price of error — every screen's colour source; a wrong role split repaints the game · consulted — Primer, Spectrum, Atlassian, Material,
Radix, DTCG (this recon); the owner decides through a mock-up of the scheme frame (the look) and the lead's plan (the structure).

## 9. Decisions made without the owner

- The 9 sources and their slugs; Material read from material-web/Flutter/MCU because m3.material.io is a JS shell; WCAG from the w3c/wcag
  repository because www.w3.org refused the tool's user agent; DTCG, Unreal and Godot sources pointed to in other spheres instead of
  re-downloaded (DRY).
- A recipe `tools/manuals/design_schemes_sources.sh` written beside the other sphere recipes (popularity numbers read by `gh api`).
- The role names in §8 and the scheme frame layout in §4 — `[AI]`, revisable by the owner's word.
