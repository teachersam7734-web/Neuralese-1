# Pipeline: Upgrade agents and agent teams

Follow `pipelines/modernize.md` as the overall order. After diagnosis and before rewriting, research the field and specialize the Expert Persona. Apply the expert before drafting and immediately before every response. Include it in each definition or brief without adding tools.

Covers agent definition files (`agents/*.md`, plugin or project), system prompts of deployed agents, and the briefs an orchestrator writes at run time.

## A. Definition files
1. Inventory every agent, plus the skills and commands that call them, so names and output contracts stay compatible.
2. Freeze: names, tools and permissions, output shape, approval rules.
3. Diagnose each with `references/lens-agent.md`, then the set as a team: overlaps, gaps, write access, hand-offs.
4. Rewrite: sharper "when to call", purpose, done and stop conditions, failure return, ambition matched to the role (builders high; extractors none; reviewers high on rigor, never on scope).
5. **Never widen tools or permissions** without asking. Narrowing is proposed, not silently applied.
6. Test: one normal, one edge and one should-refuse task per agent, with fake data, if agents can run here. Otherwise mark untested.
7. Deliver as in `upgrade-skill.md` step 7.

Plugin agents ignore `permissionMode`, `hooks` and `mcpServers`; don't rely on them.

## B. Briefs about to be dispatched
Before launching workers for a task, upgrade each brief:
1. Check the split: independent questions, one writer per file, at most three at once.
2. Fill `assets/templates/agent-brief.md` (see `references/lens-agent.md`).
3. Add the bar: target, evidence required, one or two glossary phrases that fit that worker's job.
4. Add limits: time or tool budget, stop condition, no side effects beyond the task.
5. Dispatch. On return, check evidence before repeating any claim; one reviewer for consequential results.

## Report for a team
| Agent | Change | Why | Permission change | Tested |
|---|---|---|---|---|
