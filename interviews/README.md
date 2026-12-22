# `interviews/` — owner-level decisions

Interviews the agent holds with the human to close decisions that are **not** the agent's to make
on its own: UI/UX, serious technical forks, brand/vision/priorities. Closed A/B/C/D questions with
the recommendation first; the human answers **right in the document**. One `interview_NNN_<topic>.md` each.

The owner answers on the interactive page. The contour records the answers in the interview.
Before opening the page, apply the [decision card test](../.kaif/INTERACTIVE_CONTOUR_SPEC.md#what-a-decision-card-must-explain).
Each card must explain the choice, the current experience and the consequences of each option in plain language.

Unanswered questions of a parked project go to `history/`. The queue does not read that folder. Return one only when its project resumes.

**For the AI agent:** open an interview only for real owner-level forks (the `/interview` skill).
Options are **A/B/C/D**: **A** is always distilled through `PHILOSOPHY.md` (simpler/more effective) and marked
**"(Recommended)"**; **D** is always "the owner's own option". Do the preparation first, keep it to 1–5 questions,
then pause — let the owner answer. Anything cheap to roll back, decide yourself.
