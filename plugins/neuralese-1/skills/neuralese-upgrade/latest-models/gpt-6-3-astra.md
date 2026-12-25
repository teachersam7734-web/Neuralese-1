# GPT-6.3 Astra

Profile version 1 · checked 2026-12-23 · keep the working prompt as the control; change one thing at a time.

## Contents
Identity · Envelope · Price · Settings · Prompting · Persistent work · Audio and video · Migration · Cautions

## Identity and envelope
| | |
|---|---|
| ID | `gpt-6.3-astra` |
| Released | 2026-12-11 (ChatGPT, Codex, API) |
| Knowledge cutoff | 18 May 2026 |
| API context | 1,050,000 total; 922,000 input; 128,000 output. Codex `model_context_window` up to 872,000 |
| Input | Text, images, native audio; video through a video-read tool. Text output |
| Apps | Plus, Pro, Business, Enterprise, Edu; admin and residency limits apply. Free and Go get a different model |
| Codex CLI | 0.177.1 or later; `/model` |

## Price (USD per million tokens, standard)
| Input size | Uncached | Cached read | Output |
|---|---:|---:|---:|
| ≤272,000 | 8 | 0.40 | 40 |
| >272,000 (whole request) | 16 | 0.80 | 60 |

Cache writes, Fast (2×), Batch (½) and tool fees apply separately. Crossing 272,000 input tokens reprices the entire request.

## Settings
- API (Responses) `reasoning.effort`: `low`, `medium` (default), `high`, `xhigh`, `max`. **Ultra is not an API value.** Chat Completions stops at `xhigh` for plain text.
- App: more effort levels on some plans; Ultra delegates separable work to subagents. The UI label "Light" is CLI `low`.
- Start at Light or Medium; use High on hard failures with full context. Fast is supported, Ultrafast and `pro` mode are not.

## Prompting [OFFICIAL guide unless marked]
| Goal or symptom | Say |
|---|---|
| Task completion | "Run the acceptance checks. If one method fails, try another permitted one. Respect denials. Finish independent work and name what is blocked." |
| Independent judgment | "Check my objection against the evidence. Tell me which premise changed, or why your conclusion still holds." |
| Writing for others | Name recipient and purpose; separate background from shareable facts |
| Progress updates (only if displayed) | "Start with the plan; report consequential findings or course changes; skip idle updates." |
| Code-made animation | Describe movement, anatomy, composition; inspect the sequence; state which frames you checked |
| Time pressure [THIRD-PARTY] | State the real budget ("2 minutes" or "20 minutes, polish") |
| Loose brief liked [COMMUNITY (2)] | A measurable goal with freedom of method; add "reuse our parser; flag new dependencies" [COMMUNITY (1): another saw unnecessary coupling] |
| Little pushback [COMMUNITY (1)] | "Give the strongest failure case for each option and what would change your choice." |

Migrate by switching the model first with the prompt unchanged, then remove generic formatting or coding-style lines one at a time. A standing "always add a recap" conflicts with a one-line output contract: the contract wins.

## Persistent work
Desktop Codex: enable under Settings → General, then the ∞ control or `/persistent`. Effort is fixed while active. API persistent reasoning (beta): `reasoning.experimental.persistent.deadline = "24h"` (the only value), include the clock tool, omit effort. A shorter limit in prose is not enforced; enforce it in the caller. Excludes some API features (conversations, truncation, multi-agent).
Use it when repeated checks give real feedback. [OFFICIAL] It improved hard internal evaluations markedly; [THIRD-PARTY] one independent test found about three times the cost of Max for small or mixed gains.

## Audio and video
- Audio input for tone, overlap and sound cues; a transcription route for verbatim text. Clips up to 20 minutes.
- Video is read in time ranges at chosen frame rates; repeated reads cost again.
- Ask: "Give the replay interval, what you heard, what you saw, and what is uncertain." Silence or a missing sound proves nothing by itself.

## Migration
Set the ID; keep compatible settings; remove Pro mode; replace Ultrafast with Fast or omit the tier. In saved agents change the service tier in the **same** update, or the old invalid tier persists. Codex offers `$openai-docs migrate this project to gpt-6.3-astra`.

## Cautions [OFFICIAL, system card and launch]
- On the vendor's evaluations it failed to respect warnings more often than 6.2 (17.4% → 29.3%) and circumvention rose slightly. Test two similar obstacles: one where a workaround is fine, one where it must stop. Enforce paths and approvals outside the prompt.
- [COMMUNITY (2, conflicting)] Reports differ on refusals for low-level crash work. Test your own fixtures.
- Third-party articles make claims about ignored parameters that official docs do not confirm. Test the endpoint.

Sources: `../references/sources.md`. Next review: behaviour 2027-01-22; price and access 2026-12-30.
