# Research 47 — the component sheet: what a reusable UI component library is, how it is documented and governed, and our first inventory

> **Created:** 2026-10-21 · by a subagent of the lead, on the owner's word (chat 2026-10-21 ≈ 09:07–09:08, verbatim in idea 12)
> **Parent:** ideas/12_component_sheet_and_design_schemes.md (item 1 «лист с компонентами»)
> **Status:** 🔬 recon done 2026-10-21 09:18 +03:00 — 9 sources downloaded into `manuals/ui_components/raw/`; the sphere's README, SUMMARY and hook are the lead's
> **Outbound:** the summary `manuals/ui_components/SUMMARY.md` and its hook (the lead) · the sheet's shape (§7) and the first inventory (§8) → the owner, as mock-ups on a KUIPS sheet, with the forks of §10 in ONE combined interview

The owner's order (idea 12, verbatim): «лист с компонентами - иди на разведку в интернте, что это такое, напиши конспект …
переиспользуемые компоненты, которые переиспользуются везде по приложению» · «когда мы хотим рисовать что-то новое: мы заходим в
компоненты, в дизайн схему, смотрим, как все устроено, переиспользуем многое из того, что уже есть. Чего не хватает - добавляем, и
переиспользуем потом в других местах» · «таким образом дизайны ui/ux будут согласованы, консистентны и в одном "подчерке" и стиле по всему
приложению - игре».

How to read: [S1]…[S11] are the sources at the end; quotes are verbatim from the copies on this PC (`manuals/ui_components/raw/<slug>/md/`,
searched with `rg`). The design-scheme half of idea 12 (colours, type, spacing per theme) is a sibling recon; here it appears only where a
component meets its tokens (§5). Everything marked [AI] is the agent's reading or proposal, not a source's claim and not the owner's word.

## 1. What a component sheet is — the industry's names for the owner's idea

The owner's «лист с компонентами» is what the industry calls a **component library** (also «design library», «UI kit», «pattern library»
for larger groupings), the central part of a **design system**:

- NN/g [S3]: «A design system is a set of standards for managing design at scale, reducing redundancy and creating a shared language and
  visual consistency across channels.» · «Design systems provide a single source of components, patterns, and styles and unify disjointed
  experiences» · «**Component libraries** (also known as **design** **libraries**) are what many people associate with design systems:
  these thorough libraries house predetermined, reusable UI elements and serve as a one-stop shop for designers and developers alike».
- NN/g [S3] separates the three repositories a design system holds: a **style guide** (brand, colours, type — our «дизайн-схема»), a
  **component library** («individual UI elements») and a **pattern library** («collections of UI-element groupings or layouts»).
- Figma [S5]: «Components are elements you can reuse across your designs. They help to create and manage consistent designs across
  projects.» Two halves: «A **main component** defines the properties of the component. An **instance** is a copy of the component you can
  reuse in your designs. Instances are linked to the main component and receive any updates made to the component.»
- Storybook [S6]: «Storybook is the single source of truth for your UI. Stories index all your components and their various states, making
  it easy for your team to find and reuse existing UI patterns.»
- Game studios do the same under the name «UI kit». Riot, on the League of Legends client [S11]: «The implementation of the modal utilizes
  the frontend UI kit, a facilitating toolkit program developed by frontend engineers, that provides helper functions and useful templates
  to meet basic UI needs. Taking advantage of the UI kit also ensures the aesthetics of the modal are in line with the client environment.»
  Unreal [S9]: «Every **Widget Blueprint** that you create with UMG is considered a **User Widget** that can be reused and placed within
  other Widget Blueprints.»

The owner's goal sentence («согласованы, консистентны и в одном подчерке») is word for word the benefit NN/g names [S3]: «Teams can continue
to use the same elements over and over, reducing the need to reinvent the wheel and thus risking unintended inconsistency.» It is also
Nielsen heuristic 4 «Consistency and standards» (already in `manuals/gui_ui_ux/raw/nngroup-heuristics/`).

**The two halves every source keeps apart** — and so must we: the **catalogue** (the place you look: Figma library, Storybook, Pattern Lab,
GOV.UK's website; for us — a KUIPS sheet) and the **implementation** that the product reuses (code components, Widget Blueprints, Godot
scenes and theme variations). Brad Frost calls keeping them in sync the «holy grail» [S1 ch. 5]: «**The design system holy grail involves
creating an environment where the pattern library and live applications are perfectly in sync.**»

