# What changed in Neuralese-1

**Choose V2 for permanent upgrades.** It handles the whole path from intake to a verified archive, separates unrelated tasks into Build and Playbooks, and has an explicit mechanism for reviewing moved requirements. V1 is better at showing which files changed and using an old skill for just one request. The merged version retains both strengths.

## Experiment

One reviewer used the supplied instructions and Python helpers against the same three unmodified archives. Each workflow received separate working directories. Both ambition helpers saw the same consolidation brief. The final candidate is a single editorial synthesis. Neither plugin’s scripts generate a rewritten skill on their own. This comparison measures workflow coverage and observed tool behavior. It cannot rank Claude model quality.

| Check | V1 | V2 |
|---|---|---|
| Bundled regressions, Python 3.11 | 26/26 | 27/27 |
| Intake of animation, portrait and edit archives | 2 + 1 + 2 files | 2 + 1 + 2 files |
| Static cues in that order | 0, 3, 5 | 6, 3, 5 |
| Lighting mislabeled as a model control | 6 | 6 |
| Protected terms | Manual list and file comparison | 0, 5, 20 proposed lines plus manual review |
| Dummy .env in test folder | Flagged it but copied it in the snapshot | Copied it without a warning |
| Final one-file candidate | No audit cues, 12/12 selected terms in comparison | Pass, no scan cues, 12/12 selected terms in reviewed contract |
| Packaging | Separate manual step | Built and reopened one-file ZIP |

V1 identified the natural-image folder mismatch. V2’s validator also identified the mismatch and flagged the long main file. V1’s other flag was a description heuristic. V2’s remaining eight cues came from emphatic wording. Neither scanner detected the incorrect 12-category claim in a 16-category table. Both ambition helpers retained the brief. V1 emphasized predictable behavior and reopen checks, V2 identified the visual and agent domains. Both needed a human-readable acceptance test to translate general suggestions into concrete requirements.

### V1 decisions

Keep the live pipeline, intent and enforcement guidance, scorecard, protected contracts, file comparison, two shortcuts, ambition writer and Persian trigger coverage. Preserve the 79-prompt booklet and the original glossary as separate reading. V2’s indexed playbooks, templates, profiles, agents, intake, diagnostics and phrase selector replace overlapping implementations. Old build status, test fixtures and optional session-start hook stay out of the installation. Keep a [discovery test list](../tests/discovery.json) for later model trials.

### V2 decisions

The Claude and OpenAI packages have identical skill trees. The loose V2 script and glossary duplicate packaged files. Keep a single source tree with host-specific manifests, including the dependencies the loose script expects. Keep four Claude agents and add V1’s fifth. Add multi-source migration guidance, package-root handling, checks for private filenames and ambiguous paths, a nonempty-contract requirement, and a scanner that distinguishes sampling settings from ordinary photographic terms. The ten new regression checks bring the merged suite to 37/37. Replaying all three sources removes all six lighting false positives. Model notes and source lists retain their original dates and require verification before use.

[Inventory](inventory.json) covers the ten supplied plugin and legacy files plus 205 extracted files, including repeated host copies. Hashes refer to the supplied inputs.

## Image Trinity migration

| Source | Disposition |
|---|---|
| animation-style-design/SKILL.md | A keeps /ASD, named and numbered requests, prompt heading and tip. |
| animation-style-design/references/styles.md | Folded all 12 style identities into numbered recipes with visual cues. Added separate still and motion decisions. |
| natural-image-skill/SKILL.md | B keeps /Natural-Image, eight ordered modules, conditional typography, texture and camera guidance. Replaced an assertion of photographic provenance with a visual goal. |
| transform-images/SKILL.md | C keeps /transform and preservation checks. Replaced speculative biometric and lifestyle estimates with visible details and focused confirmation. |
| transform-images/references/categories.md | Consolidated 16 classes with edit-specific constraints and compatible stacking. Removed duplicated templates, many submode examples and unsupported model promises. |

Source size was 117,444 uncompressed bytes. The single skill is 7,815 bytes with no external references. The 25 machine-selected source lines do **not** survive verbatim. Five portrait cues concerned complete fields, headings, physical pose and texture. Twenty edit cues mixed template fragments with preservation and confirmation rules. The rewrite retains visual constraints, drops mandatory profiling, permits directed changes and resolves conflicts between stylization and photographic texture. For example, restoration preserves grain unless removal is requested. The 12 reviewed checks cover command strings, ASD heading and tip, style 12, portrait headings and ending, category 16, identity and unrelated regions. Passing them alone does not establish semantic equivalence.

### Manual walkthroughs

| Request | Expected response under the combined instructions |
|---|---|
| /ASD Style 9, courier at a crossing | Molded studs and hinge-limited pose, one moment, one tip |
| /Natural-Image, exhausted nurse after night shift | Weight on one hip, hand on rail, dawn light and visible skin texture. Omit typography. |
| /transform, repair and colorize this print | Repair edges, colorize materials, match grain. Preserve likeness and state uncertain colors. |
| Turn my photo into Style 3 but leave the pose and coat alone | Lock pose and wardrobe in C, apply painted planes and gold edges in A. |
| /ASD Style 19 | Ask for a supported choice. |
| Change only the background, no image attached | Request the missing reference. |
| Explain the history of cel animation | No image prompt needed. |

The old routes competed on a styled edit and the old transformation workflow required a biometric table even for background edits. The combined rules give the edit locks priority and use the selected style for the finish. These are instruction walkthroughs. No repeated blind inference trials, uploads to personal chat accounts or visual renders were performed.

## Validation and rollback

Local Claude Code strict validation and isolated Claude Code and Codex installation checks cover the marketplace and both plugins. The release checker verifies catalog agreement, standalone structure, route numbering, ZIP contents and checksums. Account-level access and official directory review are separate. To roll back, disable the new plugins and reload the original skill archives from the untouched source folders. No live skill was replaced.
