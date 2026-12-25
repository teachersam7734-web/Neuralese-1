# Framework: guidance or hard control

Ask: **if this goes wrong once, can it be undone?**

| Consequence | Use | Examples |
|---|---|---|
| Irreversible or outward-facing | Enforced control, plus an approval step | deny rule, read-only mount, missing credential, sandbox, network block, protected CI |
| Costly but recoverable | Save point plus a check | branch, snapshot, dry run |
| Judgement call | Guidance with its reason | naming, tone, design choices |
| Fully deterministic | A script, not an instruction | formatting, counting, schema checks |

A prompt can describe a boundary; it cannot enforce one. When a host offers no enforcement, say so instead of implying protection. Test a control against side routes: shell, scripts, subprocesses, connected tools and remote services.

Rewriting an emphatic rule: `NEVER EVER edit raw files!!!` becomes "Files in raw/ are the only originals, so add new files there but do not edit or delete existing ones." Then add a deny rule if the host supports it.

A safeguard that looks outdated is never dropped silently. Propose an equal or stronger replacement and ask the owner.
