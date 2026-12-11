# Claude web / desktop

Start with the [native-first download and setup guide](web-quickstart.md). Use the version-matched prebuilt package when available; AI assistance is optional.

1. Download the [source ZIP](https://github.com/lhducc/mental-model-first/archive/refs/heads/experiment/0.6-cognitive-guidance.zip) and attach it unchanged to Skill Creator if available. Ask it to extract only the six canonical teaching files (SKILL.md and five references) under skills/mental-model-first/, preserve their paths relative to the skill folder and exact bytes, and present the complete skill artifact for review and Save. Do not execute repository scripts or reconstruct missing files. Alternatively download the verified mental-model-first.zip or create the skill-only ZIP using [packaging](packaging.md).
2. In Claude, check that Skills and any required execution capability are enabled and available for your account/workspace.
3. Open Customize > Skills, choose to add/create a skill, then upload the skill-only ZIP or save the prepared native skill artifact and enable it. Verify the five reference files and metadata.
4. Start a fresh conversation and explicitly invoke Mental Model First on a learning question.

If the menu is unavailable, use [manual instructions](generic.md). Do not upload the entire repository ZIP directly to the native skill uploader; it is a transfer source for creator-assisted extraction.

[Official documentation](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

Status: documented, not yet tested on this platform. Review the source before installing. Keep the entire mental-model-first folder, including references. To update, download the latest source, back up your existing copy and replace that folder (do not merge stale files). To uninstall, remove only the installed skill folder or disable it in the platform UI.

## AI-assisted setup (experimental)

See [installation protocol](../INSTALL.md) and [platform transparency](../compatibility/PROTOCOL.md). Verify actual account access before claiming installation; explain Free-plan limitations and required user confirmation. When a native artifact tool is available, prepare the full skill and present Save; otherwise use the ZIP uploader.
