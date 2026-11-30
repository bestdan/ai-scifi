# Status: run-10

- **Gate mode:** proxy. The human decides stages 0 and 10; the
  orchestrator decides the rest by proxy.
- **Current stage:** done. Landed on main after the stage 10 debrief.
- **Next action:** the human reads `final.md`; then the stage 10 debrief. Only the human lands the story.

## Drafter notes for next time
- agy denied a `read_file` (target not named) and later a `command` after writing the draft. Inline any newly written file in the prompt, and name the exact commands it may run.
- Gemini's own word count was wrong again (it reported 5,451 for 9,286). The length round with per-scene targets landed at 5,984.

## Drafter
Stages 6, 8 and 9 use **Gemini 4 Argon** (`gemini-4-argon-high`) through
`~/.local/bin/agy`, at the human's request, in one resumed conversation,
per `dev_docs/external-drafter.md`. Conversation ID: `c98e3640-cc08-4f65-867b-521742297881`. The agy grants (`just lint`, `wc -w`, `write_file(stories/)`) are in place.

> **Proxy mode:** this file names the premise once stage 3 decides it. The
> human doesn't open anything in this story's directory except `final.md`
> until they have read the story.

## Source
Seed issue #51 (https://github.com/bestdan/ai-scifi/issues/51), filed
2026-11-26 from an idea the orchestrator pitched and the human chose.

## Gate decisions
| Stage | Date | Decided by | Decision | Reasons | Runner-up |
|---|---|---|---|---|---|
| 0 Brief | 2026-11-26 | the human | Approved: short story 3,000–6,000, proxy, F3, tone fun and warm with friction, seed from #51 with a seed-adherence line, 3 cards per lens, default panels, Gemini 4 Argon drafts and polishes | The human chose the seed from the orchestrator's pitches, asked for it to be started, and asked for a Gemini drafter | The usual Claude `drafter` role (replaced at the human's request) |
| 2 Audit | 2026-11-26 | orchestrator (proxy) | Shortlisted four distinct cores: A We-Two (le-guin/We-Two × chiang/Small Clauses, 37); B The Uncut (le-guin/The Uncut × chiang/What It Costs to Keep, 35); C True Finds Only (watts/True Finds Only × lem/Rouge, 33); D The Long Quiet (egan/The Last Round × tchaikovsky/Endurance Limit, 32) | Top-5 entries 2 and 4 reuse A's cards, so they're skipped; True Finds Only taken as Collision 3 so its push (recruiting the amateurs) has a source. Premises must stay specific in the companion-as-party lane and off the keeper's-one-switch entry, now hard | Collision 5, The Left Hemisphere for Hire × The Gloss (31) |
| 3 Synthesize | 2026-11-26 | orchestrator (proxy) | A, We-Two (le-guin/We-Two × chiang/Small Clauses), with six conditions (in `03-synthesis.md`): the being decides the we-three question, its love reads as grammar failing, the dual has light legal force, a vastness image and a persuasive named delegate, a hiring reason specific to Sione, the companion-as-party attractor named | Mean rank 1.0, first for every lens; the only premise strong on all four seed lines; reader-profile pull 1. Consultant 88% on A | B, The Uncut (mean rank 2.0) |
| 4 Build | 2026-11-26 | orchestrator (proxy) | Bible approved after the stress test; all must-fix notes resolved (stress-test log in the bible) | The notes converged on ennu's want (now a register's gradient, and grammar: it has no "I", so promising back means saying ennu), on who is displaced and who pays (seats per promise; Ressa's contract; Vell's career), on why a human (exclusion unmarked by design; children as the next Listeners), the clause-close gap, the cough rate tied to open promises, and the calendar (Drilling now 68 years ago) | A second stress-test round (declined: the stage 5 panel sees the fixes in use) |
| 5 Structure | 2026-11-26 | orchestrator (proxy) | Outline approved: seven scenes, about 5,500 words, with register entries from ennu's side. All ten must-fix notes resolved (its Stage 5 lens notes) | The notes converged on one cough rule (every cough global; the read-back private, so nobody else can correlate), on scene 5 trying the obvious cure and failing so the trial asks a new question, on planting the climax's reason in the rehearsal promises, on the before-and-after "you" mechanism, on felt scale (the hauler on her sled) and on the cost planted early (Ressa in scene 3). Sione's choice in scene 6: flagging the rehearsals sinks his own seat | Cutting scene 6 into scene 7 (declined: it carries Reach and Sione's choice) |
| 6 Tone sample | 2026-11-26 | orchestrator (proxy) | Sample accepted (818 words). Cold reader: "dry, wry, warm". Banks lens: Match yes | Carried into the draft: other characters carry jokes too, not only Sione; his self-satisfaction gets punctured (Tikk, the misflag); the cough scenes are where the fun sits | A rewrite of the sample (declined: the tone matched) |
| 7 Review (round 1) | 2026-11-26 | orchestrator (proxy) | Gate **fail** on draft 1 (5,984 words). Who's who got it; Premise, Stakes, Why, Twist, Ending, Reach partial (omits); Terms missed (lu pulu). Lost-list entries 2, 3, 4, 8, 10–13 touch Premise, Why, Twist, Ending | Grader's result accepted. Checked dramatisation: Stakes shown in scene 5 (Ressa's contract), Reach in scene 6 (the unison cough), but Premise, Why, Twist and Ending have lost-list entries, so the dramatised-partial rule can't pass them. Tone: reader "wry, tender, clever" vs brief "fun and warm, with friction": a match | none |
| 8 Revise (round 1) | 2026-11-26 | orchestrator (proxy) | Revision plan approved: 24 items (12 consensus, 6 comprehension, 6 single-lens), 3 declined; draft 2 to be a full redraft at 5,800 words with per-scene targets | The lenses converged on one plain rule for ennu, the register entries' voice (no "I"), the cheat beats repeated while the reader was ahead, the broken-promise logic, the three rehearsals, ennu-sa "unread" where it should be refused, and the doubled "you" explanation. Sione now finds the "you" fix himself | Replacement paragraphs only (declined for this round: the changes are structural) |
| 7 Review (round 2) | 2026-11-26 | orchestrator (proxy) | Gate **fail** on draft 2 (5,824 words). Who's who got it; Premise, Why, Twist, Ending, Reach partial (omits); Stakes partial (errs); Terms missed (lattice, register, hogget, mantle, the Gathering, deuterium). Lost-list down from 13 to 8. Lenses rose: Le Guin 4/4/4/4/4/3, Watts 4/4/–/4/3/–, Asimov 4/3/3/–/3/3, Chiang –/4/3/–/–/3 | Grader's result accepted. No row changed grade except Stakes (omits to errs, a misreading of the new temptation paragraph). Several omitted facts are stated plainly on the page ("I'm visible to it only while a promise to it is open"; "It hasn't got a word for I"; the delegates still playing the dual), so it is mostly reader variance. Tone: reader's answer in `comprehension.md` | none |
| 8 Loop cap | 2026-11-26 | orchestrator (proxy) | **Proceed to stage 9; no draft 3.** Eleven page-closable fixes go to polish as required items; the unclosed rows are logged under Gate failures | Second consecutive gate failure. Consultant: B at 80%. Every remaining lens note is fixable by a sentence inside an existing beat; the omissions are about facts already on the page; run-09's precedent | A narrow round 3 with replacement paragraphs |
| 9 Polish (sign-off) | 2026-11-26 | orchestrator (proxy) | **The story is ready.** `final.md` is 5,798 words; EPUB built | Gemini polished against 12 required items. Final gate fails on Premise, Twist and Reach (partial, omits) and Terms (lattice; Otahuhu, a place name), but Stakes, Why, Ending and Who's who are now got it (Stakes and Ending up from draft 2). Per stage 9 step 5, every failing row already failed on draft 2 and came through the loop cap, so nothing is restored; Terms also failed on draft 2. Tone: reader "wry, warm, tender" | Another stage 8 round (declined: the loop cap's decision stands) |
| 10 Landing | 2026-11-30 | human | **Land.** Debrief in `debrief.md` | Human: Felt 4, Craft 4; check got Stakes, Why, Twist, Ending, Reach, partial on Premise. Main note: setup too thin for the premise at this length; explain novums explicitly. Process change to follow as its own PR | Don't land yet |

