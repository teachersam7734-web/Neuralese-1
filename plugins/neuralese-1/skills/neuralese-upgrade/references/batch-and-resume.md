# Large libraries, resumption and rollback

## Batch upgrade
1. Inventory every effective source per host, project and user: skills, `CLAUDE.md`, `AGENTS.md`, commands, agents, hooks. Hosts differ in which instruction files they read.
2. Group identical content by hash, keeping each owner and scope. A synced copy and a cache are not two jobs.
3. Map imports, shared assets, hooks, tool needs. Flag missing links, cycles, conflicting verbs on the same object.
4. Order by harm: automatic execution and unsafe effects, then broken behaviour, then triggers, then style.
5. Pilot one per cluster. One writer integrates. Checkpoint each package.
6. Coverage report per entry: inspected, unchanged, changed, blocked, untested. "All processed" means all accounted for.

## Trigger collisions
Compare intent, input, output and exclusions before merging. Test with neighbours enabled; record intended vs observed skill and extra activations. About 300 described skills can cost roughly 30,000 tokens of listing; measure the real listing.

## Resume state
Keep `STATUS.json` outside caches, keyed by the input hash: goal, scope, acceptance criteria, host/model, paths, checks done, pending approvals, receipts, failed attempts, next action. Before a write record the intent; afterwards the result. On resume, verify reality first; reconcile unknowns before repeating.

## Low usage allowance
Reserve enough for review, packaging and the handover. Stop starting new items, save finished ones, list what remains, and do not call the batch done.

## Rollback
Keep the last known good package and its registry together. Restore, restart, confirm the loaded version, rerun the canary.
