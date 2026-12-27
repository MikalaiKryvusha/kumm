# First-person bow and quiver shadows after switching view

**Status:** Reproduced on t12, 26 December 2026 13:02 Minsk owner report. **Fixing:** investigate this session, then follow [interview 069](../interviews/interview_069_komp_first_person_shadow.md) for the desired appearance. [Camera plan](../plans/87_camera_wheel.md).

[OWNER] «Ты снял кстати баг. В камере от первого лица есть тень лука и колчана, потом поменяешь вид на третее лицо и обратно на первое - тень пропадает»

Maintain the same equipment shadows in the same scene before and after a camera round trip. The dock frame in `.work/travel047/runs/west_0351/V9_plaque.webp` shows the initial shadow. It alone cannot establish what changed.

- [ ] Full RU t12. Fix weather, time, place, aim and equipment. Hold still for 30 s. Capture player view and actor shadow properties in first person, third person, first person again. Repeat and check stowed weapon, no weapon and next load.
- [ ] Identify the responsible component and compare controls before editing. Check adjacent views, cost and hands. Keep the report separate from the coach defect.

## Decided

[OWNER] 27 December 2026 15:16 Minsk, [interview 071](../interviews/interview_071_komp_next_steps.md), question 3, answer A: both shadows are hidden while the hero has none. The bow and the quiver no longer hang in the air. Row 13 of 0.5.1 in [plan 189](../../OblivionRemastered/plans/189_EPIC_next_versions.md). [AI] So the state after a load and after a change of view is the right one, and the way out of a journey that switches CastShadow on is the defect. [/AI]

## Initial control

The unpaid trip menu and the world after cancellation in cancel1 both had 8/8 shadows enabled, compared with 0/8 before the conversation. No gold changed hands. The stand had no visible terrain there, so compare the flags only. The next control is a conversation with a non-travel NPC in a loaded interior.

The [quay comparison](../testcases/reports/2026-12-26_komp050_shadows.md) reproduced the symptom after coach travel. The bow, quiver and six arrows changed CastShadow. They stayed equipped with the same component addresses. The player body remained hidden in first person. Nothing indicates an inventory loss.

Full RU t12, 1.512.105.0, sh1 at 13:11:52 Minsk. Position (84718, -67458, 374), looking at the Memorial Cave door at 13 game time. First-person samples p0, p2 and p4 had CastShadow=false on both main components. Third-person p1 and p3 had true. The same component addresses persisted. No first-person equipment shadow before or after either switch. This does not cover travel. [Report](../testcases/reports/2026-12-26_komp050_shadows.md).
