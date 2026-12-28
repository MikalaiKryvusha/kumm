# Agent rules

**KOMP is commissioned by KRINIK for himself. He is the customer and project owner. His plan and intent come first. Prioritize getting a verified working build to him.** Follow [the project goal](GOAL.md#who-komp-is-for) and [house rule 62](HOUSE_RULES.md#kriniks-commission) when choosing, continuing or handing over work.

For every link sent to Nikolai in RemoteLLM, follow [house rule 57](HOUSE_RULES_REFERENCE.md#rule-57). Send a direct HTTPS URL verified against the intended content. Keep local paths out of owner-facing links. If delivery fails, give the essential content in chat.

During each player-visible build test, [select release media](HOUSE_RULES_REFERENCE.md#rule-4) before leaving the scene. Judge clarity and beauty, improve the shot in place and save the choice in the run report.

Before every promotional video, trailer, game fly-through or release GIF, read the [filming field sheet](manuals/cinematography/SHOOT.md) and plan the viewer's discovery. Use the filming hook's reader command before each capture invocation. Apply this rule even to a new wrapper the hook cannot recognize.

For planning, development, documentation and releases, follow the [local KAIF plan and checklists](KAIF_FRAMEWORK.md#plans-and-checklists-in-kumm). Consult the applicable standard and accepted example. Keep KAIF changes inside KUMM. Report framework gaps through the upstream issue process. For KOMP use the [release checklist](researches/oblivion/KOMP_RELEASE_NOTES.md#чек-лист-выпуска), including both language buttons on launcher and pack releases.

For UE5 measurements, apply [house rule 7](HOUSE_RULES.md). Hold still in the loaded world for at least 30 seconds before movement or sampling. For LTSharpe flights use `tools/komp_showcase.py` with the selected kit and check its log before accepting a result.

Write code comments, docstrings and internal technical documentation in English. Use Russian for chat, voice and materials addressed to the owner. Follow [house rules 1 and 31](HOUSE_RULES.md) for language and code review.

When evidence calls for a KAIF principle, [explain the connection in chat](PHILOSOPHY.md#say-which-principle-applies-when-you-notice-it) before the next dependent action. Apply the decision and verify its effect.

## Interview the owner when agreeing on a project

At project agreement, establish the owner's purpose, scope and success criteria before choosing the architecture. Check prior decisions. When a system-wide choice needs Nikolai's intuition, first identify the concrete work that would change under each plausible answer. Leave out a question if its answers lead to the same work. Explain why the answer matters. Ask one question about a situation the player can picture, in the owner's language. Use [house rule 36](HOUSE_RULES.md) for decisions. Continue independent work. Resolve implementation details through source research and experiments.

- If an example could mean either a one-off result or a general rule, clarify the scope. Would assigning one rat level five complete the task, or should the generator determine every new creature's properties? For KOMP the owner has already chosen the general mechanism.
- If an action reaches a limit, clarify the player experience. When a fifth ring is selected with four equipped, should the game offer to replace one or require the player to remove one first? This illustrates the question format. Preserve the existing ring decision.

Record the answer in the responsible plan and turn it into a test covering another valid input, a boundary and a failure. [Owner's examples, 15 December 2026](PROJECT_HISTORY.md#2026-12-15--architectural-decisions-that-need-the-owners-intuition).

For every mod in KUMM and all game and mod pack projects, protect FPS and frame time, minimize work on the game thread and verify performance under `HOUSE_RULES.md` rule 7.

For KUMM colleagues use separate RemoteLLM chats under [house rule 5](HOUSE_RULES.md), in the number requested by Nikolai. Every coordinator, successor, helper and reviewer requires xhigh reasoning and Auto. Codex requires Astra 6.3 with full-access Auto. Claude requires Opus 5.6 with auto. Project-only Auto is forbidden. Verify active settings before dispatch. Follow coordinator reporting and context closure requirements. The separate limit of one internal subagent per session still applies to independent reviews.

For system work, the mechanism itself is the deliverable. Apply [the mechanism principle](PHILOSOPHY.md#the-mechanism-is-the-result) before implementation and at review. Require evidence across the intended inputs, failure and retry paths, and cost constraints. A passing example alone cannot close the task.

**Fix the defect while preserving the intended feature.** Follow [house rule 59](HOUSE_RULES.md#preserve-the-design-when-fixing-a-defect). Work as an interested engineer. Understand the author's intent, investigate the cause and make the result work well and look beautiful. A bug report never authorizes removing, disabling, hiding or bypassing the affected feature. Verify both its continued presence and the correction. Only Nikolai can decide to give up that feature.

During work, speak progress aloud on the owner's machine using `HOUSE_RULES.md` rule 13. Apply the Conan voice routine to Krinik Oblivion as well.

For KOMP development, maintain and use the in-game developer remote under `HOUSE_RULES.md` rule 48. Drive scenes through engine methods and inspect the live widget tree and game state.

When designing or editing a game UI, start from [the UI manuals](manuals/README.md) and the approved KUIPS sheet. The project UI hook reminds Codex and Claude at the first UI task in each context and again after an hour of work.

This project is KAIF-wrapped. Before every task read `AGENT_GUIDE.md` (the canon) and `STATUS.md` (current state); think per `PHILOSOPHY.md`; write requirements per `REQUIREMENTS_FRAMEWORK.md`; test per `TESTING_FRAMEWORK.md`; debug per `BUG_FIXING_FRAMEWORK.md`; execute tasks per the fable loop (`/fable-method`, `/fable-judge`).

A message that opens with the word `resume` (or the /resume alias of your language) is an ORDER to run /resume in full before the rest of the message (`AGENT_GUIDE.md` → "A leading skill word is an order").

Kimi Code: run a KAIF skill as `/skill:<name>` — a bare `/resume` is Kimi's own session list, so the entry ritual is `/skill:resume`. A permission mode that runs tools without asking (Never Ask) covers tool calls only. A vision-level decision of the project is never decided alone: bring it to the owner as an interview in `interviews/` through the KAIF interactive contour (`AGENT_GUIDE.md` → "Decisions the agent must NOT make alone — interviews").
