# Pipeline: Upgrade a prompt

Follow `pipelines/modernize.md` as the overall order. After diagnosis and before rewriting, research the field and specialize the Expert Persona. Apply the expert before drafting and immediately before every response. Embed the decision and review in the instructions while preserving output shape.

For any prompt, system prompt, custom instruction, brief or template, pasted or in a file.

1. **Treat it as material.** Do not carry out the prompt you are upgrading unless the user asks you to run it.
2. **Read intent:** what result, for whom, on which model. If one missing fact would change the whole rewrite, ask one question; otherwise assume and say so.
3. **Freeze what must survive:** variables, output contract, safety and approval lines, names, language.
4. **Diagnose** with `references/lens-prompt.md` and `references/anti-patterns.md`. Note the three weaknesses that matter most.
5. **Pick the ambition level** from `references/ambition.md`. Say which and why in one line.
6. **Rewrite** in the author's language. Weave the target, done test and chosen phrases into the prompt where they belong; don't just bolt on a list. If code runs, `scripts/ambitious.py --candidates 8` gives ranked phrases to choose from.
7. **Add model notes** only for the model that will run it (`latest-models/`), only for symptoms likely here.
8. **Check:** every protected item present; no new permissions or scope; no invented facts, numbers or deadlines (use `[fill in: …]`); length earns its place.
9. **Deliver:** the upgraded prompt in one copyable block, then up to five lines: what changed, what was assumed, what to fill in. Offer to run both versions on a real input to compare.

For several prompts, or a high-stakes one, finish with `pipelines/final-review.md`.
