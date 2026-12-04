# Mental Model First

> Understand deeply. Think independently.

An experimental Agent Skill for making complex knowledge feel natural to understand — without sacrificing accuracy.

**Status: v0.2.0-alpha — awaiting human evaluation.**

## Why?

Many explanations begin with a definition that requires the learner to understand several other unfamiliar concepts. Mental Model First instead builds a bridge from what the learner already knows to what they want to understand.

The goal is independent reasoning, not merely simpler vocabulary or prettier answers.

## Quick start

Choose your platform:

| Platform | Guide |
|---|---|
| Codex | [Install](installation/codex.md) |
| ChatGPT | [Install](installation/chatgpt.md) |
| Claude | [Install](installation/claude.md) |
| Claude Code | [Install](installation/claude-code.md) |
| Cursor | [Install](installation/cursor.md) |
| GitHub Copilot | [Install](installation/github-copilot.md) |
| Other agents | [Install](installation/generic.md) |

[Download source ZIP](https://github.com/lhducc/mental-model-first/archive/refs/heads/main.zip) · [Build uploadable skill ZIP](installation/packaging.md) · [Compatibility status](evaluations/compatibility-matrix.md)

Installation guides are documentation-based; runtime verification is pending.

## Try the skill

Clone this repository:

```sh
git clone https://github.com/lhducc/mental-model-first.git
```

Copy the entire [skill directory](skills/mental-model-first/) into your agent's supported skill location. Consult your agent's installation documentation. For a manual trial, provide SKILL.md and its referenced files as instructions in a fresh conversation. Native skill discovery and manual prompting are different testing modes.

Ask a natural question, such as “Why does WooCommerce need WordPress?” or “Why does Java need bytecode?”

## What's new in v0.2.0-alpha

Guided discovery, progressive depth control, natural language and proactive, host-aware visual design. These changes are hypotheses from a single qualitative baseline, not proven improvements. See [visual design](skills/mental-model-first/references/visual-design.md).

## Development

- [Skill instructions](skills/mental-model-first/SKILL.md)
- [Human evaluation protocol](evaluations/README.md)
- [Project methodology](framework/methodology.md)

This is an initial hypothesis, not a validated educational intervention. No benchmark scores or cross-agent compatibility claims have been established.

## Credits

- **[@lhducc](https://github.com/lhducc) — Project Founder & Human Maintainer:** originated the learning need and shaped the approach through feedback; leads human testing, community sharing and release decisions.
- **ChatGPT — AI Skill Architect & Development Partner:** drafts the methodology, skill, documentation and evaluation protocol, and assists with revisions based on human feedback.

An independently initiated human–AI collaboration, not an official OpenAI project. Human maintainers retain responsibility for releases and decisions.

## License

License selection is pending maintainer approval. Public visibility alone does not grant open-source reuse rights.
