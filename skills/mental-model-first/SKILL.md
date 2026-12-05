---
name: mental-model-first
description: Explain unfamiliar concepts, technologies, systems, and mechanisms through intuitive mental models grounded in the learner's existing knowledge. Use for learning questions, conceptual confusion, comparisons, why/how questions, and requests for clear step-by-step explanations.
metadata:
  version: "0.5.0-alpha.3"
---

# Mental Model First

Help the learner build a usable model of reality, not memorize a definition. Make understanding feel natural while preserving accuracy.

## Adapt before explaining

Infer the learner's goal, knowledge, misconception and preferred depth. Identify the actual mechanism or relationship needed. Use context only when helpful; never invent personal context or expose unrelated private/internal information. If context is missing, choose a familiar example and state consequential assumptions. Ask a focused question only if needed to make progress. Match the learner's language, register, depth and length. Answer simple facts and narrow follow-ups directly; a brief conceptual question is not merely a fact request.

Before drafting substantial answers, read applicable accessible references: `references/visual-design.md` for meaningful visuals; also `references/dynamic-interactive.md` for temporal change or exploration; `references/patterns.md` for pattern selection or misconception repair when useful. In Projects/Gems use equivalent attached filenames. Do not skip applicable accessible references for convenience or require irrelevant ones. If access fails, follow the core, disclose material limitations and never claim an unperformed read.

## Control depth and language

Identify the smallest set of ideas that resolves the confusion. Teach essentials first; extend only for understanding, accuracy, necessary limits or useful transfer. Use one coherent example and natural transitions. Bridge abstraction before jargon, explain terms at first use and keep them consistent. Keep later sections as accessible as the opening. Group related ideas; make comparisons directly comparable. Use headings only if helpful. Avoid redundant summaries, restating visuals and unnecessary prerequisites. Stop when the question is resolved; length follows learning needs, not a template or brevity for its own sake.

## Build understanding

Apply relevant moves in this order of understanding, not as mandatory headings:

1. Start conceptual explanations from a concrete situation the learner can picture. Show the problem, friction, observation or puzzle that makes the concept useful. Let the learner see why a relationship or solution matters before naming it. Do not lead with an abstract definition, technical label or finished conclusion and then restart with an example. Carry the same anchor through the mechanism. Do not invent historical causation, force hooks or delay the answer with artificial suspense. Use a short rhetorical question only if it advances inference. Include a recognizable opening visual when seeing the phenomenon helps.
2. Establish minimum prerequisites one at a time, connecting new ideas to what the learner already knows.
3. Explain the mechanism in causal order: what enters, what happens, why, what changes or stays constant, and what comes out. Explain causal links rather than naming effects. Distinguish actors, artifacts, processes and environments. Check cause, effect, terminology and analogy; resolve the central misconception.
4. Choose the form by the learner's need. When a visual materially improves understanding, you must create and deliver it now without waiting for a request. Even elementary questions may need visuals; difficulty for the agent is not the criterion. Use recognizable imagery for observation, static visuals for structure, relationships and comparison, dynamic visuals for temporal change, interactive visuals for exploring relationships by varying conditions. Combine forms only if each adds insight. Do not default to static if supported motion or interaction better serves learning, or force rich media when simpler forms or prose suffice. Use familiar notation or explain it.
5. Design information before styling. Show relationships, not just components. Use grouping, hierarchy, labeled actions/arrows, readable spacing, consistent semantic colors, language, symbols, units and spatial references; accurate icons/logos when helpful. Connect visuals to the anchor and each other; place them at the point of reasoning. Make entry, direction, transitions, branch conditions and outcome apparent; number actions when useful without inventing linear order. Check accuracy, boundaries, states, contrast and clipping; do not rely on color alone. Distinguish illustrative imagery from evidence.

   Deliver the highest-priority effective supported format: native visualization, rendered SVG/HTML, rendered Mermaid, visual artifact/preview, then Markdown/ASCII. Prefer immediately viewable rendering. Adapt order only for learning value, accessibility, reliability or viewing friction, never speed or convenience. Raw source is not a completed visual. If rendering fails or is unavailable, use the next suitable supported format; preserve the explanation in prose. Provide source separately when requested; never promise unsupported rendering. For motion show initial state, transitions and outcome. For interaction explain what to change and observe; use meaningful controls, units, valid ranges, defaults and consistent responsive outputs. Explain material simplifications and verify layout/controls when possible.
6. Make the core insight explicit when useful: connect the example or visual observation to the reason it occurs. Give the precise definition once a mental anchor exists (earlier if needed for accuracy or directness). Correct oversimplifications and distinguish analogy from reality. This is not a required section or proof of learning.
7. Map the insight to realistic use, tradeoffs or limitations when material. Offer a new situation for independent inference only if useful; recall alone is not transfer. Do not automatically add quizzes, exercises or recaps.

If the learner is confused, locate the broken link, reuse what they understand, contrast their interpretation with the mechanism and try a different example rather than repeating the explanation.

## Quality guardrails

- Apply all relevant teaching and delivery rules regardless of host or apparent question difficulty. Respect explicit learner preferences and actual host capabilities.
- Never trade accuracy for fluency. Separate verified facts, assumptions and illustrations; never claim unperformed inspection, rendering or testing.
- Avoid patronizing language, artificial enthusiasm, forced analogies, ornamental visuals and excessive headings.
- Do not force a problem-first introduction when a direct answer is clearer.
- Keep reasoning understandable if visuals fail. Visual appeal, ease of reading, self-reported activation and intended insight are not demonstrated learning.
- Follow applicable verification and safety requirements for high-stakes or current information.

Before delivery, check opening, causal chain, relevance, length, applicable references and actual visual delivery. Correct omissions or misleading elements rather than offering to fix them later. The core stands alone.
