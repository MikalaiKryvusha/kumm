# The private pages of the phone come back by one command, 27 December 2026

> **Created:** 2026-12-27 · coordinator 20 · **Parent:** [house rule 57](../../HOUSE_RULES.md)

## Work

`tools/private_pages.mjs` against the line of the handover «To keep alive: the private pages». Does every page answer over the way Nikolai's phone takes, and does the command bring back the ones that do not.

## Contour

The real servers of this machine behind Tailscale Serve, thirteen of them, eleven with a door of their own, the files of decisions in `interviews/decisions`.

## Runs

- 2026-12-27 13:29 +03:00: `node tools/private_pages.mjs`, it changes nothing
- 2026-12-27 13:30 +03:00: `node tools/private_pages.mjs start`
- 2026-12-27 13:32 +03:00: `node tools/private_pages.mjs` once more

## Checks

Hygiene: none, there is no unit test, the table of the tool is the only thing to keep.

Functional run: every address opened over HTTPS, status and title read, the processes asked for their parent and window.

| Case | Status | Seen |
|---|---|---|
| Red on a real fault | pass | five silent: 50985, 50986, 50987, 50989 and the gallery 50974, 502 each, exit 1 |
| The start | pass | those five were started, the eight that stood were left alone, exit 0 |
| The answers of Nikolai | pass | every file of decisions equals its copy of before byte for byte |
| Nothing on his screen | pass | window 0 for each new process, its parent is WmiPrvSE and no chat |
| After a reboot | not run | all thirteen would be started, the order stands in the table |

## Found

- The five servers had been children of the chat that opened them. When they ended is not known.

## Traces

`.work/coord20/decisions_before`, the output stands in the chat of coordinator 20.

## Verdict

pass, without the case of a reboot.
