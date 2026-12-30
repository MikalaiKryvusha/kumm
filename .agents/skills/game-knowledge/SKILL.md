---
name: game-knowledge
description: Use before game and mod work in KUMM, including a new wrapper, launcher, engine probe, installation, test or capture. Retrieve the relevant route and existing observations, then preserve new facts and evidence before handover. Applies to Oblivion, Conan and the other game dossiers. Russian triggers include «карта игры», «проверить мод», «запуск игры», «запиши маршрут».
---

# Read the route, then retain what changed

1. From KUMM run `node .kaif/hooks/work-area-knowledge.mjs list`. Use `read oblivion` for KOMP or `read games` for another game with that same command. Follow any continuation verbatim. Each agent needs its own read. Read again after the note changes or the client compacts. This applies even when the shell uses a variable or a new operation that the matcher cannot recognize.
2. Follow the route into the external map, internal map, notebook, mod notes and the tool's source. Find the exact action and symptom in EXPERIENCE.md and the last report. Name the previous result, its limits and what new observation will change the decision. Reuse an accepted result on matching inputs. Update the operation registry and tests when adding an entry point.
3. Group deterministic checks between visual decisions. Stop on the first unconfirmed action. Preserve the running guard, recovery and original evidence. Never delay a safe exit for paperwork.
4. For a discovery, run `node .kaif/hooks/work-area-knowledge.mjs found oblivion "exact short fact"` before editing the route. Add that fact and a new evidence reference to the route. Place details in the responsible game map or notebook, including the build, inputs, verified behavior, failed attempts and scope. Then run `node .kaif/hooks/work-area-knowledge.mjs record oblivion "exact evidence reference"`. Use the games area for other games.
5. For a known result run `node .kaif/hooks/work-area-knowledge.mjs repeat oblivion "existing report and why it applies"`. Never use repeat for a new finding. Run `node .kaif/hooks/work-area-knowledge.mjs pending --current` before handover. Preserve outstanding evidence in the handover on an owner stop. Only the operator writes shared findings. Helpers deliver the observed fact and source to the coordinator and confirm recording before closing.
