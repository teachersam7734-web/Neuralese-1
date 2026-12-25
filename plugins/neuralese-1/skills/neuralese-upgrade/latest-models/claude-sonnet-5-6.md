# Claude Sonnet 5.6

Profile version 1 · checked 2026-12-23 · run existing prompts first; add text only for a symptom you see.

## Contents
Identity · Envelope · Prompting · Long tasks · Migration · Cautions

## Identity and envelope
| | |
|---|---|
| ID | `claude-sonnet-5-6` |
| Released | 2026-12-21 (generally available) |
| Knowledge cutoff | October 2026 |
| API context / max output | 1M / 128K; combined chat/Cowork accounts 500K |
| Input | Text and images. No native video input |
| Price per million in/out | $2 / $10 |
| Effort | `low`, `medium` (default), `high`, `xhigh`, `max` (5.5 defaulted to `high`) |
| Thinking | Adaptive only |
| Apps | Free default and all paid plans |

More thorough than 5.5 and can cost more. `low` often still beats 5.5. Try `max` last. Thinking counts toward `max_tokens`, so `max` can return an empty answer; long coding can hit limits at `high`.

## Prompting [OFFICIAL unless marked]
| Symptom | Add | Caution |
|---|---|---|
| Asks too much | "Finish the whole task. If a detail is unclear, choose sensibly, say what you chose. Stop only before a risky or irreversible step I haven't approved." | Guesses more |
| Unrequested changes or messages | "Make the smallest change that does the request. A question gets an answer, not an edit. Suggest other changes." | May skip wanted fixes |
| Endless web research | "Run a few searches at a time; write once each part has a good source." | Raise effort when answers are hard to find |
| Stops early | Raise effort; remove time limits | |
| Silent before tools | "Before your first tool call, say one short sentence about what you're looking for." | |
| Thin final reports | "Mention every change, failure, assumption and anything unread or untested. State as fact only what tool results show." | 20 to 25% longer |
| Too slow with much thinking | `low` effort; ask for minimal thinking but keep multi-step arithmetic | Accuracy drops on logic and strict formats |
| Drops rules under pushback | State that system rules hold for the whole conversation | ~60% → ~90% adherence in vendor test |
| Citations vanish | After a "no markup" rule: "This covers reader text; still cite with the given format." | |
| Too little formatting | Re-read old anti-markdown rules; it follows them very closely | |
| Slow web-page edits | Publish to a private preview, then check only what changed | About 1 in 10 needed republishing; never for spreadsheets or contracts; editing permission is not release permission |
| Computer use pauses | Batch predictable actions when the app responds instantly | Not where screens load slowly |

## Long tasks
Use compaction rather than clearing tool results. For code, ask the summary to keep every file path and what was decided for each. A different prompt keeps early facts better but can lose paths and leak confidential text; keep summaries private. With a memory tool: record each state-changing action and its result before the next call, and check before repeating.

## Migration (direct API)
Omit `thinking` or `adaptive`; start old thinking-off workloads at `low`; remove sampling parameters and prefill; tool choice `auto`/`none`; use supported tool-removal events; handle refusals; remove "show your reasoning" instructions.

## Cautions
- [COMMUNITY (1)] One game developer's repeated runs cost several times more than on 5.5; the vendor saw about 10% more at coding defaults. Measure your own.
- [THIRD-PARTY] One export test dropped a contact and miscounted on one of two runs. Reparse exports and compare keys.
- [THIRD-PARTY] A blanket brevity rule lowered a measured score (80.2% → 67.7%).
- [THIRD-PARTY] A flat "never edit tests" rule blocked all legitimate repairs of stale tests in one study. Say instead: never weaken a check to pass; if a test conflicts with the specification, report it first.
- [OFFICIAL, system card] Remaining-context display raised long-task pass rates from 80.5% to 92.6%. Injection attempts without product protections succeeded 20.1% of the time, so keep fetched text away from writes.

Sources: `../references/sources.md`. Next review: behaviour 2027-01-22; price and access 2026-12-30.
