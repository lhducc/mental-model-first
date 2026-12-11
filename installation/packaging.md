# Package for upload

For the experimental ChatGPT Plugin Creator route, attach the complete GitHub source ZIP (no extraction or re-zipping by the user). The creator must select exactly eleven files: root `plugin.json`, `assets/brand/plugin-icon.svg`, `assets/brand/plugin-icon.png`, the six canonical teaching files (SKILL.md and five references), `skills/mental-model-first/agents/openai.yaml` and `skills/mental-model-first/assets/icon.png`. Preserve relative paths and exact bytes. Do not execute repository scripts or send unrelated repository files to the plugin ingestion service. If the host cannot read and repackage the source, use the prebuilt plugin ZIP. For Claude/Gemini creator-assisted setup, extract only the six canonical skill files; direct native upload needs a host-accepted skill-only ZIP (see platform guides).

Prefer the prebuilt, version-matched package from [web setup](web-quickstart.md). If unavailable, download and extract the repository at the intended revision. From its root, use one of the following commands to produce a ZIP containing only the skill directory.

macOS/Linux (zip installed):

```sh
(cd skills && zip -r ../mental-model-first.zip mental-model-first/SKILL.md mental-model-first/references)
```

Windows PowerShell (use a new output filename if the archive already exists):

```powershell
Compress-Archive -Path .\skills\mental-model-first -DestinationPath .\mental-model-first.zip
```

Alternatively, in your file manager compress the mental-model-first folder inside skills, not the skills parent or repository root. Inspect the resulting archive:

```text
mental-model-first.zip
└── mental-model-first/
    ├── SKILL.md
    └── references/
        ├── patterns.md
        ├── visual-design.md
        ├── dynamic-interactive.md
        └── examples.md
```

No API credentials or scripts should be required by the skill. Use the [Claude guide](claude.md) or [ChatGPT guide](chatgpt.md). A ready-made GitHub Release ZIP is not yet confirmed published.

## Reproducible build (distribution candidate)

From a reviewed checkout, run `python scripts/build_skill.py --output dist`. The script uses only the Python standard library, validates the manifest and canonical inventory, generates the branded plugin ZIP, skill ZIP, exact Markdown instruction body, references ZIP, copied manifest, setup bundle and SHA-256 checksums. It rejects missing, extra or mismatched canonical files. The setup bundle is a transfer aid, not a native skill upload; use a host-accepted skill-only layout for native upload; use mental-model-first-plugin.zip for Plugin Creator when available. The latter contains a portable root plugin.json, both plugin icon assets, the exact six canonical teaching files and the two Skill presentation files under skills/. It carries no MCP or app connections. The distribution revision is distinct from the skill version. For legacy Projects/Gems, use the exact project-instructions.md body only if the host accepts it, and upload all five reference files. Do not truncate the core or claim equivalence if rejected. Native packaging is not limited by Project instruction length. Check SHA256SUMS.txt before use. CI artifacts are not public releases; only use artifacts whose revision and version match the intended source.


CI checks deterministic output and rejects missing, extra or duplicate files and mismatched versions. A maintainer-created matching version tag can trigger release publication only when manifest.release_status is approved, the skill and distribution versions match, and the package checks pass. Experiment labels do not qualify. Do not create a release tag before approval.

For this distribution candidate, use the CI artifact from the matching successful commit. Extract the outer Actions artifact before uploading mental-model-first.zip. The candidate manifest intentionally blocks release publication.

## License notice

The public project is licensed under [MIT](../LICENSE). The installation archives intentionally contain only the files accepted by the host. When redistributing these archives or substantial portions of the project, include the copyright and permission notice from LICENSE alongside them.
