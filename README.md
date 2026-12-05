<div align="center">

<img src="assets/motion/untangling-v3-mobile.gif" alt="mental-model-first — From Chaos to Clarity." width="720">

# mental-model-first

*Understand deeply. Think independently.*

An Agent Skill that helps AI explain complex concepts through intuitive, accurate mental models.

**v0.4.1-alpha · Human evaluation in progress**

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

Understand deeply. Think independently.

*Visualization helps you see.*  
*A mental model helps you understand.*

## Experience the difference

**Why does dividing by one-half double a number?**

We often expect division to make a number smaller. So why does 3 divided by ½ give us 6?

**Without Skill:** To divide by a fraction, multiply by its reciprocal: 3 ÷ ½ = 3 × 2 = 6.

**With Skill:** Imagine you have three glasses of water, each holding one liter. Now pour all that water into smaller glasses, each holding only half a liter.

<p align="center">
  <img src="assets/visuals/experience-the-difference.gif" width="1000" alt="Comparison: Without Skill — remember 3 ÷ ½ = 3 × 2 = 6. With Skill — three full one-liter glasses each split into two full half-liter glasses. The total remains three liters.">
</p>

Three large glasses of water fill six smaller glasses.

**The amount of water stays the same. You simply need more glasses because each holds less water.**

That's why 3 divided by ½ equals 6.

*An illustration of the method, not a benchmark result.*

### Explore more complex mechanisms

- [**Message queues:** Why can a service accept a sudden burst of work without processing everything immediately?](examples/README.md#1-why-do-message-queues-help-a-busy-service)
- [**Heat pumps:** How can a heat pump deliver more heat than the electrical energy it uses?](examples/README.md#2-how-can-a-heat-pump-deliver-more-heat-than-the-electrical-energy-it-uses)

[Explore the illustrated explanations](examples/README.md). These are authored demonstrations of the method, not benchmark results.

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

**Using ChatGPT, Claude or Gemini on the web?** Share this repository URL with your AI to explore the skill, get evidence-aware model and usage guidance, and request installation assistance. See [AI discovery](DISCOVERY.md), [manifest](manifest.json), and [installation protocol](INSTALL.md). URL-based discovery and assisted installation are experimental; account limits and required confirmation still apply.

The skill itself needs no API key, server or dependencies.

| Platform | Installation guide |
|---|---|
| Codex | [Native skill](installation/codex.md) |
| ChatGPT | [Eligible native skills / Project](installation/chatgpt.md) · [Illustrated PDF (Vietnamese)](installation/MMF_ChatGPT_VI.pdf) |
| Claude | [Skill ZIP](installation/claude.md) · [Illustrated PDF (Vietnamese)](installation/MMF_Claude_VI.pdf) |
| Gemini | [Capability-aware setup](installation/gemini.md) · [Illustrated PDF (Vietnamese)](installation/MMF_Gemini_VI.pdf) |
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

## What's new in v0.4.1-alpha

Restores the complete v0.3.0-alpha teaching core, including dynamic and interactive visualization. Preserves web-first AI discovery, capability-aware recommendations, transparent account limitations and assisted installation introduced in v0.4.0-alpha. Runtime verification is pending.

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

Released under the [MIT License](LICENSE). You may use, modify and redistribute the project's original materials, subject to the license terms. Third-party trademarks and materials remain subject to their respective rights.

This is an independent project, not an official OpenAI project.
