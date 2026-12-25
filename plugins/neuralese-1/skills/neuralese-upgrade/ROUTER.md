# Router

Every file in this skill: what it holds, when it applies, and the order. Generated from `router-index.json`; edit that and run `scripts/build_router.py`.

## Contents
- Order of an upgrade
- File table

## Order of an upgrade
pipelines/modernize.md → target checks within each stage → domain research → embedded expert → improve → modernize → expand → optimize → test → review → deliver.

## File table
| File | What it says | Load when |
|---|---|---|
| `SKILL.md` | Entry point, rules and routing | Always first |
| `ROUTER.md` | This index | Finding a file |
| `router-index.json` | Source data for the router | Editing the router |
| `pipelines/upgrade-skill.md` | Seven-step upgrade of a skill or plugin | Target is a skill or plugin |
| `pipelines/upgrade-prompt.md` | Upgrade of prompts and instructions | Target is a prompt |
| `pipelines/upgrade-agent.md` | Upgrade of agent files, teams and runtime briefs | Target is an agent, or before dispatching workers |
| `pipelines/refresh-models.md` | Update the model notes | New model, or notes over 30 days old |
| `pipelines/final-review.md` | Independent review gate | Before delivering |
| `references/ambition.md` | How to make work more ambitious safely; levels 0 to 3 | Rewriting anything |
| `references/Ambitious Glossary.md` | 300 English and 15 Persian ambition phrases | Choosing wording; read by ambitious.py |
| `references/lens-prompt.md` | 12-point prompt scorecard | Diagnosing prompts |
| `references/lens-agent.md` | Agent, brief and team lens | Diagnosing agents |
| `references/anti-patterns.md` | 29 outdated or harmful patterns with exceptions | Diagnosing any target |
| `references/what-old-skills-lack.md` | What to add | Diagnosing any target |
| `references/evaluation.md` | Proving the upgrade is better | Testing |
| `references/security-intake.md` | Safety checks for untrusted packages | Target has scripts, hooks or unknown origin |
| `references/platforms.md` | Format limits and host differences | Packaging or host questions |
| `references/bilingual.md` | Persian and mixed-language handling | Persian or mixed text |
| `references/batch-and-resume.md` | Whole libraries, resuming, rollback | Many targets or long jobs |
| `references/sources.md` | Research sources | Checking a claim |
| `latest-models/_registry.json` | Active, omitted and excluded models | Every upgrade (date check) |
| `latest-models/claude-opus-5-6.md` | Claude Opus 5.6 notes | That model is in use |
| `latest-models/claude-sonnet-5-6.md` | Claude Sonnet 5.6 notes | That model is in use |
| `latest-models/gpt-6-3-astra.md` | GPT-6.3 Astra notes | That model is in use |
| `scripts/intake.py` | Safe copy and inventory | Upgrade step 1 |
| `scripts/scan.py` | Pattern and risk flags | Upgrade step 4 |
| `scripts/detectors.json` | Patterns used by scan.py | Tuning detection |
| `scripts/protect.py` | Protected-line extract and check | Steps 3 and 6 |
| `scripts/validate.py` | Structure, links, router and registry checks | Step 6 |
| `scripts/ambitious.py` | Adds a fitted quality bar to a prompt | Making a prompt more ambitious |
| `scripts/models.py` | 3 to 6 profile rotation | Refresh |
| `scripts/package.py` | Build and verify a ZIP | Delivery |
| `scripts/build_router.py` | Regenerate ROUTER.md | After adding files |
| `scripts/selftest.py` | Seeded tests of the scripts | After changing a script |
| `assets/templates/upgrade-report.md` | Report template | Delivery |
| `assets/templates/model-profile.md` | Model profile template | Refresh |
| `assets/templates/agent-brief.md` | Worker brief template | Dispatching agents |
| `agents/openai.yaml` | OpenAI host metadata | OpenAI packaging |
| `scripts/picks.json` | Hand-checked phrase pools for automatic picks | Tuning ambitious.py |
| `scripts/paths.py` | File and link guards | Reviewing local helpers |
| `scripts/compare.py` | Compare files and capabilities | Before release |
| `frameworks/control-selection.md` | Choose enforcement | Consequential actions |
| `frameworks/intent-contract.md` | Identify intent | Ambiguous requirements |
| `frameworks/upgrade-scorecard.md` | Score and select depth | Before and after the rewrite |
| `references/protected-contracts.md` | Protect requirements | Building a contract |
| `pipelines/upgrade-live.md` | Session-only upgrade | Applying an old skill once |
| `pipelines/modernize.md` | Twelve ordered stages for all targets | Every upgrade |
| `references/domain-research.md` | Field research, migrations and example selection | Before drafting |
| `references/expert-review.md` | Embedded expert controls and fault tests | Every upgrade |
| `assets/templates/expert-persona.md` | Adaptable practitioner instruction | During specialization |
| `assets/templates/evidence.json` | Fictional invoice evidence fixture | Building a ledger |
| `scripts/check_evidence.py` | Check coverage, provenance fields and duplicate entries | Before reporting a collection |
