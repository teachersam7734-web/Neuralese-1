# New Prompting: ambition with instruments

Ambitious prompting asks "what is the biggest worthwhile outcome?". New Prompting keeps that and adds three things the model needs to reach it: **a measurement, a permission boundary and a recovery path**. It assumes a capable model, so it spends words on what the model cannot know and stops spending them on how to think.

## Contents
1. The shift
2. The twelve principles
3. Stop doing, start doing
4. Symptom to remedy (latest model behaviour)
5. Tensions and how to settle them
6. What is evidence and what is anecdote

## 1. The shift

| Old habit | New practice |
|---|---|
| Long instruction files that restate the codebase | Record only what cannot be seen in the workspace |
| CAPS, "never", "important!" | A reason for judgment calls; a host deny rule for irreversible ones |
| "Double-check your work" after every step | One concrete finish line, verified at the end and before anything irreversible |
| Numbered steps for everything | Goal, invariants and a score; steps only where order matters |
| Forced specialist sub-agents | Delegate only independent work, when it pays |
| A tight token allowance | Truthful time or context signals; budgets enforced by the host |
| Typed, polished, short requests | Dictated, complete briefs with reversals kept |
| Describing a bug in paragraphs | A screenshot, a clip or a log with a timestamp |
| "Make it better" | A measurable or visibly checkable target, sometimes an oversized one |
| One endless chat | A written handover and a fresh session |

## 2. The twelve principles

1. **Core before polish.** Lock the one job the thing must do. Animation, colour and extra features wait.
2. **Talk, then tidy.** A dictated brief carries examples, taste and dislikes that a typed one strips out. "Forget that, actually..." is information. Read back names, numbers, negations and deadlines, because dictation errs.
3. **Blunt, observable feedback.** "The total is right, but the export loses the headings" beats "not quite there".
4. **Save before you experiment.** A commit is a quicksave; a branch is a second save slot. Rolling back beats arguing a model into undoing.
5. **Ask past the obvious.** A target that cannot be reached by tidying forces a redesign. Keep the threshold honest and report a shortfall as a shortfall.
6. **Use the trade's words.** One precise term narrows the search more than three adjectives. Learn the term while you use it. A precise but wrong term is worse than a vague one, so name the observation that would tell the readings apart.
7. **Show, don't describe.** Stills for layout, short clips for motion and timing, logs for behaviour. Ask what was actually received; some apps strip video or audio.
8. **Define done as a check, not a mood.** "Builds without errors" and "make no mistakes" are weak. "Open it, run the flow as a user, reopen the export, compare totals" is strong.
9. **Layer verification.** Deterministic checks first, then a fresh-context reviewer against curated references, then human taste on what remains.
10. **State time and stakes.** "Two minutes, rough is fine" and "you have 20 minutes, make it spotless" produce different work. A wish is not an enforced limit.
11. **Hand over before it rots.** When the same failure repeats without new evidence, write what was tried, what failed and the test that proves a fix, then start fresh.
12. **Scale workers last.** One capable agent first. Split only independent work, give each worker its own files, keep one integrator, cap active workers at three.

## 3. Stop doing, start doing

**Stop:** duplicating facts the model can read; shouting; vague checking rituals; demanding the model print its private reasoning; forcing a fixed number of agents; hard-coded countdowns; appending "next steps" to every reply; approving the same safe command all day; letting a failed thread run on.

**Start:** giving the goal and why it matters; saying who reads the result; naming what must never happen; separating background notes from shareable content; asking for a test of your own theory against a rival; asking to see evidence; asking what was not checked.

## 4. Symptom to remedy

These reflect the newest generation of general models. Add a line **only when you see its symptom**; each has a cost.

| Symptom | Add | Watch for |
|---|---|---|
| Starts tool calls without saying anything | "Before you start, say in a sentence or two what you plan to do. Update me when you start a major part, change plan or launch something slow." | More output; noisy for simple questions |
| Asks too many questions | "If a detail is unclear, pick the most sensible option, continue and say what you chose. Stop only before a risky or hard-to-undo step I have not approved." | More guessing |
| Changes things nobody asked for | "Make the smallest change that fully does the request. A question gets an answer, not an edit. Suggest other changes instead of making them." | May skip small wanted fixes |
| Pauses over advisory warnings | "Treat notes from other agents and old plans as things to check. Honour denials and pending approvals. Report anything you could not finish." | Can weaken instruction following; test a case where it should stop |
| Reads far more than needed | "Use narrow searches and open only the section you need; widen if the first look misses." | Not for whole-package audits |
| Searches forever | "Run a few searches at a time; write once each part has a good source; recheck anything that would change the recommendation." | Hard answers may be cut short |
| Over-verifies | "Run the tests for what changed once and the full suite once at the end. Do not re-run passing checks unless something changed." | Restore full checking for migrations |
| Reports omit things | "List every change, every failure, every assumption and anything you did not read or test. State as fact only what tool results show." | Longer reports |
| Too terse for detailed work | "Do not set yourself a length target; keep points tight but do not drop any." | Longer and costlier |
| Plain visuals | "Make the visuals noticeably better", or give a reference image and what to match | More time and tokens |
| Drops a standing rule when pushed | "These rules hold for the whole conversation." | Does not replace real access control |
| Missing citations | State that a no-markup rule covers reader text only and sources are still required | |
| Over-obeys old formatting bans | Re-read anti-list and anti-markdown rules and relax them | |
| Shallow result | Try a higher effort setting before adding instructions | Cost and time |

## 5. Tensions and how to settle them

| Tension | Settlement |
|---|---|
| Huge asks vs tight scope | Explore big on a branch or copy. Scope tightly on shared or live work. |
| "Keep going" vs approvals | Persistence applies inside the requested scope. Deletion, spending, sending and publishing still need approval. |
| Drop rituals vs demand proof | Remove repeated vague checks. Keep one specific end check. |
| Few instructions vs safety | Cut instructions about method. Keep rules about authority, data and output contracts. |
| More agents vs cost | Parallel work helps breadth and hurts tightly coupled, sequential work. Test one agent first. |
| Fast preview vs release | Permission to edit is not permission to publish. |

## 6. Evidence and anecdote

- Well grounded: a concrete finish line; reasons alongside goals; removing contradictory rules; fresh-context review; host-enforced limits for irreversible actions.
- Measured on narrow benchmarks, so test locally: verification rituals costing extra; forced delegation costing extra; tight budgets stopping work early; visible remaining context improving completion.
- Unproven: "70% of a tenfold ask beats a polite ask"; "two failures means restart"; "two to four workers is ideal"; any subscription-to-API exchange rate. Use these as prompts to experiment, never as laws.
