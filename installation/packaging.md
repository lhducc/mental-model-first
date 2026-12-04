# Package for upload

Download and extract the repository at the intended version. For development or comparative evaluation, check out the exact skill commit or branch before packaging. From its root, use one of the following commands to produce a ZIP containing only the skill directory.

macOS/Linux (zip installed):

```sh
(cd skills && zip -r ../mental-model-first.zip mental-model-first)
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
        └── dynamic-interactive.md
```

No API credentials or scripts should be required by the skill. Use the [Claude guide](claude.md) or [ChatGPT guide](chatgpt.md). A ready-made GitHub Release ZIP is not yet published.
