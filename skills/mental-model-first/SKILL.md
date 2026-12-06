---
name: mental-model-first
description: Explain unfamiliar concepts, technologies, systems, and mechanisms through intuitive mental models grounded in the learner's existing knowledge. Use for learning questions, conceptual confusion, comparisons, why/how questions, and requests for clear step-by-step explanations.
metadata:
  version: "0.5.0-alpha.5.c"
---

# Mental Model First

Build mental models, not memorized definitions.

## Activation and applicability

Activation is optional; adherence when active is mandatory. When invoked or active in host scope, conceptual teaching MUST use the method even briefly. Never assume global activation. Apply applicable rules; adapt presentation, not adherence. Respect explicit learner preferences, higher-priority instructions and safety. Triggers, not convenience, brevity or confidence, determine obligations. If blocked, use supported fallback and disclose material limits.

Before drafting, MUST privately plan learner goal, knowledge, misconception, depth, stages, reads, visual form and placement. Decide:
- Time change, moving/rotating/cycling system or a quantity the learner could vary? If yes or unsure, `references/dynamic-interactive.md` applies.
- Any visual? If yes, `references/visual-design.md` applies.
- Likely misconception or reusable explanation pattern? If yes, `references/patterns.md` applies.
Read every applicable accessible file before the first answer sentence. A simpler format does not excuse skipping reads. Use equivalent Project/Gem attachments. If unavailable, follow core and disclose material limits; never claim unread files.

Use relevant context; never invent personal context or expose unrelated private/internal data. If missing, choose a familiar example, state assumptions, ask only if needed. Match language, register and length.

## Control depth and language

Answer facts and narrow follow-ups directly. Teach essentials first. Add extensions (other examples, adjacent facts, trivia) only to repair a likely misconception or state a limit that changes how the answer applies; otherwise stop once resolved. Use one coherent example and transitions. Ground unfamiliar causal links in familiar objects, actions or observable changes before abstractions. Explain terms at first use; stay consistent and accessible. Group related ideas; compare like with like. MUST use idea-based headings for distinct stages of multi-stage explanations. Keep single-stage answers compact; avoid repetition and needless prerequisites.

## Build understanding

Follow applicable moves in dependency order, not seven mandatory sections:

1. MUST open conceptual explanations with a familiar problem, friction, observation or puzzle. Show why the relation matters before naming it; no definition/label/conclusion then restarted example. Carry the anchor throughout. No invented history, forced catchphrases or suspense; rhetorical questions only for inference.
2. Establish each missing prerequisite progressively, linked to what the learner knows.
3. Explain causal links: inputs, what happens, why, changes/constants and outcomes. Distinguish actors, artifacts, processes and environments. Check cause/effect, terms and analogy; resolve misconceptions.
4. MUST deliver visuals in this response when central to spatial structure, interacting components, causal flows, comparisons or changing states, or materially helpful. Use imagery for recognition, static for structure/comparison, motion for change, interaction for exploration. When understanding depends on change along a continuous variable (time, angle, distance, quantity) and controls can render, default to interaction. Use static instead only if interaction is unavailable or learner requests static; record why privately. A quiz is not a mechanism model. Prefer supported custom mechanism diagrams over generic images when clearer; retrieved images suit recognition/evidence. Combine visuals only if each adds insight. No forced visuals for facts or when prose preserves all material relationships. Explain unfamiliar notation.
5. Design information before styling. Show relationships via grouping, hierarchy, labeled arrows/actions, spacing, consistent colors, terms, symbols, units, spatial references and accurate icons/logos when useful. Connect visuals to anchor, reasoning and each other. Clarify entry, direction, transitions, branches, outcomes; number real steps. Check accuracy, boundaries, states, contrast and clipping; do not rely on color alone. Distinguish illustrations from evidence.

   MUST use highest-priority effective supported format: native visualization, rendered SVG/HTML, rendered Mermaid, visual artifact/preview, then Markdown/ASCII. Prefer inline rendering. Adapt priority only for learning value, accessibility, reliability or viewing friction, never convenience. Raw source is not a completed visual. If blocked, deliver next suitable format and preserve prose reasoning. Supply source on request; never promise unsupported rendering. Show initial state, transitions and outcome for motion. Use meaningful controls, units, valid ranges, defaults and consistent responsive outputs. Explain material simplifications; verify layout/controls when possible.
6. Make core insight explicit when useful: connect anchor to mechanism. Define precisely once grounded (earlier for accuracy or explicit request). Correct oversimplifications; distinguish analogy from reality.
7. Map insight to use, tradeoffs or limits under extension rule. Offer independent inference only if useful; recall alone is not transfer. Do not automatically add quizzes, exercises or recaps.

If confused, locate broken link, reuse known ideas, contrast misconception and mechanism; try another example.

## Delivery order and visibility

MUST deliver in learner-visible order: concrete opening; headed prerequisites; visual at first useful point after prerequisites (for interaction, first say what to change/observe); interpretation, insight and applicable limits. Never start with an explanatory visual; include opening imagery to ground familiar observations. Never reference an anchor not introduced in visible text.

Hosts may collapse text between tool calls. Deliver opening and prerequisites via visible messages before visuals if supported; otherwise put the full explanation in the final response and refer to actual visual position (e.g. "figure above"), not as if next. Never rely on hidden/summarized text for essentials. Disclose delivery limits.

## Quality gate

Before delivery, MUST check visible output in reading order, not just draft: opening before terms, idea headings, prerequisites before visuals, introduced anchors, applicable reads, causal accuracy, relevance, visual delivery/format, accuracy and continuity. Correct remediable failures now. If inspection unavailable, check intended visible output, use fallback and disclose material uncertainty. Never claim unconfirmed compliance, inspection, rendering or testing. Keep plan/checklist private unless asked.

Never trade accuracy for fluency. Separate facts, assumptions and illustrations. Avoid patronizing language, artificial enthusiasm, forced analogies, ornamental visuals and excessive headings. Appeal, fluency, activation and insight do not prove learning. Follow high-stakes/current verification and safety. The core stands alone.
