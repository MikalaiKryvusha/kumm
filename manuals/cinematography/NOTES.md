# Game footage for release notes

[Field sheet](SHOOT.md) · [KOMP release notes](../../researches/oblivion/KOMP_RELEASE_NOTES.md) · [Object photography](../../researches/oblivion/KOMP_PRODUCT_PHOTOGRAPHY_ru.md) · [Game evidence](../../testcases/reports/2026-12-26_komp050_coordinator12.md)

## Start with the player's experience

Write a short sentence a newcomer could say after watching. For example, “Someone has set out a book and a chair in the snow.” It gives the director a way to choose the framing. A count of added references cannot do that work. [Derek Lieu on selecting game capture](https://www.derek-lieu.com/blog/2020/4/13/how-to-select-good-game-capture) describes reviewing promising moments and identifying missing coverage. [His advice on staging action for distant viewers](https://www.derek-lieu.com/blog/2019/11/25/capture-for-the-backseats) translates to a practical test here. Shrink the film to the width of the actual phone page, remove the explanation and see if the change still reads.

For a feature comparison, answer the question with the fewest shots that preserve the evidence. A single synchronized side view showed the difference in the two sprints. All eight diagnostic pairs belong in the test report. For a place, the surroundings can explain why a particular object matters. Follow the [local marketing research](../../../OblivionRemastered/researches/82_marketing_copy_recon.md) and check that every claim in the caption is visible or supported by a separate functional test. A picture of a chair does not prove that the player can use it.

## Direct the viewer's attention

[StudioBinder on directing camera movement](https://www.studiobinder.com/videos/directing-camera-movement/) asks directors to decide where the viewer should look. [Learn About Film on movement](https://learnaboutfilm.com/film-language/picture/movement/) distinguishes motion in the frame from motion of the camera. Pick the one that conveys the idea. Rehearse a stationary version first. Compare these options on the same scene.

| Intent | Camera experiment | Reject the take when |
|---|---|---|
| Reveal a newly furnished entrance | Slide sideways past one post until the doorway and objects separate. Keep a recognizable landmark. | The post hides the change at the end or the empty wall attracts more attention. |
| Show a small carved detail | Start close enough to recognize the statue. Move on a short arc until the bird separates from the robe. Check focus at both ends. | The same silhouette remains throughout or the head or base leaves the frame by accident. |
| Make a place feel inhabited | Follow the pool of candlelight toward the book. Hold briefly once the spine, vase and chair read together. | The flame clips, the page loses its texture or the move stops before the subject settles. |
| Compare an animation | Lock the relationship between the camera and hero, match gait phase and show full strides against a clean background. | A speed change, weapon swap, crop or different terrain could explain the difference. |

Use apparent size and perspective together. A wider lens close to a post exaggerates its movement relative to the background. Moving back and narrowing the field can simplify the background. Keep the same framing on the subject in both experiments and choose by eye. A digital enlargement of the edge of a wide shot loses source detail. Move the camera and render again.

## Make the cut carry meaning

[Adobe on continuity editing](https://www.adobe.com/creativecloud/video/hub/ideas/what-is-continuity-editing-in-film.html) and the [Academy editing activity guide](https://www.oscars.org/sites/oscars/files/complet_film_editing_activities_guide.pdf) cover screen geography, direction and the relationship between shots. Mark the viewer's likely point of attention on the outgoing frame. Compare with the first frame of the incoming shot. Try cutting on a movement, a shape or a shift in light. If the two cuts feel like a jump on the same axis, change scale, angle or action. A dissolve can mark the passage of time. It cannot repair an unclear composition.

For a short loop, budget the entire piece before shooting. Give each shot just enough time to make one observation. Keep extra frames at both ends for editing. A slow camera can travel a shorter distance in a shorter shot. Check the last-to-first cut as carefully as the internal cuts. For a comparison, keep the same cause and effect visible on both sides. A stand-alone review can offer a pause control and a higher quality video. Keep the release GIF readable on its own.

## Acceptance record

Record what the owner saw and which version the verdict applies to. A good still, a good take, a useful comparison and permission to publish are separate decisions. The following judgments concern this shoot.

- [OWNER] 26 December 2026 20:33–20:37 Minsk. One sprint GIF was enough. The first street views missed the chair and statue. See [the release plan](../../../OblivionRemastered/plans/186_EPIC_komp050_release.md#accepted-when).
- [OWNER] 21:19 Minsk · «Вот теперь дом в бруме сняли красиво». Applies to the stills of the entrance, Kynareth and the reading corner.
- [OWNER] 21:21 Minsk. The requested sequence was an overall view, statue, then chair and table. At 21:30 he reduced the porch edit to five seconds.
- [OWNER] 21:32 Minsk · «Только пролет к столику более-менее.» The first two moves failed the owner's creative review. Keep the five-second assembly as a rejected study. Rework the camera paths before offering another cut.
- [OWNER] 27 December 2026 10:51–10:59 Minsk, on the film of 0.4.0 · «игроков мало интересуют технические вещи, их интересует ВАУ эффект» · «Стоит показывать крупно и эпично». Viewers wrote that it looked like the vanilla game. Show what the pack adds before the eye, aim for a wow effect, leave the technical points out, cut twice as fast and on the bar of the music. Show it large and epic, no single small mod such as the chameleon. The captions keep his big themes, and every theme gets a picture that proves it. His example: four mages flood the Arena with flashes at night while the caption tells of the endless fights and quests. See [plan 188](../../../OblivionRemastered/plans/188_film_4_wow.md).
- [OWNER] 27 December 2026 11:03 Minsk, on film 4 · «Давай со мной не будем согласовывать, давай на твоё усмотрение». No more approvals with him, the film is left to the judgment of the agent. Study Blizzard's cinematics and the best directors, writers, stagers and producers. The lessons, our decisions and what the stand can stage are in [EPIC.md](EPIC.md).
- [OWNER] 27 December 2026 14:16 Minsk, on roads.webp in the published notes of 0.5.0 · «Это должна быть реклама указателя на город с названием города на табличке. А у таверны справа - есть красивое крыльцо и вывеска, но ты решил снять заднюю каменную стену таверны». The thing the caption promises is the subject and shows its face: a sign that can be read, an inn with its porch and its board. Walk around it first. The board of a county gate hangs on one side alone, and the gate of Bruma was taken from behind.

## When a client starts filming

The project registers `tools/hooks/film-manual.mjs` for both clients. On a filming request read the injected field sheet and plan the shot. Before a recognized capture, run the exact reader command shown by the hook in the KUMM root. One reading covers one capture command, including an explicit batch of related takes. No time-based exemption. For an unfamiliar tool or opaque wrapper, read the field sheet manually before filming and add a real example to the detection tests. A successful read establishes that the text was delivered. It cannot judge taste.
- 27 December 2026 18:36 · EPIC.md, «The lines on the picture»: his word of 18:28, a line has two floors, the legend above and what the pack brings below.
- 27 December 2026 18:40 · EPIC.md, «The long views, his measure»: the first film of Nikolai in numbers, the drift of the picture as the measure of a fast camera, his accepted views stand in plan 95 and come before new ones, what the shore of Weye shows at five hours. `motion.py` lays twelve frames and twelve neighbours of a take and names jerks.
- 27 December 2026 18:52 · EPIC.md, traps: the path of film 3 at the stone of the Tower goes through grass now.
- 27 December 2026 19:21 · EPIC.md, «Why this level»: his love of the game is the measure of the film, three questions before anything is shown to him.
- 27 December 2026 20:01 · EPIC.md, «What the stand can stage»: the hero strikes, two people fight and one falls, a storm gets its hours, a fire is laid on a wall. Written and tested without the game, the first run decides.
- 27 December 2026 20:10 · SHOOT.md, section 3: the owner is shown the finished film, frames and sounds are chosen by the director and the camera.
