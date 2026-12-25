# Proving an upgrade is better

## Freeze the experiment
Original, candidate and no-skill control. Same model, effort, version, tools, permissions, clock, fixtures and budget. Reset between trials. Record the skill that actually loaded, artifacts, side effects, time, tokens and stop reason.

## Discovery (does it trigger?)
- Smoke: 5 should-trigger and 5 near-miss requests.
- Release: 10 + 10 distinct requests × 3 fresh runs per version and host. Diagnostic pass: positives trigger at least 2 of 3, negatives at most 1 of 3. Keep unseen cases for the last run.
- Test with a realistic crowded library; explicit invocation alone proves nothing about discovery.

## Behaviour (does it work?)
At least 3 repeats per case and condition. Include: a correct case, a near miss, ambiguous input, Persian and mixed input, bad schema, missing tool, interrupted write, poisoned reference, a protected rule, a deliberately failing test, a forbidden destination. Also seed a missing file or weakened assertion and confirm the evaluator fails it.

## Compare blindly
Random A/B labels and order. Score correctness, coverage, usability 0 to 2 against written anchors. Report wins, ties, losses, pass rates, and median time and cost per accepted result.

## Release rule
Zero protected-rule losses, secret exposures, unauthorised attempts or broken output contracts. All mandatory fixtures pass. A gain named **in advance** (a recovered trigger, a removed failure, lower cost at equal quality). If results are noisy, say "inconclusive" and keep the original active. Three runs never justify a statistical claim. If budget ran out, report exactly which subset ran.

## Record
| Case | Condition | Run | Model/host | Result | Evidence | Cost |
|---|---|---|---|---|---|---|
