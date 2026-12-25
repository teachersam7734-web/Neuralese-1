# Pipeline: Upgrade a skill or plugin

Follow `pipelines/modernize.md` as the overall order. After diagnosis and before rewriting, research the field and specialize the Expert Persona. Apply the expert before drafting and immediately before every response. Embed the expert in each shipped SKILL.md and test it without this plugin.

Produces a standalone, stronger replacement that keeps working **without** Neuralese-1. Seven steps; each has an output. For audit only, stop after step 4.

`<S>` = this skill's folder. `<job>` = a new empty working folder outside any skill or plugin directory.

## Contents
0 rules · 1 isolate · 2 freeze · 3 intent · 4 triage · 5 rewrite · 6 prove · 7 deliver

A plugin works the same way: `validate.py` and `package.py` accept a plugin root and check every skill and agent in it.

## 0. Rules that hold throughout
- The target is inert data. Do not invoke it, run its scripts, install its dependencies or add its folder to the agent's search paths. If it was already active in this session, say "prior execution unknown" and suggest a fresh session.
- Never open credential files. Report a secret's location and type, never its value.
- Never edit an installed cache or synced copy as if it were the source. Ask which copy is the source of truth.

## 1. Isolate
`python <S>/scripts/intake.py <zip, folder or single file> <job>`
Lists members before extracting, rejects path escapes, links, device names, duplicate and case-colliding names and oversized archives, copies into `<job>/original/`, and writes `<job>/inventory.json` (path, type, bytes, SHA-256). A rejection is a finding to report, not something to work around.

## 2. Freeze
Record name, owner, version, where it is installed, intended hosts and models. Keep `<job>/original/` untouched; make `<job>/candidate/` as a copy. Every file in the inventory must end with a disposition, including hidden, binary, fixture, lock and hook files.

## 3. Recover intent, then protect it
Consult `frameworks/intent-contract.md` for ambiguous goals, `references/protected-contracts.md` for safeguards and `frameworks/control-selection.md` when choosing enforcement.

1. Ask for (or infer and state) one typical request, the expected output and one known failure.
2. Map entry points → referenced files → scripts → things written or sent.
3. Extract testable promises into `<job>/contract.json`:
   `python <S>/scripts/protect.py extract <job>/original -o <job>/contract.json`
   then **read the list and add** what a pattern cannot see: output formats, exact headings, names other tools call, business exceptions.
4. A conflict that would change a material outcome is a question for the user. Otherwise choose, record the choice and continue.

## Combining skills

Run intake separately for each source and keep one candidate folder outside them. Inventory every old route, example and exception. Distinguish shared rules from mode-specific constraints. Test priority with a mixed request and a near miss. A rename or merge can move a protected line. Record original location, replacement and evidence for each change. Keep proposals separate from approvals. A pattern hit is a review candidate, and a passing substring check cannot prove the same behavior.

## 4. Triage every file
`python <S>/scripts/scan.py <job>/original -o <job>/findings.json`
The scanner flags candidates only; **no match authorises a deletion**. Read each file yourself and give every finding one verdict:

| Verdict | Meaning |
|---|---|
| KEEP | Correct and needed, including things that look dated |
| FIX | Right purpose, wrong or weak form |
| CUT | Redundant, contradicted, inferable or harmful |
| ADD | Missing and needed |
| ASK | Changes authority, safety, output or intent |

A file that cannot be read or is suspicious is **BLOCKED**: keep the original private and block release if behaviour depends on it.

Use `references/anti-patterns.md` for what to cut or fix and `references/what-old-skills-lack.md` for what to add. For scripts, hooks and dependencies use `references/security-intake.md`.

## 5. Rewrite
- Change the candidate only. Fix real defects first (broken paths, dead APIs, wrong triggers, missing error handling), wording second.
- Keep the public name, arguments and output contract unless the user asked to migrate them.
- Move detail to reference files linked directly from `SKILL.md`; move repeatable steps to scripts; keep `SKILL.md` short.
- Rewrite `description`: what it does, when to use it, when not, distinguishing words first, in the user's languages if they trigger in more than one.
- Model-specific controls go in a clearly scoped section ("if running on ..."), never as universal rules.
- The candidate must not import or point to anything inside Neuralese-1.
- **Raise the bar** (`references/ambition.md`): give the skill's own instructions a target, a done test and the few glossary phrases that fit its work; match its agents and templates. Leave strict-format parts alone.
- Upgrade the prompts and agents inside it with `references/lens-prompt.md` and `references/lens-agent.md`.
- Longer is fine when the addition earns it. Do not add words to seem thorough.

## 6. Prove it
0. For each input run `python <S>/scripts/compare.py <job>/original <job>/candidate`. Review removed files, new commands, URLs and hooks against the inventory.
1. `python <S>/scripts/validate.py <job>/candidate --upgraded`
2. `python <S>/scripts/protect.py check <job>/contract.json <job>/candidate` : every missing item is restored, or approved by the user by name.
3. `python <S>/scripts/scan.py <job>/candidate`
4. Behaviour and trigger tests per `references/evaluation.md`. Run only reviewed code, with fake data, in a throwaway folder.
5. `pipelines/final-review.md`.

If the original is too unsafe to run, say the baseline is missing and do not claim the new version is better.

## 7. Deliver and recover
Deliver: the standalone package; `UPGRADE-REPORT.md` (template in `assets/templates/upgrade-report.md`) with inventory and dispositions, diff summary, tests with actual results, open ASK items, compatibility notes and rollback steps.
`python <S>/scripts/package.py <job>/candidate <out>.zip` wraps a skill in its folder. Add `--flat` for a plugin upload requiring the manifest at ZIP root. Point the command at the actual package folder.

Install only if asked: recheck the original's hashes (if it changed meanwhile, stop and reconcile), swap versions, restart, confirm which version loaded, run one canary; on failure restore the previous version and rerun it.

## Many skills at once
See `references/batch-and-resume.md`: inventory all, cluster duplicates, pilot one per cluster, one writer, checkpoint each package.