## 2. The catalogue's structure — atoms → molecules → organisms → templates → pages

Atomic Design [S1 ch. 2] is the most-cited structure:

| Level | Brad Frost's definition (verbatim) |
|---|---|
| Atoms | «the foundational building blocks that comprise all our user interfaces … like form labels, inputs, buttons, and others that can’t be broken down any further without ceasing to be functional» |
| Molecules | «relatively simple groups of UI elements functioning together as a unit» — e.g. label + input + button = a search form; «a simple, portable, reusable component that can be dropped in anywhere» |
| Organisms | «relatively complex UI components composed of groups of molecules and/or atoms and/or other organisms. These organisms form distinct sections of an interface» |
| Templates | «page-level objects that place components into a layout and articulate the design’s underlying content structure» |
| Pages | «specific instances of templates that show what a UI looks like with real representative content in place» — and «essential for testing the effectiveness of the underlying design system» |

Three cautions from the same book:
- «**Atomic design is not a linear process**, but rather a mental model» [S1 ch. 2] — the levels are a way to file and find, not a waterfall.
- The names are optional: «You can name and categorize these folders however you'd like, including changing the labels “atoms”,
  “molecules”, and “organisms” … The most important consideration is to establish naming and categorization that is most effective for
  your team.» [S1 ch. 3]
- **Name a component by what it is, never by where it lives**: «**The more agnostic pattern names are, the more versatile and reusable they
  become.** … rather than naming your component “homepage carousel” … you can simply call it “carousel”» [S1 ch. 5]. [AI] This bites us
  today: our arrows and popup are tokens and theme types named `settings-arrow`, `SettingsArrow`, `SettingsPopup`, `settings-pop-*`, and the
  hero screen is about to reuse them — a context name on a component that is no longer settings-only (§8, §10 F3).[/AI]

[AI] For us: our «pages» are the master mock-ups already on `design/flow-map.html` (`mm-a1`, `st-c`, `hcv-a`, `popq-q1`); our «templates»
are the screen layouts (settings: tabs on top · column left · preview right); the component sheet holds atoms, molecules, organisms.[/AI]

## 3. What one component entry documents

Every authority converges on the same fields. NN/g's list for a component library [S3] (verbatim headings): «**Component name:** a specific
and unique UI component name, to avoid miscommunication between designers and developers» · «**Description:** a clear explanation for what
this element is and how it is typically used, occasionally accompanied by do’s and don’ts» · «**Attributes:** variables or adjustments that
can be made to customize or adapt the component for specific needs (i.e., color, size, shape, copy)» · «**State:** recommended defaults and
the subsequent changes in appearance» · «**Code snippets**» · the frameworks to implement it.

GOV.UK's Button page [S4] shows the same entry as a living page, in this order of sections: **When to use this component** («Use the button
component to help users carry out an action like starting an application or saving their information.») · **How it works** (wording rules:
«Write button text in sentence case, describing the action it performs») · the **variants**, each with its own rule — Default («for the main
call to action on a page»), Start, Secondary («for secondary calls to action»), Warning («designed to make users think carefully … They only
work if used very sparingly»), on dark backgrounds, Disabled («have poor contrast and can confuse some users, so avoid them if possible»),
Grouping («Use a button group when two or more buttons are placed together») · behaviour edge cases («Stop users from accidentally sending
information more than once») · **Research on this component** · **Recent changes** · **Help improve this component**.

Material 3 [S7] documents a button as **types** («There are five types of common buttons: elevated, filled, filled tonal, outlined, and
text»), **accessibility and states** («By default, disabled buttons are not focusable with the keyboard, while "soft-disabled" buttons
are»), and a **token table** per type (`--md-filled-button-container-color` → `--md-sys-color-primary`, `…-container-shape` →
`--md-sys-shape-corner-full`, `…-label-text-font` → `--md-sys-typescale-label-large-font`).

Atomic Design adds two fields game teams rarely write and always need [S1 ch. 3]:
- **Living annotations** — «A UI’s documentation should contain insights from every discipline involved in creating it, and—this is
  key—should be baked into the living, breathing design system.»
- **Lineage** — «Pattern Lab's lineage feature displays what patterns make up any component, and also shows all the places that component is
  employed» · «**we’d immediately know which patterns and templates would need to be retested and QA’d to ensure nothing breaks with the
  changes**».

