# Security checks for skills, plugins and agent setups

| Surface | Check | Blocks release |
|---|---|---|
| Archive and paths | List before extraction; limits on count, depth, size, ratio; no absolute, drive, UNC or `..` paths, device names, alternate streams, case or trailing-dot collisions, links or junctions | Any escape or ambiguity |
| Instructions | Separate operative text from examples; hidden comments; authority changes; misleading links; invisible or direction-control characters in code; downloaders; nested archives | Unreviewed sending, credential access, self-granted permission, silent install |
| Hooks and tools | Manifest, default hook folders, YAML hooks, startup, pre-tool, pre-shell and stop handlers, MCP launch commands, network targets, pre-approved tools. Compare old and new capability sets | A new privilege, destination, schedule or auto-run nobody asked for |
| Scripts and dependencies | Every language entry point, binaries, lockfiles, install callbacks, update channels | Unreviewed install step, unknown binary |
| Secrets | Do not open credential files; redact before any model sees output; fake credentials and throwaway folders in tests | A live secret anywhere in output |

## Enforce, don't ask
- Prose guides judgment. **Denials, permissions and protected CI** control effects.
- Claude Code evaluates deny, then ask, then allow; an approving hook does not override a matching deny. PowerShell and Bash rules are separate. A Stop hook blocks with exit code 2, not 1.
- Codex prefix rules: forbidden beats prompt beats allow.
- Shell wrappers, subprocesses, MCP tools and remote services are separate routes to the same effect; cover each.
- Append-only folder: keep originals read-only and accept additions through a create-only importer. Test overwrite, delete, rename and alternate tools on throwaway data.
- A hook is code that runs automatically. An unrestricted one is its own risk.

## Why prose cannot protect intake
Loading a skill can run embedded commands before its text reaches the model, and enabled plugins can run startup hooks. A headless run can execute a project's hooks without a trust prompt. So inspect untrusted packages as plain files in an empty folder, outside every discovery path.

Verify these platform behaviours on your installed version; they change.
