# Status: run-11

- **Gate mode:** proxy. The human decides stages 0 and 10; the
  orchestrator decides the rest by proxy.
- **Current stage:** 2 Audit.
- **Next action:** the Cartographer audits the idea cards.

## Drafter
Stages 6, 8 and 9 use **Gemini 4 Neon (XHigh)** through `~/.local/bin/agy`
(`--model "Gemini 4 Neon (XHigh)"`), at the human's request, in one resumed
conversation, per `dev_docs/external-drafter.md`. Gemini 4 Argon is no
longer offered as a standalone model in agy 1.5.24; on 2026-12-04 the human
chose Neon XHigh over the Claude `drafter` role and Orchestrator (Argon).
Conversation ID: not yet started.

> **Proxy mode:** this file names the premise once stage 3 decides it. The
> human doesn't open anything in this story's directory except `final.md`
> until they have read the story.

## Source
Seed issue #41 (https://github.com/bestdan/ai-scifi/issues/41), filed
2026-10-19 by the human and chosen from the backlog on 2026-12-04.

## Gate decisions
| Stage | Date | Decided by | Decision | Reasons | Runner-up |
|---|---|---|---|---|---|
| 1 Ideate | ~700k | ten lens-ideators |
| 0 Brief | 2026-12-04 | the human | Approved: novelette 7,500–15,000, proxy, F3, tone Weir-style hard-science problem-solving carried by funny competent characters, seed from #41 with a seed-adherence line, 3 cards per lens, default panels, Gemini drafts and polishes (Neon XHigh, after Argon proved unavailable) | The human chose the seed from the backlog, set the length and the drafter, and approved the brief | Long short story, 5,000–7,500 words (declined by the human) |

## Seed stock
- none yet

## Token use
| Stage | Tokens | Notes |
|---|---|---|

## Open questions
- none
