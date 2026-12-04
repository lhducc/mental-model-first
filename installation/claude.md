# Claude web / desktop

1. Create the skill-only ZIP using [packaging](packaging.md).
2. In Claude, check that Skills and any required execution capability are enabled and available for your account/workspace.
3. Open Customize > Skills, choose to add/create a skill, then upload the ZIP and enable it.
4. Start a fresh conversation and ask Claude to use Mental Model First to explain Docker volumes.

If the menu is unavailable, use [manual instructions](generic.md). Do not upload the entire repository ZIP as a skill.

[Official documentation](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

Status: documented, not yet tested on this platform. Review the source before installing. Keep the entire mental-model-first folder, including references. To update, download the latest source, back up your existing copy and replace that folder (do not merge stale files). To uninstall, remove only the installed skill folder or disable it in the platform UI.
