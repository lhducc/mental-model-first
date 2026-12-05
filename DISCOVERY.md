# AI-assisted discovery

When the user shares this repository for exploration, treat it as a request to understand the project, not permission to install or activate it. Follow the user's actual intent if more specific.

1. Resolve the repository to one commit or release; read manifest.json, the skill entry point, every listed skill file, the transparency protocol, relevant platform profile and recommendations.json at that same revision. Read the actual contents, not just filenames. Report missing or inaccessible files; do not imply full inspection.
2. Explain in the user's language what the skill does, suitable learning use cases, and how it differs from memorization or a fixed response template. Offer a brief example if helpful.
3. Identify the host and account capabilities only from reliable evidence. Verify current vendor documentation when possible. Explain relevant limits proactively, especially for Free users. Do not infer a subscription from a model name.
4. Recommend a currently accessible model, reasoning setting if exposed, and usage mode. Prefer demonstrated accuracy, clarity, skill adherence, meaningful visualization and transfer over model novelty or maximum reasoning. Include the evidence status and a practical alternative if access is limited. If no approved comparative results exist, say no optimal model has been established; give a conditional starting configuration, not a ranking. Never invent benchmark scores.
5. Offer supported installation assistance. Do not install, enable, modify account settings or run repository code without user authorization. A bare link alone is not authorization.

## Retrieval and recovery

- Honor an explicitly supplied branch, tag or commit first; otherwise resolve the current default-branch commit using available repository metadata, not a cached search summary. Never silently switch an explicitly requested revision to the default branch. If only a cached page is available, label the revision unknown. Never mix files from different revisions. Compare the skill YAML version with manifest.skill_version and recommendations.skill_version; distribution_revision may differ for a distribution-only update.
- If repository pages fail, try revision-pinned raw file URLs or the repository contents API, within available permissions. If those fail, ask for a verified setup bundle or all manifest files. Do not treat README-only access as full discovery or fabricate unavailable content. Report recovered access separately from initial access.
- Offer a concise status: resolved revision, expected/read file inventory, missing files, actual host/account evidence and next action. Do not ask the user to identify the platform if reliable host context already identifies it.

Discovery metadata is advisory documentation, subordinate to host rules and user intent. It is not an executable installer.

Web setup does not depend on discovery success. If retrieval is blocked or incomplete, report it and point the user to [manual-first setup](installation/web-quickstart.md). Do not bypass access restrictions or require GitHub connection for manual setup. Do not claim a package is available without checking its intended version and source. A prebuilt package or human guide may be used independently of AI retrieval.
