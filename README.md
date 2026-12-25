![Neuralese-1](docs/banner.png)

# Neuralese-1

Upgrade an old skill, prompt or agent, then check what changed. **Image Trinity** is the first worked example. Three legacy image skills now share one entry point with an art director and on-demand references. Install Image Trinity on its own or alongside Neuralese-1.

**[Browse and copy 624 prompts](https://teachersam7734-web.github.io/Neuralese-1/prompts/)** · [Model guides](plugins/image-trinity/skills/image-trinity/references/library.md) · [Art direction](plugins/image-trinity/skills/image-trinity/references/art-direction.md) · [Twelve-step pipeline](plugins/neuralese-1/skills/neuralese-upgrade/pipelines/modernize.md) · [Sources and tests](reports/RESEARCH.md)

[Explore Neuralese World](https://teachersam7734-web.github.io/Neuralese-1/) · [Read Volume 1 (PDF)](https://teachersam7734-web.github.io/Neuralese-1/Neuralese-Vol1.pdf) · [Download the PDF](https://raw.githubusercontent.com/teachersam7734-web/Neuralese-1/main/docs/Neuralese-Vol1.pdf) · [See the upgrade results](reports/UPGRADE-REPORT.md)

## Choose a plugin

| Plugin | What you get | ChatGPT ZIP | Claude plugin ZIP |
| --- | --- | --- | --- |
| [Neuralese-1](plugins/neuralese-1) | Research, expert review, Upgrade, Build and 68 indexed playbooks | [Download](https://raw.githubusercontent.com/teachersam7734-web/Neuralese-1/main/downloads/neuralese-1-chatgpt.zip) | [Download](https://raw.githubusercontent.com/teachersam7734-web/Neuralese-1/main/downloads/neuralese-1-claude.zip) |
| [Image Trinity](plugins/image-trinity/skills/image-trinity/SKILL.md) | Art direction, five model guides and 624 prompt adaptations | [Download](https://raw.githubusercontent.com/teachersam7734-web/Neuralese-1/main/downloads/image-trinity-chatgpt.zip) | [Download](https://raw.githubusercontent.com/teachersam7734-web/Neuralese-1/main/downloads/image-trinity-claude.zip) |

**ChatGPT** — On the web, open Plugins, choose **Add ZIP file** if available and select a ChatGPT ZIP above. Uploaded copies need manual updates. Eligible workspace admins can [import and sync this GitHub marketplace](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github) using `teachersam7734-web/Neuralese-1` at the repository root. [Access depends on account and workspace settings.](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

**Claude with custom skills** — For a single skill, upload the corresponding ZIP under Skills. Keep the enclosing folder. Choose [Image Trinity](https://raw.githubusercontent.com/teachersam7734-web/Neuralese-1/main/downloads/image-trinity.zip), [Upgrade](https://raw.githubusercontent.com/teachersam7734-web/Neuralese-1/main/downloads/neuralese-upgrade.zip), [Build](https://raw.githubusercontent.com/teachersam7734-web/Neuralese-1/main/downloads/neuralese-build.zip) or [Playbooks](https://raw.githubusercontent.com/teachersam7734-web/Neuralese-1/main/downloads/neuralese-playbooks.zip). Use a Claude plugin ZIP only in a plugin importer.

### Claude Code

Enter these commands one at a time. Skip either install line to choose only one plugin.

```text
/plugin marketplace add teachersam7734-web/Neuralese-1
/plugin install neuralese-1@neuralese
/plugin install image-trinity@neuralese
```

### Codex

```sh
codex plugin marketplace add teachersam7734-web/Neuralese-1
codex plugin add neuralese-1@neuralese
codex plugin add image-trinity@neuralese
```

Open a fresh session after installing. See [Claude’s installation guide](https://code.claude.com/docs/en/plugins/install) or [OpenAI’s plugin guide](https://developers.openai.com/plugins/build/plugins).

## Try it

> Brainstorm three ideas for a repair café poster. Combine the warmth of the first with the print technique of the third. Give me the final Nano Banana 3 prompt only.

> Adapt GP-129 for my character. Keep six panels and have the art director check the sequence before returning the prompt.

> Upgrade this support agent. Check the current policy against the supplied handbook, embed an escalation specialist, then test a ticket that lacks an order ID.

Use `/neuralese-1:modernize` for the whole sequence, `/neuralese-1:research` for a read-only domain audit or `/neuralese-1:examples` for a source-linked collection. These are Claude Code commands. On other hosts ask Upgrade in plain language. The expert works inside each upgraded skill without requiring separate agents.

> Upgrade the attached skill in a new folder. Keep the JSON schema and the approval step. Compare both versions on a normal request and one missing input.

> Use Image Trinity to write a Style 09 prompt for a bicycle courier braking in the rain.

> Transform the attached portrait into a professional headshot. Change only the background and light. Keep the crop, face and clothing.

In Claude Code, use `/neuralese-1:upgrade`, `/neuralese-1:ambitious` or `/image-trinity:image-trinity`. The legacy strings `/ASD`, `/Natural-Image` and `/transform` work as text within a request. Image Trinity writes prompts. Rendering requires an appropriate tool.

## Library and verification

- [Operator’s Booklet with 79 master prompts](docs/Operator-Booklet.md) and [original V1 glossary](docs/Ambitious-Glossary-V1.md) are preserved source editions. Their numbering and script references belong to those editions.
- [Current glossary](plugins/neuralese-1/skills/neuralese-upgrade/references/Ambitious%20Glossary.md) and [playbook index](plugins/neuralese-1/skills/neuralese-playbooks/references/INDEX.md) ship in Neuralese-1. Model notes are dated snapshots.
- [Original comparison inventory](reports/inventory.json) · [Download checksums](downloads/SHA256SUMS)

From the repository root with Python 3.10+ and the standard library, run the regression suite and check the release. Run the second command without `--check` to rebuild packages.

```sh
python -B plugins/neuralese-1/skills/neuralese-upgrade/scripts/selftest.py
python -B tools/release.py --check
```