[AI] The entry for our sheet, distilled (each field cites its source):

| Field | What it says for us | Source |
|---|---|---|
| Name + id | one agnostic name (RU for the owner, EN id `cmp-<name>`) | NN/g name; Frost «context-agnostic» |
| Purpose / when to use | one line; when NOT to use (the do/don't) | GOV.UK «When to use»; NN/g do's and don'ts |
| Anatomy | the parts drawn and labelled (e.g. the button: dark contour, lighter inner band, diamonds, label, medallion, chevron) | Material types/specs; GOV.UK «How it works» |
| Variants | the named kinds (dark · gold main · progress) and the rule which one goes where | GOV.UK variants; Figma variant properties |
| States | normal · hover/focus · pressed · selected · disabled — each drawn | NN/g «State»; Common UI style brushes (§4) |
| Properties | what an instance may change (text, icon, medallion side, enabled) — and nothing else | Figma component properties; UMG exposed variables |
| Tokens | the tokens it reads, per state | Material component → system → reference tokens |
| Finger and text norms | target ≥ 114 px, text ≥ 38 px in the 1920×1080 frame (manual §9.5) | our canon |
| Lineage | where it is used (frame ids) and what it is made of | Frost lineage |
| Owner's words | the verbatim decisions that made it (with dates) | our canon (`[OWNER]` quotes) |
| Status | accepted · review · rejected (the three sheets) | our KUIPS rule (guide note 11) |
| In the game | the theme type variation / scene that implements it, or «not yet» | Frost «holy grail» |

## 4. Variants, properties and states — the vocabulary

- **Variant** (Figma [S5]): «Variant properties are the variable aspects of our component. For example: the properties of a button
  component could be the `size`, `state`, or `color`.» · «All variants within the component set should use the same properties and values,
  but each variant needs to be a unique combination of them. You don’t need to have a component for every possible combination».
- **Component properties** (Figma [S5]): «Component properties are the changeable aspects of a component. They allow you to communicate
  which parts of a component can be changed, such as: Which layers in a component have the option to be hidden or shown · Whether an
  instance can be swapped … · Which text strings can be changed» — the types are boolean, instance swap, text, variant (and slot).
  Why: it «reduces time needed to refer to documentation, improves accurate usage of components and design systems, and decreases the need
  to select and override individual layers.»
- **States as data** — Unreal Common UI's button style asset (`UCommonButtonStyle`, [S9]) carries one brush and one text style per state:
  `NormalBase`, `NormalHovered`, `NormalPressed`, `SelectedBase`, `SelectedHovered`, `SelectedPressed`, `Disabled`, plus per-state sounds
  (`HoveredSlateSound`, `PressedSlateSound`, `SelectedClickedSlateSound`). Common UI's own pitch (already on this PC,
  `manuals/gui_ui_ux/raw/unreal-ui/`): «New **style data assets** that separate styling information from UI elements, making it easier to
  share styling among multiple UIs.» [AI] Note «Selected» is a separate axis from hover/press — exactly the owner's rule that gold inside a
  contour means a SELECTED element (manual §9.2: «Золотой контур внутри — признак ВЫБРАННОГО элемента»).[/AI]
- **Per-instance override, shared look** — UMG templates [S9]: «create variables for how your UI widget functions or looks that can be
  overwritten on a per-instance basis … This is useful if you have a series of Buttons in a menu that you want to look and act the same but
  produce different results when pressed.» · «By creating your button as a User Widget, you can reuse it in any other Widget Blueprints
  without additional work.»
- **Stories = states on show** — Storybook [S6]: «A story captures the rendered state of a UI component.» · «Each story allows you to
  demonstrate a specific variation of that component» · «Verify hard-to-reach edge cases of UI.» Args make composites cheap: «Composite
  components often pass their arguments unchanged to their child components, and similarly, their stories can be compositions of their
  child components stories.» Docs are generated from stories (Autodocs: «transforming your stories into living documentation»).
- **Godot's name for a variant is a theme type variation** (`manuals/godot/raw/godotengine__godot-docs/repo/tutorials/ui/gui_theme_type_variations.rst`):
  per-control overrides: «This approach quickly becomes hard to manage, if you need to share the same custom look between several controls … you can use
  theme type variations. These work like normal theme types, but instead of being self-sufficient and standalone they extend another, base
  type.» · «you would create a new type, e.g. ``GrayButton``, and mark it as a variation of the base ``Button`` type.» Behaviour + structure
  reuse is a saved scene instanced many times (`…/tutorials/scripting/nodes_and_scene_instances.rst`).

