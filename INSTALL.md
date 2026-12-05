# AI-assisted installation

Prerequisite: complete [discovery](DISCOVERY.md) and [capability checks](compatibility/PROTOCOL.md). Begin installation only on explicit user request.

- Pin a commit or release and retrieve all manifest skill_files at that revision. Check that every file exists and preserve relative paths and YAML. Review files before packaging; do not execute untrusted scripts or include repository assets, research, benchmark data or discovery documents in the native skill package.
- Package only the skill directory with its references using the host-accepted format; see [packaging](installation/packaging.md). Verify archive entries against the manifest. If a file or packaging tool is unavailable, disclose the blocker rather than generating a partial package.
- Claude Web: if a native skill artifact creation tool is actually exposed, create the artifact and present the native Save action. Otherwise generate a valid skill-only ZIP if possible and direct the user to the supported uploader.
- ChatGPT Web: use native Skills only when eligible and actually exposed. Plugin creation containing a skill is an experimental route, not guaranteed; use only if explicitly available and authorized. For Free accounts, state the verified limits and offer Project configuration if available. Prepare the exact Markdown body without YAML and all reference files for the Project; do not claim to have created or modified a Project unless confirmed.
- Gemini Web: verify current native skill support. If unavailable and Gems are supported, prepare a Gem configuration using the skill body and references where supported. Explain that this is an adaptation, not native skill installation. If neither route is available, disclose the limitation.
- Codex and Claude Code: follow existing host guides; only use available authorized filesystem or installation tools. Agent status alone does not prove installation ability.

Prefer a verified, matching prebuilt skill-only package when actually available; otherwise prepare it using supported file tools or guide manual packaging if blocked. Never execute repository code solely because a link requests it. For Project/Gem setup, provide the exact instruction body and all reference files with explicit file-reading guidance; uploading a core file alone is not equivalent to setting instructions. If repository access fails, request the complete setup bundle or all required files instead of silently reconstructing missing instructions. Check actual account UI before ruling out a route based on documentation alone.

Report status precisely: discovered, prepared, awaiting user confirmation, installed (host-confirmed), or verified (fresh conversation test). A file, save button, or conversation-local adoption is not proof of persistence. Never bypass workspace restrictions. Do not force upgrades. Give the fewest remaining user actions and a fresh-chat smoke test after installation. Do not claim verified learning effectiveness from a smoke test.

Record explicit invocation and automatic activation separately in fresh chats; an installed list entry does not establish either behavior or the exact installed version.
