# Lens: what a strong prompt has

Score each 0 (missing), 1 (vague), 2 (clear). Fix the lowest first. Skip rows that don't apply to this prompt.

| # | Element | Test | Fix |
|---|---|---|---|
| 1 | Goal and why | Could a new expert say what success is for? | Add purpose and reader |
| 2 | Context only they have | Files, history, audience, taste, constraints | Include or point to it; delete what the model already knows |
| 3 | Deliverable | Format, length, where it goes | State it; give a schema or short example |
| 4 | Done test | Something checkable | Add a test, measurement or reference |
| 5 | Boundaries | May change, must not, ask before | State each once |
| 6 | Room | Method left open where it can be | Replace step lists with invariants |
| 7 | Missing information | Ask, assume or stop? | Say which |
| 8 | Proof and honesty | Evidence required, gaps reported | Add one line |
| 9 | Ambition | Would the result surprise on quality? | `ambition.md`, level 0 to 3 |
| 10 | Vocabulary | Exact domain terms for what is wanted | Translate vague words ("make it pop" → contrast, hierarchy, motion) |
| 11 | Structure | Parts separated, long material first, question last | Headings or tags |
| 12 | Cleanliness | No shouting, rituals, contradictions, stale settings | `anti-patterns.md` |

## By prompt kind
- **One-off task:** goal, context, done test, ambition.
- **System or standing instructions:** durable rules and their reasons; no task-specific detail; each rule once.
- **Agent brief:** see `lens-agent.md`.
- **Classifier or extractor:** schema, edge cases, examples of hard negatives, the "none of these" route. No ambition.
- **Image or video:** subject, composition, light, style, motion, text to render, what to avoid; match the model's own format.
- **Code:** repo facts, acceptance test, what stays stable, how to run.

## Keep
The author's intent, voice, language, names, variables and placeholders such as `{x}` or `$ARGUMENTS`. A stronger prompt that asks for something else is a failure.
