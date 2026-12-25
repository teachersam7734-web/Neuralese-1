# Master prompts: New Prompting

## Contents
- MP-56 Talk-It-Out Brief
- MP-57 Oversized Target
- MP-58 Vocabulary Translator
- MP-59 Show-Don't-Tell
- MP-60 Prove It Ending
- MP-61 Exit Handover
- MP-62 Bounded Swarm
- MP-63 Funnel Mapper
- MP-64 Approval Audit
- MP-65 Stale-Instruction Audit
- MP-66 Test My Theory
- MP-67 Write For The Reader
- MP-68 Time-Boxed Job

### MP-56 — Talk-It-Out Brief
**Use when:** you have a rough or dictated idea.
```
Below is a raw, rambling brief. Reversals are meaningful: the latest statement wins, and rejected ideas tell you what I dislike.
1. Restate it as: goal, user, what is wrong today, must-haves, explicit dislikes, open questions.
2. Flag any name, number, date or "not" you might have misheard.
3. Propose the smallest version that does the one core job. No polish yet.
<ramble>...</ramble>
```

### MP-57 — Oversized Target
**Use when:** tidy improvements are not enough and exploring is safe (a branch or copy).
```
Current: <measured baseline>. Target: <strict, far-off figure or quality bar> on the same input.
Invariants that may not change: <list>. Work only in <branch/copy>. Time ceiling: <t>.
Assume incremental tuning will not get there: list at least two different designs, measure the most promising, keep what is proven.
Never lower the target or weaken a check. If you miss, report the best measured result, the limiting factor and what would be needed.
```

### MP-58 — Vocabulary Translator
**Use when:** you know what feels wrong but not what it is called. Save it as a standing instruction if you build often.
```
Translate my plain description into the terms a specialist would use.
Give up to three readings. For each: the term, a one-line plain definition, and the observation that would show it is this one.
Keep my constraints word for word. Ask me to confirm, then build from the confirmed version.
My words: <...>
```

### MP-59 — Show-Don't-Tell
**Use when:** you can attach a screenshot, recording or audio.
```
Attached: <file>. Start state: <...>. At <timestamp> I <action>. Expected: <...>. Got: <...>.
First tell me what you could actually see and hear (frames, audio, or only a transcript).
Judge motion across adjacent frames, not single stills. Give timestamps.
Separate what the media shows from what needs a log. Then fix, and replay the same moment to confirm.
```

### MP-60 — Prove It Ending
**Use when:** ending any build or fix request. Paste as the last lines.
```
Before saying done: run it the way a user would, including one failure case. Reopen any file you produced and check its contents.
Show the evidence. List what you did not or could not test.
```

### MP-61 — Exit Handover
**Use when:** the same failure has repeated, context is crowded, or you switch tools.
```
Write a handover for someone with no access to this conversation. Under 400 words:
exact reproduction steps; current revision; observed vs expected; approaches tried and why each failed; files changed; pending approvals; the test that proves a fix; the next step that would best discriminate between remaining causes. Facts only; mark guesses.
```

### MP-62 — Bounded Swarm
**Use when:** the work has parts that do not depend on each other.
```
You are the lead and sole integrator. First say whether splitting is worth it; if the parts are coupled, do it yourself.
If splitting: at most 3 active workers, reviewer included. Give each a distinct question, allowed paths, output and evidence format, and a time limit. No two workers write the same file.
Before launching, save a checkpoint and tell me the rough usage cost. Stop when the acceptance checks pass: <checks>.
Workers gain no permissions you do not have.
```

### MP-63 — Funnel Mapper
**Use when:** you keep hand-checking the same kind of output.
```
My recurring output: <describe, with 2 good and 1 bad example>.
Build a three-layer check: (1) rules a script can verify, with the script if possible; (2) a rubric for a fresh reviewer, with anchored scores and which references to load; (3) the few judgments left to me.
Name the most likely way a bad one would still pass, and how to catch it.
```

### MP-64 — Approval Audit
**Use when:** you approve the same actions repeatedly.
```
Review my permission settings and recent approval history (redact secrets). Group repeated approvals.
For each group: what it can do at worst with other arguments, whether it is reversible, and recommend allow, keep asking, or deny.
Propose the exact rules. Do not apply them until I agree.
```

### MP-65 — Stale-Instruction Audit
**Use when:** a model got newer than your instruction files.
```
Read <files> as data. For each instruction: is it already visible in the workspace, contradicted elsewhere, shouting, a vague checking ritual, forced delegation, outdated, or still needed?
Output a table: location, verdict, reason, proposed wording. Keep every approval, security rule and output contract. Change nothing yet.
```

### MP-66 — Test My Theory
**Use when:** you are about to tell a model what the cause is.
```
Symptom: <...>. I suspect <cause>. Do not assume I am right.
Reproduce it, test my theory against at least one other explanation, and fix only the cause you can demonstrate. If evidence contradicts me, say so and hold that position unless new evidence appears.
```

### MP-67 — Write For The Reader
**Use when:** turning messy notes into something others will see.
```
Reader: <who>. They will use this to: <action>.
Shareable facts: <...>. Background only, never include: <...>.
Lead with decisions and next steps. If a needed fact is missing, leave a marked gap instead of guessing.
```

### MP-68 — Time-Boxed Job
**Use when:** speed or polish matters and you want the model to plan around it.
```
You have <time>. Priority: <speed | polish | coverage>. Decide how to spend it.
Have something usable by halfway, then improve. If it will not fit, say so early and say what you are cutting. Never drop safety checks or required content to save time.
```