## Polish spot-check decisions
- **Asimov:** applied 1 (the empty-chair calls stop once open *you* promises sit at his address). Declined 2 ("ten years" is his long habit of hearing the door, not the five-year text record) and 3 ("Concluding, wrongly" would tip the twist a scene early).
- **Rajaniemi:** applied 1 (the address header line), 2 (the coughs-eased sentence) and 3 (the mantle gloss as "hide shoulder-cape"). Declined 4 (protected line, and "hogget" carries a Terms gloss) and 5 (the spruce-beam simile is the Earth-born narrator's frame).
- `dli check` passes; `final.md` is 5,798 words.

## Gate failures
- Draft 2 (loop cap): Premise, Why, Twist, Ending, Reach partial (omits); Stakes partial (errs); Terms missed (lattice, register, hogget, mantle, the Gathering, deuterium). The final gate reruns on `final.md`.

- Final (`reviews/final/comprehension.md`): Premise, Twist, Reach partial (omits); Terms missed (lattice; Otahuhu). Stakes, Why, Ending, Who's who got it.

## Seed stock
- B, The Uncut: a treaty as the load in a salt bed's pillar web, fed only by costly restraint.
- C, True Finds Only: a companion whose own chemistry fakes the being's health.
- D, The Long Quiet: a treaty dying of fatigue from festivals eleven years apart.

## Token use
| Stage | Tokens | Notes |
|---|---|---|
| 1 Ideate | ~572k | ten lens-ideators |
| 2 Audit | ~120k | cartographer |
| 3 Synthesize | ~296k | four critics and a consultant |
| 4 Build | ~285k | five critics |
| 5 Structure | ~174k | three critics |
| 9 Polish | Gemini 715,661; Claude ~300k | polish, two spot-checks, final gate |
| 7 Review r2 | Claude ~440k | first-reader, four lenses, grader, consultant |
| 8 Revise r1 | Gemini 674,035 | draft 2, 5,824 words |
| 7 Review r1 | Claude ~440k | first-reader, five lenses, grader |
| 6 Draft | Gemini 89,802 + 132,742 + 507,996 (draft 1 and its length round; the first call produced nothing after a denied read) | first draft 9,286 words, cut to 5,984 |
| 6 Tone sample | Gemini 86,800 (input 71,376, output 15,424, thinking 8,205); Claude ~79k | first-reader and Banks |

## Open questions
- none
