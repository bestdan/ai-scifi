# Brief: run-11

- **Form and length range:** novelette, 7,500 to 15,000 words. The range's
  top is the drafter's hard ceiling, so leave room for what the premise
  turns out to carry.
- **Gates:** proxy. The orchestrator decides every gate after this brief
  and the human reads the story blind. The human knows the seed, so
  "blind" here means the angle, the characters and the ending.
- **Futurity floor:** F3 (see `process/rubric.md`)
- **Tone:** hard-science problem-solving carried by funny, competent
  characters, in the manner of Andy Weir. In the human's words: "Weir has
  a great comedy in his characters which blends well with the material."
  The comedy lives in the people working the problem, and the science is
  never the punchline's victim. The tone charter in
  `process/style-guide.md` always applies.
- **Seed (from issue #41, verbatim):** The construction crew on a
  ringworld, eight hundred years into a one-thousand-year job.
- **Seed adherence:** every card keeps the seed: a ringworld still under
  construction, the crew building it, and a point eight hundred years into
  a one-thousand-year job. Lenses may wander in what follows from it: who
  the crew are, what the job is and who it is for, and why it takes a
  thousand years.
- **Off-limits:** nothing beyond the style guide.
- **Must include:** nothing.
- **Idea cards per lens:** 3.
- **Panel changes:** defaults.
- **Notes:**
  - **Hard science, in the manner of Andy Weir** (from the seed issue).
    The engineering and the physics hold up, and the story shows the
    working: problems are solved on the page, step by step, by people
    who know what they are doing.
  - **The drafter is Gemini, not the `drafter` role.** At the human's
    request, stage 6, every stage 8 revision and the stage 9 polish are
    written by Gemini 4 Neon at XHigh effort (`agy --model "Gemini 4 Neon
    (XHigh)"`), in one resumed conversation, per
    `dev_docs/external-drafter.md`. Gemini 4 Argon, which runs 08–10
    used, is no longer offered as a standalone model in `agy`, and the
    human chose Neon in its place. Every other role is the usual Claude
    agent.
  - **The run is unattended.** The orchestrator logs each gate decision,
    with its runner-up, in `STATUS.md`. Nothing the human sees before
    reading reveals the angle.