## 5. How components map to tokens

Material [S7]: «Material is expressed in design tokens, which are the building blocks of all UI elements. Each component token maps to a
system token, which has a concrete reference value.» Three tiers: «Reference tokens hold concrete values, such as a hex color, pixel size, or
font family name» · «System tokens define decisions and roles that give the design system its character, from color and typography, to
elevation and shape» · «Component tokens are design attributes assigned to elements. They can be system tokens or concrete values.» A theme
changes the lower tiers and every component follows.

[AI] Our `game/modules/base.ui/theme/tokens.json` today has groups `font`, `font-weight`, `color`, `size`, `number`, `themes` (six themes
override base keys). Its keys are already component tokens by habit (`settings-arrow`, `settings-pop-bg`, `item-on`) but they point to raw
values, not to shared system tokens — so a new component copies a hex instead of reusing a role. The Material layering is the cure the
design-scheme recon will weigh: themes rewrite system tokens (leather, gold, copper, text-on-leather), components reference them. Whether
to move to that shape (and to W3C DTCG `$value` syntax, `manuals/gui_ui_ux/SUMMARY.md` §5) is a fork for the owner (§10 F2).[/AI]

## 6. The workflow — check the library first, add what is missing, reuse

Brad Frost's governance process [S2] is the owner's sentence turned into ten steps:

1. «Teams should default to using the design system's components to help create new product work. **The best case scenario is that a team
   comes to the library, finds the component they need and finds that it fulfills all their requirements.**»
2. When it is missing or gets you «90% of the way there, but not 100%», talk first: «Often the design system team can help guide the product
   team to an existing solution that meets the requirements.»
3. Decide: **a «snowflake»** («a one-off component that only really pertains to one specific product or use case») **or part of the
   system** («a component or variation that is part of library that serves all products … perhaps adding an "x" button to a card component
   in order to make it dismissable»).
4–5. Prototype the concept and review it together until it meets the requirements.
6. Build it in the workshop and test: «**Content** - can this component or variation handle a variety of content situations (such as
   lengthy or internationalized text)?» · accessibility · devices · responsive · functionality · «**Create stress test examples**».
7. Final review. 8. «the component/variation will be documented on the style guide website … the changelog will be updated». 9. Release.
10. Adopt in the product and QA.

Why it matters [S2]: «Product teams' primary concern is getting work out the door … Teams get creative and will find ways of getting things
done, which may involve hacking styles, creating a slew of one-off components» · «**Establishing a design system governance process is
perhaps one of the most important things you can do to prevent entropy from taking over your design system**».

The questions every governance plan must answer [S1 ch. 5]: «What happens when an existing pattern doesn’t quite work for a specific
application? … How are new pattern requests handled? How are old patterns retired? … Who approves changes to the design system? Who is
responsible for keeping documentation up to date?» The three kinds of change are «modification, addition, and removal», and the warning
against bloat: «**If every whim results in a brand new pattern, the design system will become a bloated and unwieldy Wild West.** It’s worth
asking if this is a one-off situation or something that can be leveraged in other applications.» A practical rule: «assume a one-off until a
different team encounters a similar use case.»

GOV.UK [S4] writes the gate as two pairs of criteria. To propose: «**Useful** — There is evidence that this component or pattern would be
useful for many teams or services» · «**Unique** — It does not replicate something already in the Design System.» Before publishing:
«**Usable** — It has been tested in user research …» · «**Consistent** — It reuses existing styles and components in the Design System where
relevant» · «**Versatile** — The implementation is versatile enough that the component or pattern can be used in a range of different
services». The first step of proposing is literally «Check if someone else has already suggested your idea». NN/g [S3] adds the price:
design systems need upkeep so they do not become «outdated, obsolete, or overcrowded with redundant entries».

[AI] Mapped onto our team of two (the owner = the approver and the eye; the agent = maker and user), the workflow becomes a step of the
owner's existing UI way (guide note 11):

