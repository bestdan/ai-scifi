# Status: run-12

- **Gate mode:** proxy. The human decides stages 0 and 10; the
  orchestrator decides the rest by proxy.
- **Current stage:** 9 Polish
- **Next action:** comprehension gate on final.md (fresh first-reader and grader), then EPUB and ready.
- **CPU priority:** the human asked (2026-12-29) that this run take lower
  CPU priority than dev work on lindev. The orchestrator's process runs at
  nice 10 with idle I/O class; local commands (lint, scripts, `agy`) run
  under `nice -n 10`. A resumed session starts a new process, so re-apply
  `renice -n 10` to it.

## Drafter
Stages 6, 8 and 9 use **Gemini 4 Neon (XHigh)** through `~/.local/bin/agy`, at the human's request, in one resumed conversation, per `dev_docs/external-drafter.md`. agy 1.6.5 no longer recognises the name "Gemini 4 Neon (XHigh)"; it lists the same model as **"Gemini Neon (XHigh)"**, which is what is passed (`--model "Gemini Neon (XHigh)"`).
Conversation ID: `49affa1b-c897-4cdf-be10-9f8346bb4bc1`. Grants in place (`just lint`, `wc -w`, `write_file(stories/)`); inputs inlined in the prompt.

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
| 2 Audit | 2026-12-29 | orchestrator (proxy) | Shortlisted four distinct cores: A the keyed pledge (banks/Surety × egan/Installments, 37); B the endowing wrong (chiang/Holdings × tchaikovsky/Nothing Worth Stealing, 36); C kept disagreement (le-guin/Counterbeat × egan/Uncommon Prior, 33); D vinge/Deadware (32) | Top-5 rank 4 (banks/Surety) reuses A's card, so it is skipped; Deadware is the next distinct core and one of the cards where abundance causes the scarcity. A and B are the audit's strongest seed fits (abundance is the cause) | rajaniemi/The Last Drive × watts/Native Speakers (35): both cards leave seed line (a) as backdrop, which the stage 3 proxy rule would reject |
| 3 Synthesize | 2026-12-29 | orchestrator (proxy) | A, the keyed pledge (banks/Surety × egan/Installments), with seven conditions in `03-synthesis.md`: spare copies destroyed verifiably (keyed lock rejected fast); the change is a named thing, not affection; the world's deal, the aliens' pledge rule, Hester's refusal and the mortal's pay all hold up; Reach on the page; aliens that reason; tone wry and warm, a comedy of courtship with real cost; lead renamed off the names list | Mean rank 1.5 (first for Vinge, Banks; second for Chiang, Cartographer); strong on both seed lines; two non-human minds; estimated minimum 8,250. **Consultant disagreed:** Codex gpt-6.2-astra chose C at 75% (only C's scarce thing can't be made by any act). Overridden: C ranks third with the panel, carries two hard attractors and the weakest other mind, and its own 'go short for a generation' meets the consultant's stated crux for switching to A; A's condition 1 answers the consultant's seed-fit objection | C, kept disagreement (consultant's pick) |
| 4 Build | 2026-12-29 | orchestrator (proxy) | Bible approved after the stress test; every must-fix note resolved (stress-test log in the bible) | The notes converged on consent (all five lenses: a second vote, afraid and narrow, before anything is destroyed), the twist's mechanism (the sleep net never switched off; the keyer matches a signature), verification (citizen-built circuit, Deep Stores destroyed by hand, the Tally reads the held vote and what people stop doing), converts and volunteers refused, the 611 dead refusers, the switch in the fleetfolk's hands, and the flight arithmetic (thirty years' braking; the turn as the last day to stop or climb back; six-year term). The world's premises check from run-11's debrief is met: who the work is for (the fleetfolk; the system wants it because of Calder), where the means come from (plenty; the yards' volunteers), why people go along (the vote, held under fear) | A second stress-test round (declined: the stage 5 panel sees the fixes in use) |
| 5 Structure | 2026-12-29 | orchestrator (proxy) | Outline approved after revision: nine scenes, about 13,200 words, day-count headings and a bedtime device. All must-fix notes resolved (its Stage 5 lens notes) | The notes converged on scene 5's missing choice (now Orrery's quiet-deletion offer, refused), the eleven-second clue's mechanism (Orrery's template), the convert problem after the twist (named and answered by the Tally), a repeated why-this-pledge argument (scene 2 trimmed; the Tally alone tests alternatives), and a crammed vote scene (split, with scale felt) | Keeping seven scenes with the vote and the Tally in one (declined: it couldn't hold the scale or the convert answer) |
| 6 Tone sample | 2026-12-29 | orchestrator (proxy) | Sample accepted (1,850 words, scene 1). Cold reader: "warm, wry, quiet". Banks lens: Match yes | Carried into the draft: courtship comedy from what Orrery does, back fast in scene 2; fix Pell's clock; put 'switched off' in Hester's knowledge, not the narrator's (twist fairness); hold scene budgets (the sample ran 550 over) | A rewrite of the sample (declined: the tone matched) |
| 6 Draft 1 | 2026-12-29 | orchestrator (proxy) | Draft 1 accepted for review: 12,863 words with headings; lint 0 errors, 81 zinger-closer warnings (6.3 per 1,000) | Whole outline on the page, the fair-play clues placed, the day arithmetic checks (vote on day 11, vaults on day 6). The orchestrator's read, carried to stage 8: zinger closers high; Pell's scene-1 net line reads as a conditional ('If the workshops build…') though the nets exist; the ending's paragraph after 'No.' states the theme; 'your knee' in scene 2 has no setup; scene 7 crowds six beats (Gemini's own note) | A second drafting pass before review (declined: the review panel should see it first) |
| 7 Review, draft 1 | 2026-12-29 | orchestrator (proxy) | Comprehension gate **fail**. Grader: Premise, Stakes (errs), Twist, Ending, Reach partial; Why and Who's who got it; Terms missed (convert); 10 lost-list entries. After the dramatised-partial rule: Premise passes (dramatised in scene 5, the keyer fitted, and scene 9, she goes; no lost entry), Reach passes (dramatised in scene 7, the vote and Ottilie; no lost entry); Stakes fails (errs), Twist fails (lost 7, 9), Ending fails (lost 5, 10), Terms fails. Tone: reader "warm, wry, grave" against stage 3's "wry and warm": match | Strict grades applied; no grade raised. Lens scores Structure 3 from all five; consensus on the circuit explained three times, the barn as stock debate, the theme stated after "No.", the twist's mechanism | Passing on the dramatised partials alone (declined: Stakes errs and Terms failed) |
| 8 Revision plan, round 1 | 2026-12-29 | orchestrator (proxy) | Plan approved: 24 items (`06-revision-plan.md`). Key changes: any keyer reading her living signature keys the circuit, so a copy is a spare key to Orrery's switch (no sensory stream); the Tally asks Orrery whether it holds a copy and hears "Her refusal is on record"; the birthday answer planted in scene 1; hedges on the toggle cut; Hester tells the Tally the confession was her price; "convert" defined; circuit explained once; barn rebuilt as people who pay; theme glosses cut; day thirteen shows her first fear; the burn moves to after she boards. Bible amended to match | Every graded partial, the failed term and each lost-list entry became an item; consensus notes all taken; single-lens notes taken where they close a hole (Asimov's burn timing, Watts's false belief) | Replacement paragraphs only (declined: the barn, the flagship and the kitchen change too much; a whole draft, capped at 15,000) |
| 8 Draft 2 | 2026-12-29 | orchestrator (proxy) | Draft 2 accepted for review: 13,292 words; lint 0 errors, 79 zinger warnings (6.0 per 1,000) | Orchestrator's read: the new keyer rule is on the page (spare keyers at the yard; "Any Hester would do"); the Tally asks and hears "Her refusal is on record"; the birthday answer is planted in scene 1; the toggle hedges are gone; Hester tells the Tally the confession was her price; the barn is rebuilt from voters; the glosses after "No." are cut; the burn follows her boarding. Zinger closers still high, left to stage 9 | Round 2 with the full panel (declined: the stage allows a leaner round; Le Guin keeps Character standing, Asimov and Watts carry the mechanism notes) |
| 7 Review, draft 2 | 2026-12-29 | orchestrator (proxy) | Comprehension gate **fail** (second in a row). Grader: all six rows partial (omits), Who's who got it, Terms missed (reaction mass, braking flares); 12 lost-list entries, 8 on rows. After the dramatised-partial rule only Reach passes (scene 7 barn, no lost entry). Tone: "warm, wry, serious": match | Lens round leaner (Asimov, Watts, Le Guin): Structure 4 from all three; no structural problem left beyond the Tally's unpaid evasion (a few lines). The reader's answers are closer than draft 1's (the keyer mechanism now clicks, "Any Hester would do"), but the stricter recall standard still fails | — |
| 9 Polish | Gemini 642,825 (input 446,215, output 196,610, thinking 96,459); Claude spot-checks ~175k | |
| 8 Loop cap | 2026-12-29 | orchestrator (proxy) | **Proceed to stage 9** with the unclosed rows logged under "Gate failures"; the remaining fixes go in as polish required items | Consultant (Codex gpt-6.2-astra, read-only, fresh) chose B (proceed) at 85%: the deciding action is already on the page; what's left is which part of the Tally's exchange carries the decision, plus the early clue and two terms, all within polish. **My leaning was A (one more round), ~75%; I adopted the consultant's call on its crux, which I checked against the round-2 critiques.** The consultant also noted the grader inputs still carried pre-amendment Twist and Ending facts; the bible's ledger now matches the amendment for the final gate | A, a third revision round (my leaning) |
| 9 Polish | 2026-12-29 | orchestrator (proxy) | final.md accepted for the final gate: 13,392 words, lint 0 errors, 46 zinger warnings (3.4 per 1,000; draft 2 had 79); `dli check` passes. Spot-checks: applied Rajaniemi 1, 2, 5 and Asimov 2, 4, 5 | **Declined:** Rajaniemi 3 ("the spare need never wake" blurs the grown-Hester mechanism the Twist row needs); Rajaniemi 4 (drops the gloss on "braking flares", added to fix a failed term); Asimov 1 ("lied to them for 270 years" loses "forced", which ties the ruling to Hester's correction); Asimov 3 (the replacement explains what "anyway" already shows). Cover emblem: the blue coat button with its snapped thread, teal | — |

## Token use
| Stage | Tokens | Notes |
|---|---|---|
| 1 Ideate | ~780k (ten lens-ideators, 69k–88k each) | |
| 2 Audit | ~160k (cartographer) | |
| 3 Synthesize | ~330k (four critics) + Codex consult | orchestrator ~60k |
| 4 Build | ~355k (five critics) | orchestrator ~80k |
| 5 Structure | ~212k (three critics) | orchestrator ~40k |
| 6 Tone sample | Gemini 69,597 (input 53,544, output 16,053, thinking 13,411); Claude ~120k | first-reader and Banks |
| 6 Draft 1 | Gemini 412,344 (input 298,559, output 113,785, thinking 58,175); 917 s | Gemini's shell was blocked; the orchestrator measured and linted |
| 7 Review, draft 1 | ~735k (first-reader, five critics, grader) | |
| 8 Draft 2 | Gemini 543,290 (input 385,468, output 157,822, thinking 79,321) | |
| 7 Review, draft 2 | ~480k (first-reader, three critics, grader) + Codex consult | |

## Seed stock
- B, the endowing wrong (an unforgiven wrong as the only property; a parent must wrong a child to give it a mind). `03-synthesis.md`.
- C, kept disagreement (herd-minds that merge on contact). `03-synthesis.md`.
- D, Deadware (made things wake; an inert object as the luxury; see Rucker's *Hylozoic*). `03-synthesis.md`.

## Gate failures
- Draft 1 and draft 2 failed the comprehension gate; the loop cap passed the story to stage 9. Unclosed on draft 2: Premise, Stakes, Why, Twist, Ending (partial, with lost-list entries); Terms (reaction mass, braking flares). Polish required items 1, 2, 3, 5, 6 target them. Reach passed as a dramatised partial.

## Open questions
- None.
