# Framework: the verification funnel

Each layer catches what the one above cannot. Push as much as possible upward, so little reaches a person.

## Layer 1: deterministic checks (no judgment)
Code: tests, linter, type check, build, schema validation, link check.
Non-code: verbatim quotes match the source, row counts and totals reconcile, required headings present, style rules, word limits, no forbidden terms, files open.
Rule: if a script can decide it, a model should not.

## Layer 2: model judgment in a fresh context
- A new session or agent that has not seen the author's reasoning or verdict.
- Curated references of the *same* kind of output (support replies judge support replies).
- A written rubric with anchors (0 wrong, 1 partial, 2 meets).
- Ask for the strongest counterexample, with file, line or timestamp, and a concrete fix.
- Include a seeded fault now and then; a reviewer that never fails anything is not reviewing.
- At most two revision rounds, then report what is still open.

## Layer 3: human taste
Ambiguous intent, brand, consequential commitments, publication. Show the person the few open questions, not the whole trail.

## Map your own funnel

| Question | Your answer |
|---|---|
| What does "wrong" look like, concretely? | |
| Which of those can a script detect? | |
| What references show "good" for this exact use? | |
| What only you can judge? | |
| What happens if a wrong one ships, and can it be undone? | |

**Prompt:** MP-63.
