# ChatGPT

## Option A: Native Skills (eligible accounts)

Open Plugins > Skills in the sidebar. If available, choose Create/Add > Upload from your computer and use the [skill-only package](packaging.md) in a format accepted by the uploader. Review the scan and install/enable if prompted. Personal Skills availability depends on plan and workspace settings; desktop and web/mobile may need separate installation.

[Official Skills documentation](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

## Option B: Projects (no native skill required)

1. Create a new Project named Mental Model First.
2. Open Project settings and paste the Markdown body of [SKILL.md](../skills/mental-model-first/SKILL.md) (everything after the closing YAML delimiter) into Project Instructions.
3. Upload [patterns.md](../skills/mental-model-first/references/patterns.md) [visual-design.md](../skills/mental-model-first/references/visual-design.md), and [dynamic-interactive.md](../skills/mental-model-first/references/dynamic-interactive.md) as project references. Add the instruction: "Use patterns.md for optional examples and visual-design.md for host-aware visual guidance, and dynamic-interactive.md for motion and interaction guidance."
4. Start a chat inside the project and ask a conceptual question.

This is manual instruction reuse, not native skill installation or automatic invocation. For a clean comparison, use a fresh project with no unrelated context and a baseline with the same settings.

[Official Projects documentation](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

Status: documented, not yet tested on this platform. Review the source before installing. Keep the entire mental-model-first folder, including references. To update, download the latest source, back up your existing copy and replace that folder (do not merge stale files). To uninstall, remove only the installed skill folder or disable it in the platform UI.

## AI-assisted setup (experimental)

See [installation protocol](../INSTALL.md) and [platform transparency](../compatibility/PROTOCOL.md). Verify actual account access before claiming installation; explain Free-plan limitations and required user confirmation. Project setup is not native global installation; plugin-assisted setup is unverified.
