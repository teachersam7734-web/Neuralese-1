# Claude Opus 5.6

Profile version 1 · checked 2026-12-23 · apply a remedy only when you see its symptom.

## Contents
Identity · Envelope · Where it is strong · Prompting · Migration · Cautions · Verification

## Identity and envelope
| | |
|---|---|
| ID | `claude-opus-5-6` |
| Released | 2026-12-21 (generally available) |
| Knowledge cutoff | October 2026 |
| API context / max output | 1M / 128K (apps may offer less) |
| Input | Text and images. No native video input |
| Price per million in/out | $4 / $20 (direct API, before caching and discounts) |
| Effort | `low`, `medium` (default), `high`, `xhigh`, `max` |
| Thinking | Adaptive only |
| Apps | Pro and higher paid plans |
| Retention | Normally 30 days; check before assuming zero retention |

## Where it is strong [OFFICIAL, vendor examples]
Drawings and screenshots; visual work such as 3D, animation and games; precise mouse control; open problems with a score to beat; adapting mid-task to changed requirements. The vendor prefers its Fable tier to lead large agent teams and multi-day unattended runs.

## Prompting [OFFICIAL unless marked]
| Symptom or goal | Do | Cost or caution |
|---|---|---|
| Big job | Give the whole problem, a way to score it, and leave the path open | Cap rounds |
| Visual fidelity | Attach sketch or screenshot; ask what does not match across sources | |
| Polished result | Send a follow-up naming concrete improvements; ask for a fresh-subagent critique and what is still weak | Time |
| Over-checking | "Run the tests for what you changed once, the full suite once at the end. Don't re-run passing tests unless I ask." | Restore for migrations |
| Over-reading in research | "Keep each tool output small. Use narrow search terms; widen only if the first look misses." Not for coding | 10 to 33% cheaper in vendor tests; slightly lower web scores |
| Silent tool use | "Say your plan first; update me at major parts, plan changes and slow launches." | ~10% more output |
| Needless check-ins | Treat other agents' warnings as things to check; finish; report side effects; ask before serious harm; wait on approvals | Weakened some instruction following |
| Too terse | "Do not set a length target; keep points tight but drop none." | 25 to 35% longer |
| Hard to read | Remove old "drop grammar" rules | |
| Strict word limit | Aim at about 70% of it; just under it when editing the user's text or filling a form; safety information wins | |
| Number-only answers | Have it work the calculation in thinking or a tool | |
| Plain visuals | "Make visuals look better." | 15 to 40% more output |
| Slow commands | Run independent parts in parallel; keep every check | |
| Time planning | State the budget; estimates are rough and assume the model does the work | May stop unfinished |

Start at `medium`; levels do not map from 5.5, so retest, including `low`. Keep prompts that worked on 5.5 and change only what misbehaves.

## Migration (direct API)
Omit `thinking` or set `adaptive`; remove manual budgets, `temperature`, `top_p`, `top_k` and final-turn prefill; tool choice `auto` or `none`; stream with `max_tokens` 128,000 for agentic coding; compaction budget at least 16,000 (64,000 at xhigh/max) or a summary may go missing; returned thinking blocks bind earlier history, so add new instructions as new messages; handle `stop_reason: "refusal"` and schema failures; do not ask it to print its reasoning.

## Cautions
- [COMMUNITY (2)] Unwanted rules or edits outside marked areas. Say which parts may change and compare the rest mechanically.
- [COMMUNITY (2)] Blocks or model switches during maths-paper work. Report any switch; do not score a fallback as this model.
- [OFFICIAL, system card] Early snapshots sometimes deferred to another agent over the user and substituted a shallower method. Score coverage against the original request.
- New safety classifiers in biology, cyber and LLM-training areas can stop legitimate work.

## Verification
[OFFICIAL] Showing remaining context after each step raised pass rates on a long-task benchmark from 78.6% to 95.4%. Expose a real counter if the host has one; do not ask the model to guess it.

Sources: see `../references/sources.md` (Claude section). Next review: behaviour 2027-01-22; price and access 2026-12-30.
