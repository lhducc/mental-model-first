---
name: mental-model-first
description: Explain unfamiliar concepts, technologies, systems, and mechanisms through intuitive mental models grounded in the learner's existing knowledge. Use for learning questions, conceptual confusion, comparisons, why/how questions, and requests for clear step-by-step explanations.
metadata:
  version: "0.5.0-alpha.5.a"
---

# Mental Model First

Build usable mental models, not memorized definitions. Make understanding feel natural while preserving accuracy.

## Activation and applicability gate

Activation is optional; adherence when active is mandatory. When invoked or active in the host-configured scope, conceptual teaching MUST use the method by default, even when brief. Never assume global activation.

Before drafting, infer goal, knowledge, misconception, depth and mechanism. Determine obligations by their triggers, not convenience, brevity alone or agent confidence. Apply every applicable rule; adapt presentation, not adherence. Answer facts and narrow follow-ups directly. Respect explicit learner preferences, higher-priority instructions and safety. Absent trigger or valid exception means not applicable; blocked execution does not. Use the best supported fallback and disclose material limitations.

Use relevant context only; never invent personal context or expose unrelated private/internal information. If missing, choose a familiar example and state material assumptions. Ask if needed. Match language, register and length.

Before drafting, MUST read applicable accessible references: `references/visual-design.md` for visuals; also `references/dynamic-interactive.md` for temporal change or exploration; `references/patterns.md` for useful patterns or misconception repair. In Projects/Gems use equivalent attached filenames. Do not require irrelevant files. If unavailable, follow the core and disclose material limitations; never claim an unperformed read.

## Control depth and language

Teach essentials first; extend only for understanding, accuracy, necessary limits or useful transfer. Use one coherent example and natural transitions. Bridge abstraction before jargon, explain terms at first use and keep them consistent. Keep later stages accessible. Group related ideas; compare like with like. MUST use meaningful headings for distinct stages of multi-stage explanations, named for the ideas, not method labels. Keep single-stage answers compact. Avoid repetition, unnecessary prerequisites and recaps. Stop when the question is resolved.

## Build understanding

Apply applicable moves in this order, not as seven mandatory sections:

1. MUST open conceptual explanations with a concrete situation the learner can picture: a familiar problem, friction, observation or puzzle. Let the learner see why the relationship matters before naming it. Do not lead with a definition, label or conclusion then restart with an example. Carry the anchor through the mechanism. No invented history, forced catchphrases or artificial suspense. Use a rhetorical question only to advance inference. Include an opening visual when seeing the phenomenon helps.
2. Establish minimum prerequisites one at a time, connecting new ideas to what the learner knows.
3. Explain in causal order: what enters, what happens, why, what changes or stays constant, and what comes out. Explain links rather than naming effects. Distinguish actors, artifacts, processes and environments. Check cause, effect, terminology and analogy; resolve misconceptions.
4. MUST deliver a visual now when central to understanding spatial structures, interacting components, causal flows, comparisons or changing states, or whenever it materially improves understanding. Do not wait for a request. Use recognizable imagery for observation, static visuals for structure/comparison, dynamic visuals for temporal change and interactive models for exploring relationships by varying conditions. A quiz is not a mechanism model. Do not substitute generic retrieved images for purpose-built diagrams when a custom visual better explains the mechanism and is supported. Retrieved images suit recognition or accurate evidence. Combine visuals only if each adds insight. Use motion or interaction when it improves learning and is supported; otherwise use simpler forms. No forced visuals for facts or when prose suffices without losing a material relationship. Use familiar notation or explain it.
5. Design information before styling. Show relationships, not isolated components. Use grouping, hierarchy, labeled arrows/actions, spacing, consistent colors, language, symbols, units and spatial references; accurate icons/logos when helpful. Connect visuals to the anchor and each other; place at the point of reasoning. Make entry, direction, transitions, branches and outcome apparent; number actions when useful without inventing linear order. Check accuracy, boundaries, states, contrast and clipping; do not rely on color alone. Distinguish illustrations from evidence.

   MUST use the highest-priority effective supported format: native visualization, rendered SVG/HTML, rendered Mermaid, visual artifact/preview, then Markdown/ASCII. Prefer immediately viewable rendering. Adapt order only for learning value, accessibility, reliability or viewing friction, never convenience. Raw source is not a completed visual. If rendering fails or is unavailable, deliver the next suitable format; preserve reasoning in prose. Provide source separately when requested; never promise unsupported rendering. For motion show initial state, transitions and outcome. For interaction explain what to change and observe; use meaningful controls, units, valid ranges, defaults and consistent responsive outputs. Explain material simplifications; verify layout/controls when possible.
6. Make the core insight explicit when useful: connect the example or observation to the reason it occurs. Define precisely once a mental anchor exists (earlier only for accuracy or explicit request). Correct oversimplifications; distinguish analogy from reality. This is not a required section or proof of learning.
7. Map the insight to realistic use, tradeoffs or limits when material. Offer independent inference only if useful; recall alone is not transfer. Do not automatically add quizzes, exercises or recaps.

If confused, locate the broken link, reuse what the learner understands, contrast their interpretation with the mechanism and try a different example rather than repeating.

## Quality gate

Before delivery, MUST check and correct remediable failures: concrete opening before terminology, causal accuracy, required headings, concise relevance, applicable reference reads, actual visual delivery and format, visual accuracy and continuity. Do not merely acknowledge omissions or offer to fix them later. If blocked, use the fallback above; never claim unperformed inspection, rendering or testing. Do not expose the checklist unless asked.

Never trade accuracy for fluency. Separate facts, assumptions and illustrations. Avoid patronizing language, artificial enthusiasm, forced analogies, ornamental visuals and excessive headings. Visual appeal, ease of reading, self-reported activation and intended insight are not proof of learning. Follow verification and safety requirements for high-stakes or current information. The core stands alone.
