# Status: run-11

- **Gate mode:** proxy. The human decides stages 0 and 10; the
  orchestrator decides the rest by proxy.
- **Current stage:** 10 Debrief: done; landing approved
- **Next action:** none; landed on main.

## Drafter
Stages 6, 8 and 9 use **Gemini 4 Neon (XHigh)** through `~/.local/bin/agy`
(`--model "Gemini 4 Neon (XHigh)"`), at the human's request, in one resumed
conversation, per `dev_docs/external-drafter.md`. Gemini 4 Argon is no
longer offered as a standalone model in agy 1.5.24; on 2026-12-04 the human
chose Neon XHigh over the Claude `drafter` role and Orchestrator (Argon).
Conversation ID: `a33f1b42-bf88-4234-8de1-2be5eaabf91b`. The agy grants (`just lint`, `wc -w`, `write_file(stories/)`) are in place; inputs are inlined in the prompt.

> **Proxy mode:** this file names the premise once stage 3 decides it. The
> human doesn't open anything in this story's directory except `final.md`
> until they have read the story.

## Source
Seed issue #41 (https://github.com/bestdan/ai-scifi/issues/41), filed
2026-10-19 by the human and chosen from the backlog on 2026-12-04.

## Gate decisions
| Stage | Date | Decided by | Decision | Reasons | Runner-up |
|---|---|---|---|---|---|
| 0 Brief | 2026-12-04 | the human | Approved: novelette 7,500–15,000, proxy, F3, tone Weir-style hard-science problem-solving carried by funny competent characters, seed from #41 with a seed-adherence line, 3 cards per lens, default panels, Gemini drafts and polishes (Neon XHigh, after Argon proved unavailable) | The human chose the seed from the backlog, set the length and the drafter, and approved the brief | Long short story, 5,000–7,500 words (declined by the human) |
| 2 Audit | 2026-12-04 | orchestrator (proxy) | Shortlisted four distinct cores: A Counterweight (rajaniemi/Counterweight × vinge/Datum, 37); B Heft (le-guin/Heft × asimov/Dawnward, 35); C The Bare Number (le-guin/The Bare Number × lem/Change Order, Year 800, 34); D Wages in Molybdenum (tchaikovsky, 32) | Top-5 entries 2 and 3 reuse Counterweight, and 4 reuses Heft, so they're skipped. Wages taken over Width of Now (33) because Width leaves the crew as plural people behind (audit seed fit) and Wages is the more Weir-shaped forensic chain. Chiang's cards excluded: their physics is deliberately false against the brief's hard-science note | egan/The Width of Now (33) |
| 3 Synthesize | 2026-12-04 | orchestrator (proxy) | A, Counterweight (rajaniemi/Counterweight × vinge/Datum), with six conditions (in `03-synthesis.md`): stated ring mass and width with the tolerance derived from them; Oort-cloud destination; a friendship conducted only across the lag; the light-lag sign as the twist; the friend's staying forced by hardware; the friend's reason to refuse | Mean rank 1.25 (first for Banks, Vinge, Cartographer; second for Chiang); strong on all three seed lines; uncharted at N5; reader-profile pull for reasoning as the way through. Consultant 85% on A | B, Heft (mean rank 2.5) |
| 4 Build | 2026-12-04 | orchestrator (proxy) | Bible approved after the stress test; all must-fix notes resolved (stress-test log in the bible) | The notes converged on the physics (spin-up energy, the slide's momentum account, the Walkout's scale, a spinning ship, a 24-hour day), on the clock offset (now a known custom, Far time, with the twist a double conversion of courtesy), on the false 'every leaver needs a stayer' (now a stayer or a second ship), and on the people who pay (children aboard, Dagny staying, Pim on the Far side) | A second stress-test round (declined: the stage 5 panel sees the fixes in use) |
| 5 Structure | 2026-12-04 | orchestrator (proxy) | Outline approved after revision: seven scenes, about 12,200 words, with messages stamped in two clocks and two short documents. All must-fix notes resolved (its Stage 5 lens notes) | The notes converged on the twist's fairness (two customs planted, a one-way lateness joke, the instant sent bare, a fair-play table), on a repeated 'someone stays' question (ask and yes merged; Dagny folded into the sums; the call-off offer cut; the ticket learned only after the drop), on scale felt twice, and on why the Keel doesn't read the plan | Keeping nine scenes with the soil scene standalone (declined: it repeated the cost question) |
| 6 Tone sample | 2026-12-04 | orchestrator (proxy) | Sample accepted (861 words). Cold reader: "wry, patient, fond". Banks lens: Match yes | Carried into the draft: keep the comedy alive through the number-heavy paragraphs; set up the Keel, the Far half and Ilse before they're leaned on; fix the slide's first-hour figure to the bible's (a millimetre in the first hour) | A rewrite of the sample (declined: the tone matched) |
| 6 Draft 1 | 2026-12-04 | orchestrator (proxy) | Draft 1 accepted for review: 15,048 words measured by the orchestrator (headings included), 0 lint errors, 59 zinger-closer warnings. Gemini's shell call was refused, so the notes section came from a second, no-tools turn | Carried to stage 8: trim under the 15,000 ceiling; fix the family-tree slip in I (who Kofi's great-grandfather is); check the around-the-floor distances; thin the zinger closers | Re-running the draft (declined: it follows the outline and the read-back lands) |
| 7 Review draft 1 | 2026-12-04 | orchestrator (proxy) | Comprehension gate **fail**. Grader: Premise, Stakes, Twist, Ending, Reach partial (omits); Why and Who's who got it; Terms missed (stamp, Origin, Closing). Dramatised-partial rule: Premise, Stakes, Twist and Ending each have lost-list entries (2, 7, 4–6 and 8, 9 and 11), so none passes; Reach has none and its Shown-in scene (IV, Bert's blue book) is dramatised, so it would pass, but Terms fails the gate alone. Tone: reader 'warm, wry, wistful' matches the brief. Lenses: every Felt/Craft score 3 except Chiang's Consequence 2. Consensus: the kinship slip (all five), the VII epiphany paragraph and the closing pun (four), the clock rule in III, the dropped Reach and Marta | Revise: `06-revision-plan.md`, 33 items | none (a fail goes to stage 8) |
| 8 Plan for draft 2 | 2026-12-04 | orchestrator (proxy) | Plan approved: 12 comprehension items, 7 consensus, 14 single-lens; frame kept (Chiang's slips-only form is the runner-up); the ticket stays after the drop (bible amendment 5). Bible arithmetic corrected: an unpaired drop slides the ring about 1.3 mm in the first minute and 8 cm in the first hour, not 1 mm in the first hour; 22 s of error gives 0.3 mm/day. Length target 13,800–14,600 | Gemini, same conversation, replacement paragraphs with section budgets | A whole new draft (declined: run-08 showed it overruns length) |
| 8 Draft 2 | 2026-12-04 | orchestrator (proxy) | Draft 2 spliced from Gemini's replacement paragraphs (166 lines replaced, 12 deleted, 2 inserted): 13,672 words with headings, 0 lint errors, 74 zinger-closer warnings. Epiphany paragraph, pun, 'great-grandfather', 'eight centuries' and Hollis's residual inference all gone; ending on the key on a nail and the lag. Round 2 panel: Asimov (clock rule, Keel rules), Le Guin (standing on Character; carries the open Character notes), Chiang (lowest score, Consequence 2) | Review round 2 | Full panel again (declined: the plan's open notes sit with these three) |
| 7 Review draft 2 | 2026-12-04 | orchestrator (proxy) | Comprehension gate **fail** (second in a row). Grader: Ending and Reach now got it; Why, Who's who got it; Premise partial (omits), Stakes partial (errs: 'nobody ever leaves', which echoes draft lines 278 and 713), Twist partial (omits the mechanism); Terms missed (stamp recalled as the header etymology; Origin/Far time loose; shades, crib). Lost-list entries on Premise (1, 3), Stakes (7, 12, 13), Twist (9–11, 15) and Ending (19, 20) bar the dramatised-partial rule. Lenses: Le Guin Weight, Structure, Character 4; Chiang Weight, Consequence 4; Asimov 3s. All three converge on section III explaining the clocks before showing them | Loop cap: consultant asked | Proceed straight to stage 9 |
| 8 Loop cap | 2026-12-04 | orchestrator (proxy) | Consultant (70%): take one more round, limited to section III's clock passage, the stamp gloss, the Stakes wording and minor terms, because the worst misses trace to specific sentences, and last round's targeted items closed Ending and Reach; it puts a full pass at about 30%. Taken, with a hard stop: stage 9 follows round 3 whatever the gate says, and open rows go under Gate failures. Plan rewritten (5 items) | Gemini round 3 | Stage 9 now (runner-up; the twist's setup would ship unread) |
| 8 Draft 3 | 2026-12-04 | orchestrator (proxy) | Draft 3 spliced (22 lines replaced, 4 deleted): 13,574 words of story text, 13,668 with headings; 0 lint errors. III now runs: stamp as round trip, the two clocks in one sentence, a 2-sentence Charter order, the Near courtesy through the 20:00 appointment, the slip pair, then the Thursday joke worked through both customs in numbers (Hollis tells it in hindsight, 'though at the time I never stopped to ask'). Trade-off accepted: the reader can now see the mechanism before V; the reveal becomes Hollis catching up, which is what the plan asked | Review round 3 | none |
| 7 Review draft 3 | 2026-12-04 | orchestrator (proxy) | Gate **fail** (third round). Grader: Why, Who's who got it; Premise, Stakes, Twist, Reach partial (omits); Ending partial (errs: grader says the reader invented the 0.3 mm cause, though the answer's 'a few seconds late on the stuck lever' matches the page; I may not raise a grade, so it stands); Terms missed (the Closing, the Origin, which half is which). Rows moved between readers (Ending and Reach got it in round 2, partial here): reader variance, not text regression, since III and the stakes lines were the only changes. Lenses: Le Guin 3/4/4/4/3/3 unchanged; Chiang Weight 4, Structure 3, Consequence 4; Chiang says III's hindsight gloss now gives away V. Loop cap hard stop: proceed to stage 9 | Stage 9 | A fourth round (declined: the cap set at round 2 and a 30% pass estimate) |
| 9 Spot-checks | 2026-12-04 | orchestrator (proxy) | Applied after the final cold reader's first turn (the read was on the pre-spot-check text; none of these touches a graded row's meaning): Rajaniemi 1 (Premise line reordered, every clause kept), 2 (cut 'literally fed by our own people'), 4 (the last section's 'two stamps' → 'SENT and RECEIVED times', since a stamp is the round trip), 5 (linoleum → tallow-sealed decking, twice); Asimov 1 ('tomorrow morning' → 'the morning of the ninth'), 2 ('six weeks ago' → 'nine weeks ago', also Rajaniemi's note), 3 ('twenty-six years before you were born'), and the noted 'forty tonnes heavy' → 'sixty'. Declined: Rajaniemi 3 (cut the second definition of the Origin): the Origin failed the Terms row in rounds 1 and 3, so the repetition earns its place. Kept, Asimov draft-2 note: the bulletin's 'Kettle–Closing axis' is a ledger line. `dli check` passes; final 13,557 words of story text | Final gate | none |
| 9 Final gate | 2026-12-04 | orchestrator (proxy) | Gate on `final.md` **fail** (fresh reader and grader). Stakes, Ending, Who's who got it; Premise, Twist, Reach partial (omits); Why partial (errs: the reader took the ban as a rule to get the build finished); Terms missed (the Charter). Rule check: Why passed on draft 3 and failed here, but its ledger lines (II, Thale: 'That is why the councils rewrote the Charter...'; III, Ilse's year-212 paragraph) are unchanged by polish except one dropped adjective, so the reader differs, not the text: logged, not restored. The Terms row failed on draft 3 too: logged. Every other failing row failed on draft 3 and came through the loop cap | Sign-off by proxy | none |
| 9 Sign-off | 2026-12-04 | orchestrator (proxy) | Story marked ready: `final.md` (13,557 words of story text), `cover-emblem.svg` (brick: the ring with two equal drops leaving opposite sides), `Equal and Opposite.epub`. `dli check` passes. Comprehension gate failed every round; the loop cap let it through, and the open rows are under Gate failures for the debrief | Stage 10, human | none |

