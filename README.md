<div align="center">

# mental-model-first

**From Chaos to Clarity.**

*Understand deeply. Think independently.*

An experimental Agent Skill that helps AI build understanding, not just deliver explanations.

**v0.2.0-alpha · Human evaluation in progress**

[Get started](#get-started) · [How it works](#how-it-works) · [Evaluations](#evaluations) · [Tiếng Việt](README.vi.md)

</div>

---

## Knowing isn't understanding.

Imagine asking why Java needs bytecode. An answer begins with JVM, intermediate representation and JIT compilation. Each term may be accurate, yet each introduces another thing you need to understand first.

What if the explanation began with a problem you could already picture: running the same program on machines with different execution environments?

Now there is a reason to introduce a portable intermediate representation, a runtime and eventually the precise terminology.

That is the idea behind Mental Model First: connect what you know to what you need to understand, then make the explanation technically precise.

## Experience the difference

The following is an authored illustration of the method, **not a recorded model comparison**.

| Definition-first approach | Mental-model-first approach |
|---|---|
| An index is an auxiliary data structure used to accelerate database retrieval. | Imagine finding one customer in a million records. Without a suitable lookup structure, the database may need to examine many records. An index can give it a faster route to relevant rows. |
| Index maintenance introduces write overhead. | When a customer is added or an indexed value changes, the database must also maintain the index. Faster lookup can come at the cost of additional write work. |

The goal is not to avoid definitions. It is to give them a mental anchor, so the learner can reason about a new scenario — for example, whether an index is useful on a write-heavy table.

## How it works

```mermaid
flowchart LR
 A[Existing knowledge] --> B[Concrete problem]
 B --> C[Causal mental model]
 C --> D[Precise terminology]
 D --> E[Transfer to a new situation]
```

These are useful moves, not mandatory stages. The skill adapts to the question, learner context and requested depth; a narrow follow-up may need only a direct answer.

- **Adapt:** identify the actual confusion and relevant prior knowledge.
- **Build:** explain the mechanism in causal order with only necessary prerequisites.
- **Visualize:** show meaningful relationships when a supported visual helps.
- **Refine:** introduce accurate terminology, distinguish analogies from mechanisms and surface relevant limitations.
- **Transfer:** help the learner reason independently rather than memorize the answer.

Read the [skill instructions](skills/mental-model-first/SKILL.md), [methodology](framework/methodology.md) and [visual design guidance](skills/mental-model-first/references/visual-design.md).

## Get started

The skill itself needs no API key, server or dependencies.

| Platform | Installation guide |
|---|---|
| Codex | [Native skill](installation/codex.md) |
| ChatGPT | [Eligible native skills / Project](installation/chatgpt.md) |
| Claude | [Skill ZIP](installation/claude.md) |
| Claude Code | [Native skill](installation/claude-code.md) |
| Cursor | [Native skill](installation/cursor.md) |
| GitHub Copilot | [Supported surfaces](installation/github-copilot.md) |
| Other agents | [Generic setup](installation/generic.md) |

Installation paths are documentation-based; runtime verification is pending. See the [compatibility matrix](evaluations/compatibility-matrix.md).

```sh
git clone https://github.com/lhducc/mental-model-first.git
```

Copy the entire [skill directory](skills/mental-model-first/) into your agent's supported skill location according to its guide. For a manual trial, provide SKILL.md and its referenced files as instructions in a fresh conversation. Manual prompting is not native skill discovery.

[Download source ZIP](https://github.com/lhducc/mental-model-first/archive/refs/heads/main.zip) · [Build an uploadable skill ZIP](installation/packaging.md)

Try asking: “Why does Java need bytecode?” or “Why do database indexes speed up queries but slow down some writes?”

## Evaluations

A fluent explanation is not evidence that someone learned. We want to measure accuracy, clarity, causal understanding, context adaptation, efficiency and transfer.

The repository does not yet contain recorded trial results. No benchmark scores, validated educational gains or cross-agent compatibility claims have been established.

[Human evaluation protocol](evaluations/README.md) · [Compatibility tracking](evaluations/compatibility-matrix.md)

## What's new in v0.2.0-alpha

Guided discovery, progressive depth control, natural language and proactive host-aware visualization. These are hypotheses from a single qualitative baseline, not proven improvements.

## Explore the project

| Area | Purpose |
|---|---|
| [skills/](skills/mental-model-first/) | Portable skill and references |
| [framework/](framework/methodology.md) | Working methodology |
| [installation/](installation/README.md) | Platform-specific setup |
| [evaluations/](evaluations/README.md) | Evaluation protocol and compatibility |
| [BRAND.md](BRAND.md) | Brand and motion direction |

## Credits

- **[@lhducc](https://github.com/lhducc) — Project Founder & Human Maintainer:** originated the learning need and shaped the approach through feedback; leads human testing, community sharing and release decisions.
- **ChatGPT — AI Skill Architect & Development Partner:** drafts the methodology, skill, documentation and evaluation protocol, and assists with revisions based on human feedback.

An independently initiated human–AI collaboration, not an official OpenAI project. Human maintainers retain responsibility for releases and decisions.

## License

License selection is pending maintainer approval. Public visibility alone does not grant open-source reuse rights.
