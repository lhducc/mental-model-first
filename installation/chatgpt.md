# ChatGPT

Start with the [native-first download and setup guide](web-quickstart.md). Use the version-matched prebuilt package when available; AI assistance is optional.

## Option A: Personal plugin (if Plugin Creator is available)

Download the [source ZIP](https://github.com/lhducc/mental-model-first/archive/refs/heads/experiment/0.6-cognitive-guidance.zip) and attach it unchanged, or use the version-matched `mental-model-first-plugin.zip` from the [web setup guide](web-quickstart.md). Select `@Plugin Creator` and ask: "Create a private plugin from the attached repository ZIP. Use root plugin.json, assets/brand/plugin-icon.svg, assets/brand/plugin-icon.png, the six canonical teaching files (SKILL.md and five references), skills/mental-model-first/agents/openai.yaml and skills/mental-model-first/assets/icon.png. Preserve their paths and bytes; ignore all other repository files. Repackage those eleven files only, without executing repository code or inventing missing content. If any are missing, report the blocker." The repository ZIP is a transfer source, not a ready-to-ingest clean plugin archive. If repackaging fails, use the prebuilt plugin ZIP. Verify the display name Mental Model First, bundled icon, one skill and five references, then explicitly invoke the plugin in a fresh chat. Availability and actual rendering depend on the account and host. The separate plugin package is not a native skill ZIP.

## Option B: Native Skills (eligible accounts)

Open Plugins > Skills in the sidebar. If available, choose Create/Add > Upload from your computer and use the [skill-only package](packaging.md) in a format accepted by the uploader. Review the scan and install/enable if prompted. Personal Skills availability depends on plan and workspace settings; desktop and web/mobile may need separate installation.

[Official Skills documentation](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

## Option C: Projects (conditional legacy fallback)

1. Create a new Project named Mental Model First.
2. Open Project settings and paste the exact generated project-instructions.md (the Markdown body of SKILL.md after YAML; only if the host accepts its full length) into Project Instructions.
3. Extract references.zip and upload patterns.md, visual-design.md, dynamic-interactive.md, examples.md and teaching-craft.md individually as Project Sources. The canonical core already names and routes these files. Do not put them in Project Instructions or rewrite the core. Verify the instruction saved; if rejected, report a compatibility blocker.
4. Start a chat inside the project and ask a conceptual question.

This is manual instruction reuse, not native skill installation or automatic invocation.

[Official Projects documentation](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

Status: documented, not yet tested on this platform. Review the source before installing. Keep the entire mental-model-first folder, including references. To update, download the latest source, back up your existing copy and replace that folder (do not merge stale files). To uninstall, remove only the installed skill folder or disable it in the platform UI.

## AI-assisted setup (experimental)

See [installation protocol](../INSTALL.md) and [platform transparency](../compatibility/PROTOCOL.md). Verify actual account access before claiming installation; explain actual account limitations and required user confirmation. Project setup is not native global installation; plugin-assisted setup is unverified.