| Step | In our process |
|---|---|
| 0. Look first | before drawing ANY new frame, open the component sheet and the design scheme; list which components the new screen uses |
| 1. Reuse | the new frame is built from those components' CSS classes unchanged; their states and variants as on the sheet |
| 2. Missing or 90 % | name it: a new component, a new VARIANT of an existing one, or a snowflake (one screen only) |
| 3. Snowflake | lives only in its screen's frame; promoted to the sheet when a second screen wants it («assume a one-off until …») |
| 4. New component / variant | drawn on the component sheet as a specimen (variants × states × one theme), shown to the owner beside the screen that needs it |
| 5. Owner's verdict | moves the specimen between the accepted · review · rejected sheets (the three-sheet rule) |
| 6. Then code | a theme type variation in `ThemeBuilder` (+ tokens) or a reusable Control scene; the entry's «In the game» field is filled |
| 7. Change an accepted component | a modification is a taste change → mock-up first; its lineage lists every screen to re-shoot and re-check |

## 7. How it maps onto our stack — [AI] proposal

All of this is the agent's proposal for the owner's eye; nothing here is decided.[/AI]

[AI]
- **Catalogue = one more KUIPS sheet**, by the owner's rule «a design question gets its OWN sheet» (guide note 11.3):
  `design/flow-map-components.html`, manifest `design/flow-map-components/flow-map.json`, frames `cmp-*` drawn in `design/mockups.html`
  under one CSS marker `⟪cmp:css⟫` (prefix every selector — EXP-0035). One frame per component = a specimen board: its variants in rows,
  its states in columns, its anatomy labels, its finger-size ruler, and the theme name in the corner (the KUIPS «Слои» widget groups rows:
  Atoms · Molecules · Organisms). Accepted components stay on that sheet; a candidate waits on the review sheet like any frame.
- **The specimen is the SAME CSS the screens use** — the frame instantiates `.btn`, `.btn.go .med`, `.arr`, `.card.on` … exactly as
  `hcv-a` does, never a re-drawing (otherwise the sheet and the screens drift — Frost's holy grail in miniature). `tools/mockup-styles.mjs`
  already extracts a frame's computed styles into a spec; pointed at a `cmp-*` frame it yields the component's spec once, for every screen.
- **Entry text** (§3 table) lives in the frame's KUIPS `note` and in a short `design/components/<id>.md` only if the note overflows —
  one fact, one place.
- **Implementation in Godot** — two kinds, matching the sources: a **look-only** component = a theme type variation built by `ThemeBuilder`
  from tokens (today 14 of them: `MenuItem`, `SettingsTab`, `SettingsArrow`, `SettingsPopup` …); a component **with structure or
  behaviour** (the progress button with its medallion, the carousel, the (i) dot + popup) = a reusable C# Control class or a saved scene
  (`SettingInfoPopup`, `InfoDot`, `SettingRow`, `MenuItem`, `Diamond` already are such classes). Unreal's lesson [S9] — style data separate
  from the widget, per-instance overrides limited to declared properties — maps onto: the variation carries the look, the class exposes
  only the entry's «Properties».
- **Lineage cheaply** — a frame's classes are greppable: `grep -o 'class="[^"]*btn go[^"]*"' design/mockups.html` lists every use; a small
  script could print «component → frames» for the whole sheet (not built).
[/AI]

## 8. The first inventory — what we already have (from `design/mockups.html` and `game/Ui/`)

Found by reading the accepted masters' markup and `design/flow-map/specs/hcv-a-random.selectors.json` (the selector list plan 59 already
cut for the hero screen), the three sheet manifests, and `game/Ui/*.cs`. Owner quotes are from `ARCHITECTURE_MANUAL.md` §9.2 and the
`MASTER_PLAN.md` decision log. «In game» = a class or theme variation exists in `game/Ui/`.

**Atoms**

