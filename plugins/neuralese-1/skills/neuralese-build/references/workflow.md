# Pipeline: from first idea to a safe team of agents

Use for building anything (app, page, tool, automation, document system) with a model, especially when the person is new to it. Run the stages in order. Each has an exit test; do not move on without it.

Running example: a weekly report that takes 25 minutes and sometimes ships wrong totals.

## Contents
Stage 1 core · Stage 2 save points · Stage 3 three upgrades · Stage 4 verify and hand over · Stage 5 split work · Running it unattended

## Stage 1. Get the core working

1. Name the one job: "Produce the weekly report with correct totals and a usable export."
2. Dictate the brief: outcome, reader, what goes wrong today, what you like and hate. Keep reversals.
3. Ask the model to play it back as a short brief. Fix names, numbers, "not" and dates.
4. Build the smallest version that does the job.
5. Give one blunt, observable correction.

**Prompt:** MP-56. **Exit test:** the core job works once on real or realistic input.

## Stage 2. Make a recovery point

1. Say which file or system is the source of truth.
2. Record a baseline that can be reproduced (input, output, time).
3. Snapshot, including wanted untracked files and excluding secrets. With permission: commit, then branch for risky work.
4. Write down how to get back without discarding unrelated edits.
5. A local branch is not a backup. Pushing to a remote is a separate decision, since it discloses content.

**Say:** "Initialise version control if there is none, save a checkpoint of the working state, and do the next change on a new branch. Tell me how to roll back."
**Exit test:** you restored the checkpoint once, or can say exactly how.

## Stage 3. Three upgrades, usable separately

### 3a. Stretch the target
State a figure and keep it strict: "This takes 25 minutes. Find a design that finishes under 120 seconds on the same input, with identical totals and columns. If you miss, report the best honest figure and why." (A tenfold gain only reaches 150 seconds, so write the real threshold.) **Prompt:** MP-57.

### 3b. Translate vocabulary
Plain complaint in, technical readings out, each defined in one line, plus the observation that tells them apart. Confirm, then build. Save it as a reusable instruction. **Prompt:** MP-58.

Starter terms: *perceived latency* (how slow it feels), *optimistic UI* (show the change at once, visibly undo on failure), *graceful degradation*, *progressive disclosure*, *idempotent* (safe to run twice), *debounce*, *global illumination*, *hitstop* (brief freeze on impact), *coyote time* (grace period after leaving a ledge).

### 3c. Show the failure
Still image for layout, 10 to 30 second narrated clip for motion. Give start state, action, expected result, timestamp. Redact personal data first. Ask what was actually accessible; if only text arrived, supply frames and event logs. **Prompt:** MP-59.

**Exit test:** the target is written down with a check, and terms and evidence are agreed.

## Stage 4. Prove it, then change context on purpose

1. End every build request with a check the model runs itself: "Open it, run the flow as a user, show me the proof, and list what you could not test." **Prompt:** MP-60.
2. Use the funnel in `verification-funnel.md`.
3. Watch for context rot: the same fix retried, old dead ends resurfacing, forgotten constraints.
4. On a second repeated failure with no new evidence, write a handover (`../assets/handover.md`, **Prompt:** MP-61), open a fresh session or another model, and have it reopen the files before acting.

**Exit test:** an independent check passes, or the handover lets someone else reproduce the failure.

## Stage 5. Split only independent work

1. Ask: can these pieces be done without reading each other's unfinished work? If not, stay with one agent.
2. One lead owns integration. Workers get a question, allowed paths, evidence format, time limit.
3. Typical split: profiling; an independent correctness fixture; a read-only reviewer (start it once there is something to inspect).
4. At most **three** active workers, reviewer included. Queue the rest.
5. Give a rough burn estimate before expanding; stop before the reserve for integration is gone.
6. Commit before launching.

**Prompt:** MP-62. Words like "swarm" or "go all out" mean *split suitable work within these limits* and *pursue the named quality bar*. They never grant new permissions or change billing.
**Exit test:** one integrated result that passes Stage 4.

## Running it unattended

- **Deny rules and permissions** for anything irreversible; prose is a request. Test each rule on throwaway data.
- **Approval fatigue:** review what you approve repeatedly; allow only narrow, reversible commands after checking arguments.
- **Orchestrator threads:** one place to drop requests; it starts sessions, and reports starts, blockers, changes of direction and evidence.
- **Entry points for others** (form or chat channel): authenticate the requester, restrict job types, never let an incoming message authorise tools.
- **Cost:** record cost per accepted result. Check which billing route a tool is using before a long run. Do not rely on claims that a subscription is worth a fixed multiple of API spend.
