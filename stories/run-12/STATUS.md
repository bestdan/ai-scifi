# Status: run-12

- **Gate mode:** proxy. The human decides stages 0 and 10; the
  orchestrator decides the rest by proxy.
- **Current stage:** 1 Ideate: in progress
- **Next action:** collect the ten lens cards, commit, then stage 2 audit.
- **CPU priority:** the human asked (2026-12-29) that this run take lower
  CPU priority than dev work on lindev. The orchestrator's process runs at
  nice 10 with idle I/O class; local commands (lint, scripts, `agy`) run
  under `nice -n 10`. A resumed session starts a new process, so re-apply
  `renice -n 10` to it.

## Drafter
Stages 6, 8 and 9 use **Gemini 4 Neon (XHigh)** through `~/.local/bin/agy`
(`--model "Gemini 4 Neon (XHigh)"`), at the human's request, in one resumed
conversation, per `dev_docs/external-drafter.md`.
Conversation ID: not yet started.

> **Proxy mode:** this file names the premise once stage 3 decides it. The
> human doesn't open anything in this story's directory except `final.md`
> until they have read the story.

## Source
Seed issue #42 (https://github.com/bestdan/ai-scifi/issues/42), filed
2026-10-19 by the human and chosen from the backlog on 2026-12-29.

## Gate decisions
| Stage | Date | Decided by | Decision | Reasons | Runner-up |
|---|---|---|---|---|---|
| 0 Brief | 2026-12-29 | the human | Approved: novelette 7,500–15,000, proxy, F3, tone left to stage 3, seed from #42 with a seed-adherence line, 3 cards per lens, default panels, Gemini 4 Neon (XHigh) drafts and polishes; run-11 debrief lessons carried as notes (stage 4 world-premise check, stage 10 Terms in one or two groups) | The human chose the seed from the backlog, set the length and the drafter, left the tone to the lenses, and approved the brief | Claude `drafter` role (declined by the human) |

## Token use
| Stage | Tokens | Notes |
|---|---|---|

## Open questions
- None.