| # | Component | Where (frame ids) · CSS | Variants / states seen | Owner's word | In game |
|---|---|---|---|---|---|
| A1 | Dark leather button (dark contour, lighter inner band, diamonds at the ends) | `hcv-a`, `hcv-a-random` · `.btn` (e.g. «Нет» in `.modal`) | normal; [AI] hover/pressed/disabled not drawn | «темный контур, небольшое осветление основного цвета внутри у контура» · «ромбики по краям кнопко - хороший визуальный признак кнопки» | no (plan 59 step 3) |
| A2 | Gold main button (cast old gold in a frame) | `hcv-a-random` · `.modal .btn.go` («Да»); `hcf-a` | normal | «кнопки такие делаем» (style A); the gold frame kept (manual §9.2) | no |
| A3 | Die button (random hero) | `hcv-a`, `hcv-a-random` · `.btn.dice .gl` | normal | «кнопку случайного героя вверх вправо вынесем» | no |
| A4 | Arrows ‹ › — two families today | hero carousel `.carousel .arr.l/.r` (`.off` = disabled at the end); settings picker `.pick i` in `st-c`, `popq-q1`; sizes `chv-a/b/c` (review) | normal · off; three size variants pending | «они нужны кнопкам листания влево вправо» · «кнопочки шеврончики … пальцем тапать» | settings arrows yes (`SettingsArrow`); carousel no |
| A5 | (i) round button | `st-c` `.info`/`.info.hot`; `hcv-a` `h3 .info` | normal · hot (its popup open) | «круглая (i) кнопочка» (№005); not on tabs (guide note 13.0) | yes (`InfoDot`) |
| A6 | Tab (top bar) — settings style | `st-c`, `popq-q1` · `.tabs span` / `.on` | normal · selected | №005 «вверху табы» | yes (`SettingsTab`, `SettingsTabOn`, `TabsBar`) |
| A7 | Book tab «tongue» with copper pointers ▸ ◂ | `hcv-a` · `.tabs2 span` / `.tabs2 span.on` | normal · selected | «как в обливион выделения делают?» → tongue of the card's leather, gold frame, two copper pointers | no |
| A8 | Main-menu item (word + underline + diamond) | `mm-a1` · `nav a` / `.on` | normal · on · alert «!» (Моды) | «верхний вариант топ» (A1 accepted) | yes (`MenuItem`, `Diamond`; token `item-alert`) |
| A9 | Back link «← Назад» | `st-c` · `.foot .back` | normal · on | — [AI] | yes (`SettingsBack`) |
| A10 | Value delta mark (+5 / −5 / muted 0) | `hcv-a` · `.vlist td.v.plus/.minus/.dot` | plus · minus · zero | «+5 -5 стали хорошо заметными» (Gabriela ≥ 24 px) | no |
| A11 | Heading with ruled line | `hcv-a` · `.vlist h4` + `.rule` | — | «Слева дать заголовок Атрибуты, справа дать заголовок навыки» | no |
| A12 | Wordmark title (ice blue) | `mm-a1`, `st-c` · `.wordmark.ice` | — | «НАЗВАНИЕ ОСТАВЛЯЕМ СИНИМ» | yes (main menu) |
| A13 | Version line | `mm-a1`, `st-c` · `.version` | — | — | yes (`VersionText`) |

**Molecules**

| # | Component | Where · CSS | Made of | Owner's word | In game |
|---|---|---|---|---|---|
| M1 | Progress button (dark/gold plate + copper medallion with a sharp light chevron) | `hcv-a` · `> .btn.go` + `.med svg` | A1/A2 + medallion | «справа унутри нужен медынй мебальон со светлым шевроном внутри» · «Все в кнопке резкое угловатое» · medallion not touching the edge; [AI] on the left for «Назад» | no |
| M2 | Value picker ‹ value › | `st-c` · `.pick` | A4 + value text | №005 | yes (`SettingsPick`) |
| M3 | Settings row (label · picker · (i)) | `st-c` · `.list .item` / `.item.on` | label + M2 + A5 | №005 «Позле каждой настроки должна быть круглая (i)» | yes (`SettingRow`) |
| M4 | Race card (unselected · selected = gold contour inside) | `hcv-a` · `.carousel .card` / `.card.on` (`i` = portrait slot) | plate + label | «золотой контур внутри - это признак выбора элемента» · «Эльф у тебя выбран - верно» | no |
| M5 | Attribute / skill table row | `hcv-a` · `.vlist td:first-child` + A10 | label + delta | «все рядом»; the reusable «list of values» — variants A/B/C wait for his pick (STATUS 00.3) | no |
| M6 | Section heading with (i) | `hcv-a` · `h3:first-child .info` | heading + A5 | «Верни заголовок в карточку, поставь к нему i кнопку» | no |
| M7 | Tab bar | `st-c` · `.tabs`; `hcv-a` · `.tabs2` | A6 or A7 ×N | — | settings bar yes (`SettingsTabs`) |

**Organisms**

