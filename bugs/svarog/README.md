# `bugs/svarog/` — Svarog's Dream bugs and improvements

Svarog's bugs and ideas live in their own subfolders: `bugs/svarog/` and `ideas/svarog/` (`[OWNER]` 2026-12-05 13:09, chat). One document per
defect, by the bug canon (`BUG_FIXING_FRAMEWORK.md`); the older Svarog bugs and ideas were moved here and to `ideas/svarog/` on 2026-12-05 (the owner 13:59).

The owner's batch of 2026-11-30: the summary ticket `сводный_тикет_по_багам_и_импрувментам_от_30_ноября_2026.md` (verbatim) and 46 screenshots — `frames_2026-11-30/s01…s46.webp`, the owner's file
names verbatim in `frames_2026-11-30/index.tsv`. Filed 2026-12-05 as bugs 119–164.

## Quick wins (a fix of minutes: a dictionary rule or one line of code, then deploy)

- **119** — quest descriptions shown in English (yes — two dictionary lines; the class sweep is separate)
- **120** — the Dragon Ring property «Фортуна» shown in English (yes — one dictionary line)
- **121** — the delete-save confirmation «Delete saveFile-0?» in English (yes — one dictionary rule)
- **122** — the god-relation change shows «Morana -1» in English (yes — eight dictionary rules)
- **123** — gold spent or earned floats as «-2000 G» (yes — two dictionary rules)
- **124** — the tutorial «Сумка и вещи» reads «удерживать клавишу клавиша Shift» (yes — one dictionary key)
- **125** — units glued to numbers: «38мин», «1,5с» (yes — dictionary rules)
- **126** — the abbreviation «ч.» where the full word fits (yes for the loading tip; the three sailing lines need plural forms)
- **148** — new game: curse buttons are shorter than their text (yes — width from the text)
- **151** — the new hero's biography has uneven left indents (yes — two spaces in one line of code)
- **152** — the gold rule shows through the inventory «?» buttons (yes — an opaque disc or a shorter rule)
- **154** — a five-digit price is glued to «Цена» (yes — a minimum gap)

Partly quick (one sub-fix is quick, the rest is design):

- **138** — the Order/Chaos choice dialog: the title runs above the box (partly — the decimal comma is one rule)
- **142** — the trophy buyer's trade window is ugly and cramped (partly — the «з» after the gold is one rule)

## All tickets

