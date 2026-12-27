# KAIF improvement request: the handover of a team role is one line, the constant part lives in the guide

kaif-fp: team-deployment + end-chat-soft :: role-handover-letter-repeats-canon :: v2.11
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/247
**Autocapture:** KAIF 2.11 · KUMM · programming · Russian · English skills and Russian contour · origin · Claude Code on Windows · Node 24.15.0 · 27 December 2026
**Dedup attestation:** Local `rg 'kaif-fp:' bugs/KAIF` for handover, handoff, succession and coordinator found 02 (the word handover), 38 (worktree debt), 40 (a stop without a handover) and 47 (the files of a helper), none about the letter itself. `gh issue list --repo MikalaiKryvusha/KAIF --state all` for "handover successor" returned 59, for "coordinator" 246, both about something else.

## Gap

`/team-deployment` names a Manager and a board and says that the handover between sessions stays in STATUS.md. It gives no procedure for the change of the Manager when his window is full. `/end-chat-soft` writes the state for a stranger, yet nothing says that the opening prompt of the successor must add nothing to it. So every outgoing coordinator writes a letter: the words of the day, the chat ids, the tricks of the tools, the order of the works. The letter grows with every shift, repeats the canon and drifts from it, and what stands only in the letter dies with the next window.

## Field evidence

On 27 December 2026 KUMM took on its coordinator number 27. The letter had about fifty lines. The owner saw it and asked whether such a letter would be written every time or would at last become a part of AGENT_GUIDE. Checked against the canon: of about twenty instructions in it nearly all stood in a house rule, an experience entry or the top of STATUS.md already. One id in it was wrong, the session id instead of the chat id, and the first message of the successor failed on it.

## Proposed change (smallest that closes the gap)

1. `/team-deployment` generates one section of the guide, "The coordinator's shift": how the role is taken, held and given away, as numbered steps. Its first paragraph states the three homes: the constant in this section, the changing in the top section of STATUS.md, a word of the owner in the rule it changes.
2. The closing skills say for a session that holds a role: a handover that seems to need a letter has found a hole in one of the three homes, fill the hole and send the line.
3. Where the project has a tool that opens chats, the tool writes the line itself and refuses a prompt file for that role.

## Expected effect and its check

Open a successor with the one line on a project that has a running team. It has to name the installed state, the first work and the active seats out of STATUS.md without a further question. Give the opener a letter for that role: it refuses and names the right command.

## Local remediation

KUMM AGENT_GUIDE.md, "The coordinator's shift", TEAM_CONSTITUTION.md section 9 points to it, `tools/open_chat.mjs shift <number> "<title>"` writes the line and refuses a letter, `e2e-remote.mjs` holds both cases, commit 093b50f7. The first real successor by the line is still to come. Reconcile at the next framework update.