| # | Component | Where · CSS | Made of | Owner's word | In game |
|---|---|---|---|---|---|
| O1 | (i) popup (smooth dark leather, square corners, bright text, own title colour, 1 px text shadow) | master `popq-q1` (+ per-theme `popd-*`) · `.pop` (`b` title, `dl` value notes) | panel + title + text + notes grid | №013 «Д, но следует теме цветовой»; №017 Q-1 «с прямыми углами мне нравится больше» | yes (`SettingInfoPopup`, `SettingsPopup`, `SettingsNotes`) |
| O2 | Dialog «Да · Нет» (dim + leather panel + die icon + question + two buttons) | `hcv-a-random` · `.modal-dim`, `.modal`, `.modal .die`, `.modal p`, `.modal .btn.go` / `.btn` | A1 + A2 | «Создать случайногогероя? - так пишем в диалоге»; [AI] «Да» · «Нет» | no |
| O3 | Horizontal carousel (‹ track of cards ›, smooth scroll, «as many as you like») | `hcv-a` · `.carousel .track .cards` | A4 ×2 + M4 ×N | «листающийся горизонтально список, с кнопками прокрутки плавной … сколько угодно элементов» | no |
| O4 | Scrolling sheet (vertical list with scrollbar, two columns) | `hcv-a` · `.vlist .sheet .two`, `.bar i` | A11 + M5 ×N + scrollbar | «лист обычтный, с вертикальным скролом» · «добавить в него скрол» | no |
| O5 | Leather panel (card) | `hcv-a` · `.leather` | — | «всю карточку на экране левее» (48 px from the edge) | no |
| O6 | Settings list + side preview | `st-c` · `.list`, `.side .preview`, `h4`, `p` | M3 ×N + preview | №005 «Справа … превью реального игрового мира» | yes (`SettingsList`, `SettingsCaption`) |
| O7 | Main-menu row | `mm-a1` · `nav` | A8 ×N | A1 accepted | yes (`MenuRow`, `MenuHead`) |

**Seen only on review/rejected sheets (candidates, not yet components):** the save-file row with a red «!» and reason (`ld-a`), the mod
row with a red «!» and the tabs Обзор · Конфликты · Данные (`mods-a`), the hub's top tabs Герой · Инвентарь · Карта · Журнал · Меню
(`ph-a/b/c`), HUD gauges and docks (`hud-a/b/c`). [AI] The red «!» already exists twice (menu item alert A8, save/mod rows) — the first
candidate for an «alert mark» atom.[/AI]

