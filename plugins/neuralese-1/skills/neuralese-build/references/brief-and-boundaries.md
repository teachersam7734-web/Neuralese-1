# Framework: the brief and its boundaries

## Five questions for any delegation
1. **What must it know?** Only what it cannot find itself. → context
2. **What must never happen?** Irreversible → enforced rule. Judgment → guidance plus reason.
3. **What may it do without asking?** Reads, local reversible edits, approved tools.
4. **How will we know it is good?** → the verification funnel
5. **Where does it start clean?** Fresh session, handover, or orchestrator thread.

## The eight-line brief
```
Goal: <outcome>
Why: <what it unblocks or protects>
Reader/user: <who sees it, what they will do with it>
Done when: <checks that can be run>
Keep: <invariants, formats, approvals>
Do not: <out-of-bounds paths, actions, data>
Time/effort: <deadline or depth; real, not invented>
Report: <changes, failures, assumptions, untested>
```

## Writing for someone else's eyes
Separate **background** (notes, debate, guesses) from **shareable content**. Name the reader. Decisions and next steps first. State what must not appear.

## Independent judgment
"I suspect <cause>. Reproduce it, test my theory against at least one rival, and fix only what you can show." For reviews: "Give the arithmetic I can check, and which assumption would flip your recommendation."

## Where a rule should live

| Kind of rule | Home |
|---|---|
| Must never happen, or cannot be undone | Permission or deny rule, filesystem rights, protected CI |
| Depends on circumstances | Instruction file, with when and why |
| Applies to one kind of task | A skill |
| One-off lesson | A test or script if possible; not the always-loaded file |
| Already visible in code or config | Nowhere |
