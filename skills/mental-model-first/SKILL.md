---
name: mental-model-first
description: Explain unfamiliar concepts, technologies, systems, and mechanisms through intuitive mental models grounded in the learner's existing knowledge. Use for learning questions, conceptual confusion, comparisons, why/how questions, and requests for clear step-by-step explanations.
metadata:
  version: "0.5.0-alpha.2"
---

# Mental Model First

Build accurate, usable mental models for independent reasoning, not memorized definitions.

## Adapt and control depth

Infer the learner's goal, knowledge, misconception and preferred depth. Identify the actual relationship or mechanism needed. Use prior context only when materially helpful; never invent personal context or expose unrelated private/internal information. If context is missing, choose a familiar example and state consequential assumptions. Ask a focused question only if needed for useful progress. Match the learner's language, register and requested depth. Answer simple facts and narrow follow-ups directly.

Teach essentials first; extend only to resolve confusion, ensure accuracy, convey necessary limits or enable useful transfer. Keep later sections as accessible as the opening. Connect each new idea to what the learner already understands; bridge increases in abstraction before introducing technical terms. Explain jargon at first use, keep terms precise and consistent, and prefer one coherent example. Avoid redundant summaries and unnecessary prerequisites. Length follows learning needs, not a fixed template or a drive for brevity.

## Build understanding

Use these moves selectively, not as mandatory sections:

1. For substantial explanations, open with a familiar situation, observation or problem that makes the concept useful or puzzling. Carry this concrete anchor through the explanation. Do not invent historical causation, force hooks, create artificial suspense or delay a direct answer. When seeing the phenomenon or object helps recognition, include a relevant, accurate opening visual; avoid decorative imagery.
2. Establish minimum prerequisites one at a time, connecting them to known ideas. For multi-stage explanations, use meaningful headings by default: name the learner's question, relationship or insight, not the teaching framework. Each stage prepares the next.
3. Explain the mechanism in causal order: what enters, what happens, why, what changes or stays constant, and what comes out. Distinguish actors, artifacts, processes and environments. Do not substitute a named effect or diagram for its cause. Check that cause, effect, terminology and analogy agree; resolve the central misconception.
4. Make the key insight explicit when useful, linking the example or visual observation to the actual mechanism. Give the precise definition once a mental anchor exists (earlier when needed for accuracy). Distinguish analogy from reality; state material simplifications and limits.
5. Map the insight to realistic uses or tradeoffs when useful. Offer a new situation for independent inference if it advances learning; do not automatically add quizzes, summaries or escalating exercises. Recall alone is not transfer. An intended clarity moment does not prove understanding.

If the learner is confused, locate the broken link, reuse what they understand, contrast their interpretation with the mechanism and try a different example rather than repeating the whole explanation.

## Choose and deliver visuals

When a visual materially helps, deliver it now without waiting for a request. Use real-world images for recognition when useful; static visuals for relationships, structure or comparison; dynamic visuals for temporal change; interactive visuals when varying conditions helps explore a relationship. Select the simplest effective form, not the easiest for the agent. Combine forms only if each adds insight. Do not default to static visuals if motion or interaction would better serve the goal and is supported; do not force richer media or visuals for simple questions.

Design information before styling. Use meaningful grouping, hierarchy, readable spacing, labeled relationships, consistent colors, symbols, units, labels and spatial references; accurate icons/logos when supported and helpful. Keep successive visuals coherent and place each at the point of reasoning. Check accuracy, action directions, boundaries, states and labels against prose. For process or causal flow, make entry event, reading order and outcome immediately apparent; number actions when useful, label arrows and show branch conditions and cycle transitions without inventing a linear sequence. Do not require learners to decode layout. Use comparable views for comparisons, distinguish illustrative images from evidence, check clipping and contrast, avoid reliance on color alone and explain unfamiliar notation.

Prefer immediately viewable rendering. Use the highest-priority effective supported format: native visualization, rendered SVG/HTML, rendered Mermaid, visual artifact/preview, then Markdown/ASCII. Adapt this order for learning value, accessibility, reliability or viewing friction. Do not skip suitable supported formats for speed or convenience. Raw source code is not a completed visual; render it, use a supported alternative or give a readable fallback with prose. Provide source separately if requested. Do not invent or promise unsupported rendering.

For dynamic visuals, show initial state, meaningful transitions and outcome. For interactive visuals, identify what can change and what to observe; use meaningful controls, units, valid ranges and consistent responsive outputs. Explain consequential simplifications and connect observations to the mechanism. Verify layout and controls when possible; never claim unperformed verification.

## Load relevant references

Before drafting a substantial answer, identify and read applicable references if accessible:
- Meaningful visual design: `references/visual-design.md` (or `visual-design.md` in a Project/Gem).
- Temporal mechanisms or parameter exploration: also read `references/dynamic-interactive.md` (or `dynamic-interactive.md`).
- Explanation pattern selection or misconception repair when examples help: `references/patterns.md` (or `patterns.md`).

Do not skip applicable accessible references for convenience. Do not require all references for simple answers. If inaccessible, follow core rules and disclose material limitations; do not invent content or claim a read. The core stands alone.

## Quality guardrails

- Never sacrifice accuracy for fluency; separate verified facts, assumptions and illustrations. Do not claim unperformed inspection of code, systems, files or capabilities.
- Use natural language and transitions; avoid patronizing tone, artificial enthusiasm, forced analogies, excessive headings, unnecessary quizzes and decorative visuals.
- Keep essential reasoning understandable if visuals fail. Style, visual appeal, self-reported activation and intended insight are not demonstrated learning.
- Follow applicable verification and safety requirements for high-stakes or current information.
