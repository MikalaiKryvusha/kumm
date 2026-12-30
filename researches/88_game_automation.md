# Game automation · workflow review

> **Created:** 30 December 2026 Minsk · **Parent:** [Goal](../GOAL.md#who-komp-is-for) · **Status:** Initial measurements · **Outbound:** [Owner record](../PROJECT_HISTORY.md#30-december-2026--game-automation-by-response)

## Requirement

[OWNER] 30 December 2026 15:22 Minsk · «Учись строить пути-скрипты, завязанные на методы и DOM модели UI игры, привязывай автоматику к ответам игры под копотом»

[OWNER] 15:23 Minsk · «Развивай тестовые инструменты и фреймворки. Документируй знания, пути, приемы.»

The [master plan](../MASTER_PLAN.md#what-matters-now) prioritizes a working KOMP installation. Test effort is justified by an observable player result and reusable coverage. This review covers the workflow across sessions, the game remote, vision, test data and launchers. The owner has already chosen the interaction model, two logic stands and separate performance runs. No change to release authorization or the mod list.

## Evidence from the owner and industry

- The owner's [Selenium base component](https://github.com/MikalaiKryvusha/stepik-selenium-page-object/blob/HEAD/pages/base_page.py) and [product page](https://github.com/MikalaiKryvusha/stepik-selenium-page-object/blob/HEAD/pages/product_page.py) separate finding a control, acting on it and comparing the resulting name or price. Use the same structure for widget trees, button methods and observed item balances. Blob identifiers e88ba7bc, 6b17d363. In [Selenium's page object guidance](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/) a component hides selectors behind domain methods. Keep the player outcome in the test.
- In the owner's [SimpleMMO scenarios](https://github.com/MikalaiKryvusha/SMMO_automation/blob/HEAD/main.py) (bd4f4e74) the next recognized event selects a route. Use this branch selection on engine replies. [Explicit waits](https://www.selenium.dev/documentation/webdriver/waits/) end when the required condition arrives. Avoid fixed sleeps for ready controls and avoid retrying a state-changing action. Preserve loading, safety and measurement holds. A pending observation may be checked again within a deadline only while the same session and screen remain valid.
- [OpenCV template matching](https://docs.opencv.org/4.x/d4/dc6/tutorial_py_template_matching.html) produces a score map for a template. Measure a limited search region against the same whole frame. Keep independent frames for validation. A high score alone does not distinguish an identical neighbor or a transitional popup. Use multiple primitives, relative locations and a refusal on ambiguity. Pixel matches cannot establish quest state.

## Audit of the current path

Six archived KOMP runs under the same operator protocol. Times in seconds, summed without rounding the individual operations. From the active marker through the last ordinary reply. Request file time to reply file time includes dispatch, transport and file work. Gap includes the initial delay after the active marker. Exclude terminal exit, startup and restoration. Inputs differ. The rows establish the location of elapsed time, not a speed ranking of builds.

| Run | Replies | Reply sum | Median | Gap sum | Largest gap before op |
|---|---:|---:|---:|---:|---:|
| d1743enroute45d | 60 | 65.31 | 0.999 | 506.77 | 106.81 / 13 |
| d1743ruroute45b | 60 | 58.11 | 0.827 | 457.13 | 99.14 / 56 |
| d19en46c | 43 | 49.33 | 1.042 | 246.22 | 36.56 / 39 |
| d19ru46a | 38 | 47.64 | 1.171 | 592.65 | 62.91 / 24 |
| d19ru46b | 50 | 60.42 | 1.017 | 458.26 | 77.45 / 6 |
| d19ru47a | 35 | 26.29 | 0.711 | 1152.75 | 279.55 / 3 |

1. **Repeated work.** [The D0 and D2 run](../testcases/reports/2026-12-30_coord47.md) issued separate aim, label, pose and trace observations. The prior private observe.lua already combined several reads but assumed the mounted base matched the native template. That is false for both D0 and D2. Preserve their distinct identifiers and room. Put the method and adversarial examples in versioned tools.
2. **False confidence.** The comparison passed 464 synthetic refusals but its fixture returned an empty inventory for every base. The actor reader failed on actual furniture. Match the six observed base multisets, reject wrong kinds and verify the working path before scoring a quest. [Record layouts](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md).
3. **Manual delays.** [KompScene](../testcases/tools/komp-scene/REMOTE.md) already has an acknowledged channel. One Lua read can see both HUD and collision in the same frame. Use a single bound client. Separate safety and timing holds from operator decisions. EXP-0898 covers timeouts mistaken for completion. Never infer absence of an object from a failed probe.
4. **Stand limits.** [The d15 trial](../testcases/reports/2026-12-29_logic_memory.md) measured 1.922 times the short observation rate, excluding startup. d19 has a different recipe, receipt and guard. A single recorded PID cannot stand for a second client. EXP-0911 and EXP-0913 document interference with the game. Pair independent logic only after verifying the current bindings.
5. **Communication and estimates.** The 31-hour figure extrapolated from dissimilar tasks and a short paired test. It is an initial budget, not an observed completion time. Report closed cases and remaining blockers. Revise timing after comparing equivalent routes including setup, cleanup and restore. Use the [prior accepted report](../testcases/reports/2026-12-30_coord46.md) for verified scope.

## Implications and decisions

Prioritize prompt and inventory routes that decide progression, then reuse their checked components on unrelated cases. Keep working examples, a short entry guide, a skill, an automated reminder and an enforced read with evidence. Replace the old default only after matched observations and refusal tests show equal coverage and better time. Failure raises an issue with a reproducible case. No open owner fork. A new player-visible compromise, a reduction in coverage or a publication would require a separate decision.
