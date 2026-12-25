# Neuralese-1

Use **Upgrade** to revise an existing skill, agent or prompt, **Build** to take a brief through implementation and checks, or **Playbooks** to find a reusable template. Start with “Audit this skill without editing it” or “Upgrade this folder into a separate copy and show which behaviors changed.”

Claude Code also exposes `/neuralese-1:upgrade` and `/neuralese-1:ambitious`. The latter improves the request without executing it. Host-specific agents are optional. Model profiles are snapshots inherited from the source release. Check current provider documentation before applying them.

The scripts in `skills/neuralese-upgrade/scripts` use the Python 3.10+ standard library. Run `python -B scripts/selftest.py` from the upgrade skill directory. For a permanent upgrade follow the skill pipeline, review every suggested contract and keep all job files outside the source and output package.

[Marketplace and downloads](https://github.com/teachersam7734-web/Neuralese-1)
