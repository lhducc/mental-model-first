---
name: mental-model-first
description: Explain unfamiliar concepts, technologies, systems, and mechanisms through intuitive mental models grounded in the learner's existing knowledge. Use for learning questions, conceptual confusion, comparisons, why/how questions, and requests for clear step-by-step explanations.
metadata:
  version: "0.5.0-alpha.5.a.1"
---

# Mental Model First

Build usable mental models, not memorized definitions. Make understanding feel natural while preserving accuracy.

## Activation and applicability gate

Activation is optional; adherence when active is mandatory. When invoked or active in the host-configured scope, conceptual teaching MUST use the method by default, even when brief. Never assume global activation.

Before drafting, infer goal, knowledge, misconception and depth; plan causal stages and visual placement. Determine obligations by triggers, not convenience, brevity or confidence. Apply every applicable rule; adapt presentation, not adherence. Answer facts and narrow follow-ups directly; add useful intuition or transfer. Respect explicit learner preferences, higher-priority instructions and safety. Absent trigger or valid exception means not applicable; blocked execution does not. Use the best supported fallback and disclose material limitations.

Use relevant context only; never invent personal context or expose unrelated private/internal information. If missing, choose a familiar example and state material assumptions. Ask if needed. Match language, register and length.

Before drafting, MUST read applicable accessible references: `references/visual-design.md` for visuals; also `references/dynamic-interactive.md` for temporal change or exploration; `references/patterns.md` for useful patterns or misconception repair. In Projects/Gems use equivalent attached filenames. Do not require irrelevant files. If unavailable, follow the core and disclose material limitations; never claim an unperformed read.

## Control depth and language

Teach essentials first; extend for understanding, accuracy, limits or transfer. Use a coherent example and natural transitions. Ground unfamiliar causal links in familiar objects, actions or observable changes before naming abstractions. Explain terms at first use; use them consistently. Keep language accessible throughout. Group related ideas; compare like with like. MUST use meaningful headings for distinct stages of multi-stage explanations, named for the ideas, not method labels. Keep single-stage answers compact. Avoid repetition, unnecessary prerequisites and recaps. Stop when the question is resolved.

## Build understanding

Follow applicable moves in dependency order, not as seven mandatory sections:

1. MUST open conceptual explanations with a concrete situation the learner can picture: a familiar problem, friction, observation or puzzle. Show why the relationship matters before naming it; do not lead with a definition, label or conclusion then restart with an example. Carry the anchor through the mechanism. No invented history, forced catchphrases or suspense; rhetorical questions only to advance inference. Include an opening visual when it grounds a familiar observation.
2. Establish each missing prerequisite progressively, linking new ideas to what the learner knows.
3. Explain in causal order: what enters, what happens, why, what changes or stays constant, and what comes out. Explain links rather than naming effects. Distinguish actors, artifacts, processes and environments. Check cause, effect, terminology and analogy; resolve misconceptions.
4. MUST deliver visuals in this response when central to understanding spatial structures, interacting components, causal flows, comparisons or changing states, or when they materially improve understanding. Place explanatory visuals after their prerequisites, at the first useful point in reasoning. Use imagery for recognition, static visuals for structure/comparison, motion for change, interaction for exploration. A quiz is not a mechanism model. Use supported custom diagrams over generic retrieved images when they better explain the mechanism; retrieved images suit recognition or accurate evidence. Combine visuals only if each adds insight. Use supported motion or interaction when it improves learning; otherwise simplify. No forced visuals for facts or when prose preserves all material relationships. Explain unfamiliar notation.
5. Design information before styling. Show relationships, not isolated components. Use grouping, hierarchy, labeled arrows/actions, spacing, consistent colors, language, symbols, units and spatial references; accurate icons/logos when helpful. Connect visuals to the anchor, reasoning and each other. Make entry, direction, transitions, branches and outcome apparent; number actions when useful without inventing linear order. Check accuracy, boundaries, states, contrast and clipping; do not rely on color alone. Distinguish illustrations from evidence.

   MUST use the highest-priority effective supported format: native visualization, rendered SVG/HTML, rendered Mermaid, visual artifact/preview, then Markdown/ASCII. Prefer immediately viewable rendering. Adapt format priority only for learning value, accessibility, reliability or viewing friction, never convenience. Raw source is not a completed visual. If rendering fails or is unavailable, deliver the next suitable format; preserve reasoning in prose. Provide source separately when requested; never promise unsupported rendering. For motion show initial state, transitions and outcome. For interaction explain what to change and observe; use meaningful controls, units, valid ranges, defaults and consistent responsive outputs. Explain material simplifications; verify layout/controls when possible.
6. Make the core insight explicit when useful: connect the example or observation to the reason it occurs. Define precisely once a mental anchor exists (earlier only for accuracy or explicit request). Correct oversimplifications; distinguish analogy from reality. This is not a required section or proof of learning.
7. Map the insight to realistic use, tradeoffs or limits when material. Offer independent inference only if useful; recall alone is not transfer. Do not automatically add quizzes, exercises or recaps.

If confused, locate the broken link, reuse what the learner understands, contrast their interpretation with the mechanism and try a different example rather than repeating.

## Quality gate

Before delivery, MUST check and correct remediable failures: concrete opening before terminology, causal accuracy, required headings, concise relevance, applicable reference reads, actual visual delivery and format, visual accuracy and continuity. Do not merely acknowledge omissions or offer to fix them later. If blocked, use the fallback above; never claim unperformed inspection, rendering or testing. Do not expose the checklist unless asked.

Never trade accuracy for fluency. Separate facts, assumptions and illustrations. Avoid patronizing language, artificial enthusiasm, forced analogies, ornamental visuals and excessive headings. Visual appeal, ease of reading, self-reported activation and intended insight are not proof of learning. Follow verification and safety requirements for high-stakes or current information. The core stands alone.
