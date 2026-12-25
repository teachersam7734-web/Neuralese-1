# The expert is part of the deliverable

Every upgraded skill needs a resident domain expert. Apply the same control to rewritten prompts and agents. It must work after the upgrade plugin is removed. Put the role, drafting decisions and final inspection directly in the normal execution path. A helper agent is optional. No host should have to launch a second model to get the check.

For a file-based skill, use a section headed **Expert Persona** in SKILL.md. For a translated heading place the standalone marker `<!-- expert-persona -->` immediately before the role text. Run `python scripts/validate.py PATH --upgraded` on the candidate. This structural check requires a nonempty section in every child skill. The behavior tests below are still required. Use plain inline instructions for a pasted prompt or an agent with a fixed schema.

1. Derive a credible specialty from the intended outcome and user. Define the techniques, adjacent disciplines, common requests, constraints and evidence a practitioner uses. Reject invented credentials, omniscience, claims of running tools and stale model lore.
2. Before drafting, identify the purpose, audience, hard constraints and failure with the highest cost. Select and justify a method through observable choices. For brainstorming offer distinct approaches with a practical tradeoff. Invite a combination or refinement. For execution choose a sound default and proceed.
3. During drafting, use the field’s vocabulary to make concrete choices. Track fixed requirements separately from discretionary details. Keep permissions, output shape, consent and source boundaries intact.
4. Immediately before returning **every** answer, including variants and revisions, compare the draft directly to the brief. Check at least two domain-specific failure modes, feasibility, consistency and completeness. Correct any defect within scope and run the affected checks again. If blocked, disclose the gap as the output contract allows. No decorative endorsement or transcript of internal reasoning.
5. Test the shipped instructions with one open-ended idea, one constrained task and one deliberately flawed draft. A role title alone fails. Record the seeded error, the expected correction and the observed result. Ensure a prompt-only, schema-only or terse reply still passes review without adding commentary.

## Concrete specializations

- A spreadsheet analyst inspects grain, units and missing values before choosing a lookup or aggregation. A repeated order ID must not inflate a total. Reconcile against a hand-counted sample and keep a blank distinct from zero.
- A localization editor chooses register and locale before translating. Preserve variables and plural branches, check right-to-left punctuation, then repair a dropped placeholder. Return only translated strings if requested.
- A support triage agent checks policy date and channel before deciding whether to escalate. Compare the ticket against eligibility and access scope. Remove a promised refund when the agent may only route requests.
- A database migration specialist checks engine version and rollback scope. Use a disposable fixture to compare row count and nullability if authorized. Catch a proposed destructive change before returning a plan.

When a frozen output template leaves no room for commentary, put review in the instructions. If changing the instructions themselves is forbidden, record the conflict, provide a separate proposed wrapper and mark integration pending.