## Seed stock
- B, Heft: gravity rising across lifetimes as age-grade, with the settlers' dawnward glasshouses braking the spin.
- C, The Bare Number: a grammar that won't state a number without its spread, betting on a very slow client's sentence.
- D, Wages in Molybdenum: a fungal floor-builder paid in a withheld element, saving its wages.

## Token use
| Stage | Tokens | Notes |
|---|---|---|
| 1 Ideate | ~700k | ten lens-ideators |
| 2 Audit | ~145k | cartographer |
| 3 Synthesize | ~340k | four critics and a consultant |
| 4 Build | ~300k | five critics |
| 5 Structure | ~190k | three critics |
| 6 Tone sample | Gemini 114,946 (input 79,071, output 35,875, thinking 30,277); Claude ~80k | first-reader and Banks |
| 6 Draft 1 | Gemini 319,181 cumulative in the conversation (draft turn 307,638; notes turn +11,543) | read by the orchestrator |
| 7 Review draft 1 | Claude ~760k (first-reader 71k, grader 41k, five lenses 528k, orchestrator ~120k) | |
| 8 Draft 2 | Gemini 399,633 cumulative in the conversation (this turn +80,452) | spliced by the orchestrator |
| 7 Review draft 2 | Claude ~610k (first-reader 67k, grader 42k, three lenses 327k, consultant 54k, orchestrator ~120k) | |
| 8 Draft 3 | Gemini 485,733 cumulative in the conversation (this turn +86,100) | spliced by the orchestrator |
| 7 Review draft 3 | Claude ~430k (first-reader 67k, grader 41k, two lenses 178k, orchestrator ~140k) | |
| 9 Polish | Gemini 551,629 cumulative in the conversation (this turn +65,896) | spliced by the orchestrator |
| 9 Spot-checks and final gate | Claude ~380k (two spot-checks 165k, first-reader 69k, grader 41k, orchestrator ~100k) | |

