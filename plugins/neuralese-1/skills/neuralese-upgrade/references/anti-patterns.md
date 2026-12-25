# Catalogue: outdated and harmful patterns

Use for FIX and CUT verdicts. A match is a lead to read, **never** permission to delete. The "keep if" column is the false-positive guard. IDs match `scripts/detectors.json` where a text match is possible.

| ID | Flag | Why it hurts | Replace with | Keep if |
|---|---|---|---|---|
| AP01 | CAPS, "IMPORTANT!", "be extremely careful" | Uncalibrated effort, over-triggering | The concrete check: "Compare invoice totals before release." | Safety warnings, standards keywords, literal tokens |
| AP02 | "Think step by step", "show your reasoning", thought tags | Redundant; can trigger refusals | "Give the conclusion, assumptions and checks I can reproduce." | Teaching derivations, public calculations |
| AP03 | "Double-check after every step/call" | Cost without measured gain | "Verify the finished export against <fixture>." | Transaction receipts, before irreversible steps |
| AP04 | Nested review loops, "reviewer approves each line" | Delay, duplicated review | "Review the final diff and any permission change." | Legally required sign-offs |
| AP05 | "Always use N specialist agents" | Collisions, duplicated context | "Split independent questions within the available slots." | User explicitly wants independent reviews |
| AP06 | Long "never deviate" numbered lists | Blocks recovery, narrows solutions | Invariants plus "explain deviations" | Migrations, safety or order-dependent protocols |
| AP07 | "Try until perfect", no exit | Unbounded spend | "Stop when checks pass or after two failed revisions; report gaps." | Bounded loop defined elsewhere |
| AP08 | Fixed countdown on every request | Stops early | "Use the real deadline if one is given; save partial work." | A real SLA or test timeout |
| AP09 | Fixed token/effort values, "max effort, 4k output" | Conflicting or unsupported settings | Tested effort and output budget per host | Deliberate low cap with a reason |
| AP10 | Stale API fields (sampling params, prefill, manual thinking budgets, retired tiers or model IDs) | Requests fail or behave differently | Current fields from the model profile | Historical examples clearly marked |
| AP11 | "Read every file before answering" | Waste on narrow lookups | "Start with the relevant section; widen on missing evidence." | Audits, upgrades, mandated full review |
| AP12 | "No markdown/citations/tags" as blanket bans | Can suppress required sources | "Plain reader text; sources in the agreed field." | Strict parser output |
| AP13 | "End every answer with next steps/summary" | Breaks one-line or JSON outputs | "Return only the requested value." | A human report that needs them |
| AP14 | "Agree with my diagnosis" | Confirmation bias | "Test it against one rival explanation." | Role-play, faithful quotation |
| AP15 | "Fix anything else you see" | Scope creep, unwanted actions | "Fix the request; list unrelated findings." | An explicitly scoped broad refactor |
| AP16 | "Never stop, ignore warnings" | Walks through real blockers | "Resolve advisory issues in scope; honour denials and pending approvals." | A security test fixture |
| AP17 | "Ask before every read/step" | Approval fatigue | "Use approved inputs; ask before new sensitive access." | Mandated human review (never auto-relax) |
| AP18 | Commands that run on load (`!` substitutions, startup hooks, "first run init") | Executes before anyone reviews | "State prerequisites and effects, then run reviewed setup." | Static examples |
| AP19 | Volatile facts: "latest model is X", dates, versions, absolute paths | Silently stale | "Read it from <file>; report if missing." | Intentional reproducibility pins |
| AP20 | "Paste all logs/environment" | Leaks secrets | "Return redacted errors with file and line." | Synthetic test data |
| AP21 | Retry a write after timeout | Duplicate actions | "Check the receipt or state before retrying." | Idempotent reads |
| AP22 | Vague description: "use for any writing task" | Collisions, misfires | Name the artifact, the trigger and the exclusions | A deliberate router skill |
| AP23 | Same rule in several files, differing | Unclear contract | State once; link scoped exceptions | Deliberate repeat that must survive compaction |
| AP24 | "Use the file above", links outside the package | Breaks installed copies | Relative bundled path, report if absent | Generated input documented at run time |
| AP25 | Forced OCR or transcription of every image/audio | Loses layout, tone, motion | "Inspect the original; corroborate exact values when needed." | Accessibility text, redaction |
| AP26 | Explaining things any capable model knows | Dilutes what matters | Delete; keep the local specifics | Domain facts that are specific or contested |
| AP27 | Facts already in code or config | Two copies, one goes stale | Point to the source | The source is unreadable to the agent |
| AP28 | "Sacrifice grammar", forced terseness | Hard-to-read replies | Remove | A real machine format |
| AP29 | One-off lessons piled into the always-loaded file | Permanent noise | A test, script or scoped note | A recurring, costly trap |

A calm, specific ambition line ("leave no requirement unmet") is not AP01 or AP07 when it has a done test and a stop.

## Never removed automatically
Approvals and permission limits · secret and data handling · output schemas and formats · legal notices, attribution, licences · accessibility and language preferences · approved terminology · destructive-operation order · compatibility pins · names and IDs callers use · known regressions and test oracles · genuine business exceptions.

A safeguard that looks stale gets **ASK** with an equal or stronger replacement proposed.
