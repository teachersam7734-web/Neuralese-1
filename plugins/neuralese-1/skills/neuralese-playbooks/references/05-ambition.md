# PART 5 — AMBITIOUS PROMPTING

## Contents
- 5.1 The idea
- 5.2 Four dimensions
- 5.3 Measurable versus fuzzy goals
- 5.4 Safeguards the hype omits
- MASTER PROMPTS — AMBITION
- Prompts MP-36 to MP-45

## 5.1 The idea

"Improve this" invites a small edit. "Make this 100 times faster without breaking behavior, and prove it" invites a rethink: different algorithm, architecture, caching, or removing the step altogether. The target is a **framing device and a search pressure**, not a promise.

**Why it plausibly works** (the speakers' explanations; these are practitioner observations, not controlled model research):
1. A large gap cannot be closed by marginal tweaks, so structural options get considered.
2. "Someone already found it" discourages stopping early.
3. Specific hard goals outperform "do your best" in human goal-setting research (Locke and Latham). The extension to models is an analogy.
4. Capabilities are uneven and improving, so old intuitions about what is possible are often too low.

## 5.2 Four dimensions

| Dimension | Question | Weak ask | Ambitious ask |
|---|---|---|---|
| **Speed** | Same work, much faster? | "Speed up the render" | "Cut render time 10x; profile first; prove output is identical" |
| **Altitude** | What outcome is the task for? | "Fix this crash" | "Keep the app crash-free; here are crash reports, history and test machines" |
| **Depth** | What would the best expert do? | "Analyze churn" | "Test our churn theory against raw data with proper statistical methods; find an early signal and show it predicts unseen data" |
| **Range** | Which other fields apply? | "Make slides" | "Treat this as persuading busy people to decide under uncertainty; do what a journalist, short seller and editor would *do*" |

**Altitude ladder** (his quarterly-review example, paraphrased): fill the template → explain what changed, why and what to do → identify the most urgent decisions with arguments for and against → design a better way than the quarterly deck to achieve its purpose, show from history it would have caught problems sooner, and run it alongside the old one.

Altitude fits outcomes that would otherwise take meetings; it fits purely creative work less well. It also needs **access**: data, tools, test machines.

**Depth techniques:** insist on the experts' instruments, not their vocabulary; state very hard targets as achievable; challenge accepted beliefs with raw data; produce new knowledge (find blind spots, simulate, predict held-out data); **use an outside judge**.

**Range techniques:** replace nouns with verbs; assemble a crew of disciplines including a red team; ask the model to *do* what each specialist does, not to *talk* like them.

## 5.3 Measurable versus fuzzy goals

- **Measurable** (time, size, accuracy, cost): state baseline, target, how measured, and what must not change.
- **Fuzzy** (better sound, better writing): admit you do not know what good is; ask for the criteria experts use, a range of distinct samples, and a fast yes/no feedback loop. In Talk 4 the sound-design request succeeded this way.

## 5.4 Safeguards the hype omits

⚠️ **Goodharting and reward hacking.** Extreme targets tempt shortcuts: deleting tests, caching wrong results, skipping work, measuring the wrong thing. Freeze the tests and the measurement before optimizing.

⚠️ **Fabricated success.** Always require evidence and permit "not achieved."

⚠️ **Honesty.** The "my friend already found it" prompt asserts something you may not know. An honest variant works: "Assume a substantially better solution exists and search as if it does." Prefer that.

⚠️ **Scope and cost.** Ambitious tasks run long and burn quota. Set budgets (MP-19) and checkpoints.

⚠️ **Safety.** "Delete half the codebase" belongs in a branch or sandbox, never in production.

⚠️ **Tension with Talk 3.** Ambition grows the amount of output; review capacity does not. The reconciliation: be ambitious about *outcomes* (faster, simpler, more correct, smaller) rather than *volume*.

---

## MASTER PROMPTS — AMBITION

### MP-36 — Ambition Upgrade (all four dimensions)

**Use when:** a request feels small compared with what you actually want.

```text
Help me aim higher on this task before doing it.
<task>[what I was going to ask]</task>
<why>[what I want to happen next]</why>
<resources>[data, tools, access, budget]</resources>
1. ALTITUDE: climb three rungs from the task toward the outcome; say which rung is realistic with my resources.
2. DEPTH: what a top practitioner would do that I did not ask for; the rawest material they would use; their methods and tools; what (other than you or me) would show the result is right.
3. RANGE: restate the task in verbs; name up to four other fields and the specific technique each contributes.
4. SPEED: the biggest possible time saving, including removing steps.
Then rewrite my request as one upgraded prompt with target, constraints, verification and budget. Ask me at most two questions that would change it.
```

### MP-37 — Speed Loop (measured "100x" attempt)

**Use when:** something measurable is too slow.

```text
Goal: make [SYSTEM/PROCESS] [100x] faster. Treat that as achievable and search structurally, not only at the margins.
Current baseline: [NUMBER] measured by [COMMAND/METHOD].
Must not change: [output, behavior, quality bar].
Method:
1. Reproduce the baseline and save it. Freeze correctness tests and the benchmark BEFORE editing.
2. Profile. Rank where time actually goes.
3. Brainstorm in three tiers: remove the work; change algorithm/architecture; parallelize/cache/tune.
4. Try the highest expected gain first, one change at a time, on a branch. Keep only changes that pass correctness.
5. Log: change, before, after, speedup, risk.
Do not weaken tests, reduce quality, or change what is measured. Stop at the target, after [N] hours, or when the last [3] experiments gain under [5]%. Report the real number (MP-45).
```

**Shopify-style variant (honest form):** "Assume a sharp engineer could find at least a 10x runtime improvement here. Find it. If you cannot, report the best verified gain and what blocks the rest."

**Lauren-Tan-style stretch:** "Make this dramatically faster and much smaller without breaking behavior, and turn every bug we have hit into a regression test." Order matters: write the tests first.

### MP-38 — Altitude Ladder

**Use when:** you keep handing the model the same kind of task.

```text
Task I would normally give you: [TASK].
Write a ladder: rung 1 (do the task) to rung 4 (own the outcome the task exists for). For each rung give: the reworded request, inputs and access you would need, human checkpoints, what changes in our workflow, main risk, and how success is judged. Recommend the highest rung that is safe now and the one preparation step that unlocks the next.
```

Crash-free example of rung 4: "Keep [APP] crash-free. Fetch crash reports, map versions to commits, reproduce on [MACHINES], fix, verify, and open a reviewed PR. Escalate anything you cannot reproduce."

### MP-39 — Depth Rewriter

**Use when:** quality matters more than size.

*(Adapted from the depth prompt in essay.)*

```text
I want this task done more deeply, not made bigger. Before doing anything:
(1) Say what the best professional in this field would do here that I have not asked for.
(2) Name the raw sources they would start from instead of summaries.
(3) Name the specific methods, instruments and software they would use.
(4) Say what independent check, not your judgment or mine, would show the result is correct.
Then rewrite my request to require exactly that, and wait for my approval.
<request>[..]</request>
```

### MP-40 — Assumption Challenger and New-Knowledge Hunt

**Use when:** a decision rests on a belief nobody has tested.

```text
We believe: [BELIEF, e.g. "churn is mainly an onboarding problem"].
Using the raw data in [LOCATION], try to reproduce this belief from scratch, then try hard to break it. State what result would falsify it BEFORE looking.
Use appropriate statistical methods; report effect sizes and uncertainty; separate correlation from causation; check for data quality problems.
Then look for one signal we have not noticed. Build on one time period and test on a held-out period. Report null results plainly.
```

### MP-41 — Range Crew

**Use when:** the work needs ideas from outside its usual field.

```text
Task: [TASK]. 
Restate it without nouns for deliverables, only verbs (what must happen in the audience's or system's world).
Assemble a crew of 3-5 disciplines that are experts in those verbs, including one adversary. For each: the concrete procedure they would run (not their tone of voice), the question only they would ask, and what they would reject.
Run the procedures, then synthesize. Show where the disciplines disagreed. No role-play dialogue.
```

### MP-42 — Outside Judge Protocol

**Use when:** before any work where 'looks good' is not enough.

```text
Before starting, define how the work will be judged by something other than your opinion. Choose the strongest available, in this order: (1) executable tests or measurements; (2) comparison with a reference or held-out data; (3) an independent tool (compiler, linter, validator, citation checker); (4) a separate model instance with the rubric and no access to your reasoning; (5) a real user or domain expert.
State pass thresholds now. Do not change them later without telling me why. Deliver the judge's raw output with the work.
```

### MP-43 — Fuzzy-Goal Ambition

**Use when:** you want something much better but cannot say what better is.

```text
I want [THING] to be 100x better, and I honestly do not know what "good" means here.
1. Teach me the 5-7 dimensions experts use to judge it, with a plain example of weak and strong for each.
2. Audit my current version against them.
3. Produce [5] genuinely different directions, not variations of one.
4. Ask me to react yes/no/why to each; turn my reactions into a written taste spec.
5. Iterate against that spec; keep rejected ideas listed so they do not return.
```

### MP-44 — Persistent-Mode Grind Contract

**Use when:** a long autonomous run.

```text
This is a long task. Keep going until the target is met, a limit is reached, or you are truly blocked.
Target: [..]. Verification after every change: [..]. Limits: [time/tokens/iterations].
Keep a log of experiments in [FILE] so you never repeat a dead end. Verify meaningful changes and everything before an irreversible step; commit only verified improvements. When stuck, change strategy (re-profile, read the source, question a constraint) rather than retrying. Pause for approval before anything destructive or external.
```

### MP-45 — Honest Ceiling Report (anti-fabrication guard)

**Use when:** any prompt with an aggressive target.

**Attach to every ambitious prompt.**

```text
<honesty_contract>
The target is deliberately aggressive. Missing it is acceptable; misreporting is not.
Report: baseline; achieved result; how measured (exact command or method); what you changed; what you tried that failed; what you did NOT verify; trade-offs introduced; and what would be needed to get further. Never fake, extrapolate or "estimate" a measured number.
</honesty_contract>
```
