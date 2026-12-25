# What an upgrade must not lose

Protect by default; removal or weakening is **ASK**:

- safety rules, approvals, permission limits, order of destructive operations
- secret handling, privacy, data residency
- output formats, schemas, field names, file names that callers or parsers depend on
- public skill name, arguments and trigger phrases the user relies on
- legal notices, licences, attribution
- language, terminology, accessibility and style preferences
- business exceptions, compatibility pins, known regressions and test oracles

Method: record each item with file, line and reason before editing. After editing, find each one again in the candidate, as the same text or a named equivalent at least as strong. A rule moved into a linked file still counts only if the main file makes it load when needed; approvals and irreversible-action rules stay in the main file.

A newer model being more capable is not a reason to remove a safeguard. Never weaken a test to make it pass: if a test conflicts with the specification, report the conflict.