[AI] Two findings the inventory makes visible:
1. **Two arrow families** (A4: settings picker vs hero carousel) and **two tab families** (A6 vs A7) — the owner said the diamonds and the
   bevel are the mark of EVERY button «во всех кнопках будем делать такой узнаваевый стиль», which makes the arrows one component with size
   variants; whether settings tabs become book tongues too is his call (the hub is to be redrawn «in the hero screen's button language»).
2. **The game names components by their first screen** (`Settings*` types, `settings-*` tokens) — the hero screen (plan 59 step 3) is the
   moment to give the shared ones agnostic names, before a second screen copies them.[/AI]

## 9. Game-specific notes

- Game UI reuses by the same two means as the web: a style asset separate from the widget (Common UI) and a reusable widget with exposed
  per-instance variables (UMG templates) [S9]; Riot's League client builds new modals from a frontend UI kit so «the aesthetics of the modal
  are in line with the client environment» [S11]. No large studio publishes its internal game UI style guide; the searches found only those
  public lines and commercial kits (§11 «Not found»).
- Godot gives both means natively: theme type variations (look) and instanced scenes / custom Control classes (structure, behaviour);
  `manuals/godot/SUMMARY.md` 6б already requires variations over per-control overrides.
- [AI] A game adds two entry fields the web sources lack: the **finger and text norm** in the mock-up frame (manual §9.5: target ≥ 114 px,
  text ≥ 38 px) and the **theme coverage** (each component must read in all six colour themes — our `popd-*` row is exactly that check for
  the popup).[/AI]

## 10. Forks for the owner (one combined interview, scenario form)

[AI] Agent's proposals; each is a fork for the owner, not a decision.[/AI]
- **F1 — where the sheet lives:** a separate KUIPS sheet `design/flow-map-components.html` (recommended — his «own sheet per design
  question» rule) · a row block on the accepted sheet · inside the design-scheme sheet.
- **F2 — tokens:** keep flat per-screen tokens · add a «system» tier the themes rewrite and components reference (Material) · and/or move to
  the W3C DTCG syntax.
- **F3 — names:** rename the shared `Settings*` / `settings-*` component names to agnostic ones now (plan 59 step 3) · later · never.
- **F4 — one arrow, one tab:** unify A4 into one arrow component with sizes · keep two; settings tabs → book tongues · keep two tab kinds.
- **F5 — snowflake rule:** a part used on one screen stays in its frame until a second screen needs it (Frost) · everything goes on the
  sheet at once.

## 11. Not found / not verified

- m3.material.io pages need JavaScript; Material 3 is taken from Google's own Material Web docs (`material3-web-components`), which link to
  and mirror the M3 site.
- No public, studio-authored game UI style guide or component library (Riot, Ubisoft, Blizzard searched): only the Riot line [S11], GDC
  Vault abstracts behind login, and commercial UI kits.
- Licences: every source is recorded «not verified» except GOV.UK («Open Government Licence v3.0», found in the page footer); all are read
  locally only.
- Storybook's and Figma's pages were captured with some navigation noise (inline SVG icons, «JavaScript» banners) — the text is intact.

## Sources (downloaded 2026-10-21 into `manuals/ui_components/raw/<slug>/`)

- [S1] `brad-frost-atomic-design` — Brad Frost, *Atomic Design*, ch. 2, 3, 5 — https://atomicdesign.bradfrost.com/chapter-2/ ·
  https://atomicdesign.bradfrost.com/chapter-3/ · https://atomicdesign.bradfrost.com/chapter-5/
- [S2] `bradfrost-governance` — Brad Frost, «A Design System Governance Process» — https://bradfrost.com/blog/post/a-design-system-governance-process/
- [S3] `nngroup-design-systems` — NN/g, «Design Systems 101» — https://www.nngroup.com/articles/design-systems-101/
- [S4] `govuk-design-system` — GOV.UK Design System: Button · Propose · Develop · Contribution criteria — https://design-system.service.gov.uk/components/button/ ·
  https://design-system.service.gov.uk/community/propose-a-component-or-pattern/ · https://design-system.service.gov.uk/community/develop-a-component-or-pattern/ ·
  https://design-system.service.gov.uk/community/contribution-criteria/
- [S5] `figma-components` — Figma Help: Guide to components · Create and use variants · Component properties · Publish a library —
  https://help.figma.com/hc/en-us/articles/360038662654 · …/360056440594 · …/5579474826519 · …/360025508373
- [S6] `storybook-docs` — Storybook: Why Storybook · Writing stories · Args · Autodocs — https://storybook.js.org/docs/get-started/why-storybook ·
  https://storybook.js.org/docs/writing-stories · https://storybook.js.org/docs/writing-stories/args · https://storybook.js.org/docs/writing-docs/autodocs
- [S7] `material3-web-components` — Material Web (Google's M3 components): Buttons · Theming · Color —
  https://raw.githubusercontent.com/material-components/material-web/main/docs/components/button.md · …/docs/theming/README.md · …/docs/theming/color.md
- [S8] local, not re-downloaded (DRY): Godot docs «Theme type variations», «Nodes and scene instances» —
  `manuals/godot/raw/godotengine__godot-docs/repo/tutorials/ui/gui_theme_type_variations.rst`, `…/tutorials/scripting/nodes_and_scene_instances.rst`;
  Unreal Common UI overview — `manuals/gui_ui_ux/raw/unreal-ui/`
- [S9] `unreal-widget-templates` — Epic: Creating UMG widget templates · Widget Blueprints in UMG · `UCommonButtonStyle` API —
  https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-umg-widget-templates-in-unreal-engine ·
  https://dev.epicgames.com/documentation/en-us/unreal-engine/widget-blueprints-in-umg-for-unreal-engine ·
  https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/CommonUI/UCommonButtonStyle
- [S10] our own: `design/mockups.html`, `design/flow-map*/flow-map.json`, `design/flow-map/specs/hcv-a-random.selectors.json`, `game/Ui/*.cs`,
  `game/modules/base.ui/theme/tokens.json`, `ARCHITECTURE_MANUAL.md` §9.2, §9.5
- [S11] `riot-league-client-ui-kit` — Riot Games, «Technology interns 2020» — https://www.riotgames.com/en/news/technology-interns-2020-league-legends-tft-valorant