| # | Kind | Sev | Quick | Title | Screens / items |
|---|---|---|---|---|---|
| [119](119_svarog_quest_descriptions_english.md) | bug | S3 | yes | quest descriptions shown in English | s06, s12, s16 |
| [120](120_svarog_ring_affix_english.md) | bug | S3 | yes | the Dragon Ring property «Фортуна» shown in English | s07 |
| [121](121_svarog_delete_save_dialog_english.md) | bug | S3 | yes | the delete-save confirmation «Delete saveFile-0?» in English | s17 |
| [122](122_svarog_god_relation_float_english.md) | bug | S3 | yes | the god-relation change shows «Morana -1» in English | s18 |
| [123](123_svarog_gold_float_g_unit.md) | bug | S3 | yes | gold spent or earned floats as «-2000 G» | s21 |
| [124](124_svarog_bag_tip_doubled_word.md) | bug | S3 | yes | the tutorial «Сумка и вещи» reads «удерживать клавишу клавиша Shift» | s42 |
| [125](125_svarog_units_glued_to_numbers.md) | bug | S3 | yes | units glued to numbers: «38мин», «1,5с» | s05, s28 |
| [126](126_svarog_hour_abbreviation_in_texts.md) | bug | S3 | yes | the abbreviation «ч.» where the full word fits | s20 |
| [127](127_svarog_gold_floats_overlap_not_summed.md) | improvement | S3 | no | several gold amounts overlap instead of one summed message | s40 |
| [128](128_svarog_world_news_window_off_centre.md) | bug | S3 | no | the World News window is off-centre and runs under the hotbar | s01 |
| [129](129_svarog_dialogue_windows_unified_look.md) | improvement | S3 | no | trader and tavern-keeper dialogues look different and overlap | s02, s46, s39 |
| [130](130_svarog_slot_hint_cut_by_screen_edge.md) | bug | S3 | no | the equipment slot hint is cut by the screen edge | s03 |
| [131](131_svarog_units_take_number_colour.md) | improvement | S3 | no | a unit after a coloured number stays white | s04 |
| [132](132_svarog_philosopher_notes_header_detached.md) | bug | S3 | no | the «Заметки Философа» header floats away from its box | s08 |
| [133](133_svarog_world_icons_sink_into_geometry.md) | bug | S3 | no | item and plant icons in the world sink into trees and walls | s09, s10 |
| [134](134_svarog_hover_popups_stuck_after_focus_loss.md) | bug | S2 | no | hover popups stay on screen after alt-tab or the hub | s11 |
| [135](135_svarog_hub_quests_tab_broken.md) | bug | S2 | no | the hub's Quests tab sometimes shows empty rows | s12 |
| [136](136_svarog_minimap_zoom_buttons_tiny.md) | improvement | S3 | no | the minimap «+» and «−» buttons are tiny | s13 |
| [137](137_svarog_compass_question_mark_and_arrow.md) | improvement | S3 | no | the compass «?» and the quest arrow are oversized and cover the letters | s14, s44 |
| [138](138_svarog_order_chaos_dialog_title_overflow.md) | bug | S3 | partly | the Order/Chaos choice dialog: the title runs above the box | s15 |
| [139](139_svarog_skill_and_attribute_up_plates.md) | improvement | S3 | no | skill-up and attribute-up plates: cramped, different, over the minimap | s19, s32, s37 |
| [140](140_svarog_unexplained_icon_popup_without_text.md) | bug | S3 | no | a popup with a picture and two stripes but no text | s22 |
| [141](141_svarog_map_elements_drawn_outside_map.md) | bug | S3 | no | map markers are drawn outside the map, over the hub header | s23 |
| [142](142_svarog_trophy_buyer_trade_window_layout.md) | improvement | S3 | partly | the trophy buyer's trade window is ugly and cramped | s24 |
| [143](143_svarog_skill_card_growth_value_alignment.md) | bug | S3 | no | in the skill card the value of «Рост:» is out of the value column | s25 |
| [144](144_svarog_menu_settings_hint_under_menu_column.md) | bug | S3 | no | main-menu settings hints hide under the menu column | s26 |
| [145](145_svarog_tutorial_modals_layout_broken.md) | bug | S3 | no | tutorial windows: OK button, checkboxes and glyphs overlap the text | s27, s31, s42, s45 |
| [146](146_svarog_cast_bar_small.md) | improvement | S3 | no | the cast bar is small and easy to miss | s28 |
| [147](147_svarog_save_notice_plain_two_lines.md) | improvement | S3 | no | the save notice is plain and wraps into two lines | s29 |
| [148](148_svarog_difficulty_curse_plates_shorter_than_text.md) | bug | S3 | yes | new game: curse buttons are shorter than their text | s30 |
| [149](149_svarog_attribute_progress_percent_low.md) | bug | S3 | no | the attribute progress percent sits low on the bar | s33 |
| [150](150_svarog_quests_page_titles_and_card_buttons.md) | bug | S3 | no | Quests page: column titles off their plates, card buttons on the border | s34, s35 |
| [151](151_svarog_hero_biography_uneven_indent.md) | bug | S3 | yes | the new hero's biography has uneven left indents | s36 |
| [152](152_svarog_inventory_gold_line_under_question_buttons.md) | bug | S3 | yes | the gold rule shows through the inventory «?» buttons | s38 |
| [153](153_svarog_dialogue_camera_hides_hero.md) | improvement | S3 | no | in a dialogue the box hides the hero and the speaker | s39 |
| [154](154_svarog_price_glued_to_label.md) | bug | S3 | yes | a five-digit price is glued to «Цена» | s41 |
| [155](155_svarog_act_plate_low_and_broken_wrap.md) | bug | S3 | no | the act plate wraps mid-word and sits over the hotbar | s43 |
| [156](156_svarog_modal_windows_do_not_pause_world.md) | improvement | S3 | no | modal windows do not pause the world | T1, T7 |
| [157](157_svarog_quickslot_toggles_equipped_item.md) | improvement | S3 | no | a quick slot with an equipped item should unequip it | T2 |
| [158](158_svarog_speech_bubble_stops_facing_camera_on_fade.md) | bug | S3 | no | a speech bubble stops turning to the camera while it fades | T3 |
| [159](159_svarog_dialogue_answers_delay_and_empty_card.md) | improvement | S3 | no | dialogue: answers come late, the card blinks empty | T4 |
| [160](160_svarog_cursor_no_interact_over_some_plant_icons.md) | bug | S3 | no | the cursor does not change over some plant icons (carrot) | T5 |
| [161](161_svarog_wisp_camera_under_terrain_top_down.md) | bug | S2 | no | as the wisp soul a top-down camera falls under the terrain | T6 |
| [162](162_svarog_map_pan_with_middle_and_right_mouse.md) | improvement | S3 | no | the map pans with the left button only | T8 |
| [163](163_svarog_cursor_changes_over_world_while_modal_open.md) | bug | S3 | no | with a dialogue or a letter open the cursor still reacts to the world | T9 |
| [164](164_svarog_hud_hidden_when_weapon_sheathed.md) | improvement | S3 | no | the HUD hides when the weapon is put away | T10 |
