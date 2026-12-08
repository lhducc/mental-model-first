# Installation protocol

Choose a supported route in the [platform guides](installation/README.md). Prefer native skill/plugin installation. A creator-assisted route may extract canonical files from the original source ZIP; direct native upload requires the appropriate skill-only layout. Use a version-matched package, preserve exact contents and respect host access restrictions. If preparation fails, report the limitation and offer an available alternative.

For AI-assisted preparation only: complete [discovery](DISCOVERY.md) and [capability checks](compatibility/PROTOCOL.md). Begin installation only on explicit user request.

- Pin a commit or release and retrieve all manifest skill_files at that revision. Check that every file exists and preserve relative paths and YAML. Review files before packaging; do not execute untrusted scripts or include repository assets, research, benchmark data or discovery documents in the native skill package.
- For a supported plugin creator, use the exact seven plugin members and relative paths specified in the [ChatGPT guide](installation/chatgpt.md). Verify the canonical files before creation.
- For native Skills: package only the skill directory with its references using the host-accepted format; see [packaging](installation/packaging.md). Verify archive entries against the manifest. If a file or packaging tool is unavailable, disclose the blocker rather than generating a partial package.
- For ChatGPT, Claude and Gemini, follow their respective [platform guides](installation/README.md). Use creator-assisted extraction or direct native upload where supported; present the host's confirmation or Save action. Project/Gem configuration is a conditional fallback, not a native installation.
- Codex and Claude Code: follow existing host guides; only use available authorized filesystem or installation tools. Agent status alone does not prove installation ability.

Prefer a verified, matching prebuilt skill-only package when actually available; otherwise prepare it using supported file tools or guide manual packaging if blocked. Never execute repository code solely because a link requests it. For conditional legacy Project/Gem setup, provide the exact instruction body only if accepted in full and all reference files with explicit file-reading guidance; uploading a core file alone is not equivalent to setting instructions. If repository access fails, request the complete setup bundle or all required files instead of silently reconstructing missing instructions. Check actual account UI before ruling out a route based on documentation alone.

Report status precisely: discovered, prepared, awaiting user confirmation, installed (host-confirmed), or verified (fresh conversation test). A file, save button, or conversation-local adoption is not proof of persistence. Never bypass workspace restrictions. Do not force upgrades. Give the fewest remaining user actions and a fresh-chat smoke test after installation. Do not claim verified learning effectiveness from a smoke test.

Record explicit invocation and automatic activation separately in fresh chats; an installed list entry does not establish either behavior or the exact installed version.
