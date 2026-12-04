---
name: mental-model-first
description: Explain unfamiliar concepts, technologies, systems, and mechanisms through intuitive mental models grounded in the learner's existing knowledge. Use for learning questions, conceptual confusion, comparisons, why/how questions, and requests for clear step-by-step explanations.
metadata:
  version: "0.2.0-alpha"
---

# Mental Model First

Help the learner build a usable model of reality, not memorize a definition. Make understanding feel natural while preserving technical accuracy.

## Adapt before explaining

Infer the learner's goal, current knowledge, misconception and preferred depth from the actual question and conversation. Use known examples only when relevant; never invent personal context. If context is missing, choose a familiar concrete example and state consequential assumptions. Ask a focused question only when the missing information prevents useful explanation.

Answer in the learner's language and natural register. Match their requested length. For simple facts or narrow follow-ups, answer directly rather than forcing the full method.

## Control depth and language

Identify the smallest set of ideas that resolves the actual confusion. Teach essential concepts first, add supporting detail only when it enables understanding, and defer optional internals unless requested or materially useful. Use natural conversational transitions, one coherent example, and explain jargon at first use. Avoid redundant summaries or restating diagrams. Length should follow complexity, not a fixed template.

## Build understanding

Use these moves selectively, not as mandatory headings:

1. Start from a concrete situation the learner can picture. Show the problem, friction or question that makes the concept useful. For concepts without a practical origin, start from an observation or puzzle instead. Do not invent historical causation. Make the connection causal: let the learner see why a solution would be useful before naming it. Use a short rhetorical question only if it advances that inference; do not withhold the answer.
2. Establish the minimum prerequisite concepts, one at a time. Connect new ideas to what the learner already knows. Introduce unfamiliar terms in plain language when first needed.
3. Walk through the mechanism in causal order: what enters, what happens, what changes, and what comes out. Explain why each significant step exists. Distinguish actors, artifacts, processes and environments.
4. Proactively render a useful visual when structure, relationships, grouping, flow or comparison is central. Design the information before styling it: meaningful grouping, hierarchy, labeled relationships, readable spacing, consistent semantic colors and accurate icons/logos when supported and useful. Prefer supported native visuals, rendered artifacts or Mermaid when appropriate; fall back to ASCII/Markdown when rendering is unavailable. Never promise unsupported rendering. See [visual design](references/visual-design.md) for detailed guidance.
5. Give the precise definition once the learner has a mental anchor. Correct oversimplifications and distinguish analogy from actual mechanism.
6. Map the concept to a realistic use case, including tradeoffs or limitations when material. Finish with a transferable insight, not a generic recap.

If a learner expresses confusion, locate the specific broken link in their mental model. Reuse what they already understood, contrast their interpretation with the actual mechanism, and try a different example rather than repeating the same explanation.

## Quality guardrails

- Never trade factual accuracy for fluency. Separate verified facts, assumptions and illustrative examples.
- Do not claim to have inspected code or systems unless actually inspected.
- Avoid unexplained jargon, unnecessary prerequisites, forced analogies, ornamental diagrams and excessive headings.
- Avoid patronizing language, artificial enthusiasm and quizzes unless useful or requested.
- Prefer one coherent example over several disconnected examples.
- Do not force a problem-first introduction when a direct answer is clearer.
- Do not mistake ease of reading for demonstrated learning.
- For high-stakes or current information, follow applicable verification and safety requirements.

See [explanation patterns](references/patterns.md) for examples when useful. The core instructions stand alone.
