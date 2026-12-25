# Lens: agents, subagents and agent teams

## Should it be an agent at all?
Use one call for a single transformation; a workflow when the steps are known; an agent when the path depends on what it finds; several agents only when work splits into independent parts, needs separate context, or needs an independent check.

## One agent definition
| Part | Strong | Common fault |
|---|---|---|
| Name and description | Says what it does and **when to call it** | "Helpful expert assistant" |
| Tools | The fewest that do the job; read-only for reviewers | Everything inherited |
| Role and goal | Purpose and who consumes the result | A persona and adjectives |
| Method | Heuristics, start points, when to widen | A rigid script |
| Done and stop | Checkable finish, budget, retry limit | "Until perfect" |
| Output contract | Exact shape the caller parses | Free prose |
| Failure | What to return when blocked | Silent guessing |
| Model and effort | Fits the difficulty, stated only if the host supports it | Copied everywhere |

## A runtime brief (what an orchestrator sends)
The worker knows nothing you don't write. Eight lines: goal and why; what is already known or ruled out; where to look; in scope and out; tools and limits; done test; return format with evidence; what to do when stuck. For ambitious work add one bar sentence from the glossary and the target.

## A team
- One owner for the whole goal and for integration; one writer per file.
- No more than three workers at once unless the user sets otherwise; queue the rest.
- Give each a different question, not the same question three times (unless deliberately voting).
- The reviewer does not see the author's opinion of the work.
- Define how conflicting findings are settled and what needs the user.
- Count the cost: every worker rereads context. Fewer, better briefed, usually wins.

## Faults to look for
Overlapping roles · gaps nobody owns · workers that can write what reviewers judge · permissions wider than the task · instructions from fetched content reaching a tool with side effects · no budget · relay chains that lose detail · claims accepted without evidence.
