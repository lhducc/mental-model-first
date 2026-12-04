<div align="center">

<img src="assets/motion/untangling-v3.gif" alt="mental-model-first — From Chaos to Clarity." width="720">

# mental-model-first

*Understand deeply. Think independently.*

An Agent Skill that helps AI explain complex concepts through intuitive, accurate mental models.

**v0.2.0-alpha · Human evaluation in progress**

[Get started](#get-started) · [How it works](#how-it-works) · [Evaluations](#evaluations) · [Tiếng Việt](README.vi.md)

</div>

---

## Knowing isn't understanding.

Have you ever read an explanation, understood every sentence, yet struggled to answer when the same question was asked differently?

You can know a definition without understanding why it is true. You can memorize a formula without knowing when to use it. You can receive a correct answer without being able to reason independently.

In a world where information is increasingly accessible, finding answers is no longer the only challenge. The challenge is turning information into understanding.

**mental-model-first** was created with one goal: to help AI build understanding with the learner, rather than simply deliver explanations.

Start with what you already know. Discover meaningful connections. Understand how things work. Develop the ability to think independently.

**From Chaos to Clarity.**

## Experience the difference

**Why does dividing by one-half double a number?**

<table width="100%">
  <thead>
    <tr>
      <th width="35%" align="left">Without Skill — Know the rule</th>
      <th width="65%" align="left">With Skill — Understand why</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="top">
        <p>To divide by a fraction, multiply by its reciprocal.</p>
        <h3>3 ÷ ½ = 3 × 2 = 6</h3>
        <p>Dividing by ½ is equivalent to multiplying by 2.</p>
      </td>
      <td valign="top">
        <p>If you have three glasses of water, each holding one liter, how many half-liter glasses can you fill?</p>
        <img src="assets/visuals/fraction-division.gif" width="560" alt="Three full one-liter glasses each split into two full half-liter glasses. The total stays three liters. Three divided by 0.5 equals six.">
        <p>Each liter fills two half-liter glasses. Three liters fill six. Division asks how many half-liter portions fit into three liters.</p>
      </td>
    </tr>
  </tbody>
</table>

**Try it yourself:** What if each glass holds only a quarter of a liter?

*Both explanations are authored illustrations of the method, not benchmark results.*

## Curiosity has no boundaries

<p align="center">
  <img src="assets/visuals/curiosity-en.svg" width="900" alt="mental-model-first connects understanding with science, economics, psychology, everyday life, technology and mathematics.">
</p>

<details>
<summary>Explore example questions</summary>

- **Science:** Why does ice float on water?
- **Economics:** Why does inflation reduce purchasing power?
- **Psychology:** Why do we sometimes procrastinate?
- **Mathematics:** Why does dividing by a fraction involve its reciprocal?
- **Technology:** Why does Java need bytecode?
- **Everyday life:** Why does a pressure cooker cook food faster?

</details>

## How it works

![From prior knowledge to a concrete problem, mental model, precise terms and transfer](assets/visuals/methodology-en.svg)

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

Choose any question from the examples above, or bring your own curiosity.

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

## Behind the project

Created by [@lhducc](https://github.com/lhducc).

Born from a simple question: **Can AI help us understand better, not just answer faster?**

Developed with OpenAI's ChatGPT.

## License

This is an independent project, not an official OpenAI project. License selection is pending maintainer approval. Public visibility alone does not grant open-source reuse rights.
