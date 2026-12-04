# Other agents / manual mode

For agents implementing [Agent Skills](https://agentskills.io/specification), copy the complete skill directory to the agent's documented skill search path. Use only one copy per scope unless the agent documents precedence.

For chat-only agents, paste the Markdown body of [SKILL.md](../skills/mental-model-first/SKILL.md) into custom instructions or the first message in a fresh chat, and optionally provide the relevant [reference files](../skills/mental-model-first/references/): patterns.md, visual-design.md, and dynamic-interactive.md. Ask the agent to follow the instructions for conceptual questions. This is manual mode, not native discovery. Follow platform policies and context limits.

Status: documented, not yet tested on this platform. Review the source before installing. Keep the entire mental-model-first folder, including references. To update, download the latest source, back up your existing copy and replace that folder (do not merge stale files). To uninstall, remove only the installed skill folder or disable it in the platform UI.