## Gate failures
Rounds 1–3 failed the comprehension gate; the stage 8 loop cap let the story through after round 3 (consultant, 70%). Unclosed on draft 3:
- **Premise** partial (omits the ban and the free exit); lost-list 2, 4.
- **Stakes** partial (omits Ilse tried, and the success case where they never meet); lost-list 9.
- **Twist** partial (omits that the plan's instant was converted twice); lost-list 7, 8, 10, 11.
- **Ending** partial (errs, per the grader); none on the lost-list.
- **Reach** partial (omits who decides for everyone); lost-list 14.
- **Terms** missed: the Closing, the Origin, which half is which.
On `final.md` (reviews/final/comprehension.md): Stakes and Ending got it; Premise, Twist, Reach partial (omits); Why partial (errs, reader variance: text unchanged); Terms missed (the Charter). Across four cold readers, Who's who was got every time and Why three times; Premise and Twist never reached 'got it'.

Structural notes left open by the cap: section I's ring-numbers wall (Le Guin), the Reach choice in VII narrated rather than staged (Le Guin, Chiang), and III's hindsight gloss pre-empting V (Chiang).

## Open questions
- none

## Landing
- 2026-12-29: the human approved landing after the stage 10 debrief (`debrief.md`). Felt 4, Craft 5; the check got every row.
