# Making it More Ambitious

"Improve this" invites a small edit. "Make this load in under one second without changing behaviour, and prove it" invites a rethink. Ambition is a search pressure with a finish line, not louder wording.

## The recipe, in order of effect
1. **A target that cannot be reached by small tweaks.** Number, standard or experience, with the current baseline.
2. **A way to tell.** Tests, a measurement, a reference to match, a reader who must be able to act.
3. **Four dimensions.** Choose the ones that fit:
   | Dimension | Question | Weak → ambitious |
   |---|---|---|
   | Speed/size | Same work, far cheaper? | "Speed up the render" → "Cut render time tenfold; profile first; prove identical output" |
   | Altitude | What is the task really for? | "Fix this crash" → "Keep the app crash-free; here are the reports and history" |
   | Depth | What would the best expert *do*? | "Analyse churn" → "Test our churn theory on raw data; find an early signal and show it predicts unseen cases" |
   | Range | Which other fields help? | "Make slides" → "Get busy people to decide; do what a journalist, a sceptic and an editor would do" |
4. **Room and means.** The data, tools, files and time needed; freedom of method.
5. **Phrases.** One or two from `Ambitious Glossary.md` that name the level you want.
6. **Scope and honesty.** What must not change; "not achieved" is an allowed answer.

## Altitude ladder
Fill the template → explain what changed, why and what to do → name the most urgent decisions with both sides → design a better way to reach the purpose and show it would have worked. Climb only as far as the request and the access allow.

## Fuzzy goals
When nobody can define "good": ask for the criteria experts use, several clearly different samples, and quick yes/no feedback.

## Match the level to the job
| Level | When | What goes in |
|---|---|---|
| 0 | Lookup, classification, extraction, strict format, exact replication | Nothing. Precision only |
| 1 | Small, well-bounded change | One verification line |
| 2 (default) | Normal creation or improvement | Done test, effort, completeness, one domain phrase, proof, scope |
| 3 | Flagship work with time and budget | All of 2 plus quality bar, depth, alternatives, persistence, outside judge |

## Guardrails
- **Reward hacking:** freeze tests and measurement before optimising.
- **Invented success:** require evidence.
- **False premises:** write "assume a much better solution exists and search as if it does", not "someone already did it".
- **Scope and cost:** set a budget and checkpoints. Be ambitious about outcomes (faster, simpler, more correct), not volume.
- **Destructive moves** happen on a branch or copy.
- Never add ambition to approval, safety or permission text.

## Script
`python scripts/ambitious.py prompt.txt --level 2` appends a quality bar and leaves the original text as written. `--candidates 8` lists ranked phrases; **you** pick the ones that truly fit, and add the concrete target the script cannot know.
