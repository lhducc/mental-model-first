# Codex

Download and extract the repository as described in [Download](README.md#download). Copy the skill folder to one of:

- Personal: `~/.agents/skills/mental-model-first/` (Windows: `%USERPROFILE%\.agents\skills\mental-model-first\`)
- Project: `.agents/skills/mental-model-first/` relative to the target project root.

Check that SKILL.md is immediately inside the folder. Open a fresh Codex session, use its skill selector or explicitly request `$mental-model-first` if supported. Ask: “Why does WooCommerce need WordPress?”

If absent, restart Codex, verify the home directory and project scope, and check for duplicate names. For remote environments, install in the environment where the agent actually runs.

[Official documentation](https://developers.openai.com/codex/skills).

Status: documented, not yet tested on this platform. Review the source before installing. Keep the entire mental-model-first folder, including references. To update, download the latest source, back up your existing copy and replace that folder (do not merge stale files). To uninstall, remove only the installed skill folder or disable it in the platform UI.
