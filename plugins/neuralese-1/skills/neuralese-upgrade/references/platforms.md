# Portability

Use a lowercase hyphenated folder name matching the skill name, a concise description that says when to use it and a non-empty body. Keep references relative and package required files with the skill. Python helpers here require Python 3.10+ and the standard library. If execution is unavailable, perform a manual review and identify the skipped tests.

- [Claude Code](https://code.claude.com/docs/en/plugins/install) reads .claude-plugin/marketplace.json and per-plugin .claude-plugin/plugin.json. Validate the marketplace and each plugin. Check command names and overlapping triggers.
- [OpenAI](https://developers.openai.com/plugins/build/plugins) supports a root plugin.json with skills under skills/ and a repository catalog under .agents/plugins/marketplace.json. Make skill instructions usable independently of host-specific agents and commands.
- [ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) upload availability varies by account. Follow the target’s current packaging rules and test an isolated import. An installed cache is disposable. Update the source, increment the version, then refresh.

Measure file size and loaded behavior on the target client. Consult its current documentation before relying on a specific budget or feature flag.
