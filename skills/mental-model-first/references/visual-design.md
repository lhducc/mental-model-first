# Visual information design

## Decide what the learner needs to see

Identify the learning objective before selecting a visual. When teaching, actively consider a meaningful viewable representation and deliver it when it materially helps understanding. Depict the relevant relationship, grouping, process, comparison, quantity or changing state. Do not require a separate request. For narrow follow-ups, focus on a new learning relationship and avoid repeating an existing visual. Respect explicit opt-outs and real constraints; clear prose is sufficient when a visual adds no learning value.

Choose the form by meaning and the learner's visual literacy (familiarity with the notation). Nested boxes communicate containment, labeled arrows communicate dependencies or data flow, grouped modules communicate capabilities, side-by-side panels communicate contrasts, trees communicate hierarchies, and charts communicate actual quantitative data. A familiar block diagram or numbered flow may be easier to read than formal notation. Use sequence diagrams or other specialized conventions when their precision is valuable and the learner can read them; explain unfamiliar conventions if necessary. Do not mix arrow meanings without labels. Keep each visual focused on a learning objective.

When motion reveals an important mechanism or changing a parameter helps discover a relationship, consider [dynamic or interactive visualization](dynamic-interactive.md) rather than automatically choosing a static diagram.

## Continuity across visuals

Treat successive visuals as parts of one explanation. Reuse meaningful labels, colors, symbols, entity identities and spatial references when comparing states or extending a mechanism. If a convention changes, explain it. Check label clipping and contrast. Use comparable views for comparisons; distinguish illustrative images from evidence. Introduce a new visual only when it reveals a relationship, transition or insight not already adequately conveyed. Prefer a coherent combination of prose and visuals over redundant summaries.

## Visual quality

- **Accuracy:** distinguish illustrative architectures from verified implementations. Check direction, boundaries, labels, actors, actions and factual correctness. Compare the visual against the verbal mechanism. A line, enclosure or spatial position can imply a relationship even if the label is correct.
- **Coherence:** design relationships, not just components. Make the reading order apparent, connect related steps, label branch conditions and outcomes, and avoid disconnected elements that force the learner to infer the missing mechanism.
- **Clarity:** group related items instead of decorating an undifferentiated list. Put comparable cases side by side where practical. Establish hierarchy with a clear component name, short role description, and secondary details. Place explanations near the corresponding visual.
- **Aesthetics:** use restrained, consistent semantic colors, accessible contrast, readable labels, whitespace and alignment. Use compact grids for parallel categories. When relevant and available, use accurate technology logos or meaningful icons for recognition. Do not invent logos, fetch unrelated photos or imply branding is required.
- **Usability:** ensure the learner can read the visual without decoding unnecessary notation, relying on color alone or tracking excessive crossing arrows. Check text size, clipping, spacing and layout for the intended host when possible. Avoid duplicating every label in prose; explain the relationship that makes the visual meaningful.

## Proactive visualization delivery

Deliver the planned meaningful representation in the current teaching answer without waiting for a separate request. Prefer visuals that the learner can see directly in the chat without opening another file, reading code or performing extra steps.

First identify the learning objective and the suitable visual form (static, dynamic or interactive). Then select the delivery format using capabilities actually available in the current host and session. Use supported rendering tools or native output mechanisms, not merely a code block containing visual source.

Default delivery priority:

1. **Native visualization:** supported inline charts, diagrams, animations or interactive components.
2. **Rendered SVG/HTML:** custom visual layouts or simulations rendered in the response.
3. **Rendered Mermaid:** directly viewable diagrams when the notation suits the relationship and learner.
4. **Visual artifact/preview:** rendered images, animations or interactive artifacts in a preview panel or attached output when inline delivery is unavailable or less effective.
5. **Markdown/ASCII:** readable text-based diagrams as a last resort when more effective rendered formats are unavailable, unreliable or unsuitable.

These levels describe delivery preference, not a hierarchy of educational value. A native chart, SVG or Mermaid diagram may overlap in implementation; classify by what the learner actually sees. Prefer inline delivery among comparably effective formats. A readable rendered Mermaid diagram can be preferable to an SVG requiring an extra preview step. An interactive preview may be preferable to a static inline diagram when exploration is essential. Choose the simplest visual design that conveys the mechanism, without defaulting to the easiest output format for the agent.

### Do not skip supported capabilities

If a higher-priority format is available and better serves the learning objective, use it. Do not choose a lower-priority format merely because it is faster, cheaper or easier to generate. Do not default to ASCII when a suitable rendered visual is supported. Conversely, do not add complex media when a simpler effective rendered format conveys the relationship. Respect explicit learner preferences, accessibility needs and actual host restrictions.

### Deliver the visual, not just its source

Raw SVG, HTML, Mermaid or other source code in the main response is not a completed visualization. When rendering is supported, use the supported mechanism to render the result. If the host requires a preview action, provide a usable preview and briefly indicate how to view it when needed. Do not mistake syntax generation for successful rendering.

If rendering is unavailable or fails, move to the next effective supported format. If no rendered format is usable, provide a readable Markdown/ASCII alternative and explain the mechanism in prose. Provide raw visual source separately when the learner requests it; do not substitute code for a viewable explanation merely because rendering is unavailable.

Do not invent host capabilities, output unsupported UI syntax, or claim a visual rendered or controls worked without evidence. Do not install dependencies, invoke paid tools, or create external artifacts solely to decorate an explanation. Keep prose sufficient to understand the concept if rendering fails.

## Examples

These examples illustrate visual design choices. Do not treat their topics or layouts as defaults for unrelated questions.

### A community library

Group borrowing, returns and catalog lookup as related services. Show the collection and the catalog as distinct resources: the catalog describes and locates items, while the collection contains the items. Use an enclosure only for genuine containment or clearly label a conceptual grouping. A familiar block diagram with short role descriptions is sufficient for many learners.

### Sorting household waste

For an illustrative local sorting workflow, start with an item and show the relevant decisions, such as whether it is accepted in a recycling stream. Label the branches and connect each to its destination or next check. A block flow with clear conditions may be easier to read than a formal process notation. Distinguish the person sorting the item from the collection service and processing facility; do not imply one directly performs the other's work. Actual acceptance rules vary by locality.

## Review

Is the chosen visual actually delivered in a viewable form, using the best suitable supported format? Can the learner tell where to begin, which relationships matter, what happens next and who performs each action? Does the visual agree with the prose, fit the host and remain understandable without color? Can the learner understand the concept rather than merely describe the picture? If not, revise the structure, labels or explanation before adding visual complexity.

## Grounding and reading flow

Use a concrete, recognizable grounding visual at the opening when the object, arrangement or phenomenon is hard to picture; introduce prerequisites before an explanatory mechanism visual or simulation. A real-world image establishes what is observed; a mechanism diagram explains why; an exploratory visual lets the learner change a condition and observe the consequence. Select these roles by learning goal, not a mandatory sequence. Check sourced imagery for accuracy, relevance, attribution, legibility and consistent labels; bridge image labels in another language. Prefer comparable views and never present unrelated views as measured evidence.

For process and causal diagrams, show a meaningful starting event, initiating actor, labeled transitions and outcome. Make the entry point immediately visible, number ordered actions where useful, and orient progression consistently. For cycles identify a relevant entry state; for branches label conditions and destinations. Do not invent a linear order. Review whether a newcomer can follow the first action and subsequent transitions without guessing or relying on color; revise if needed.

## Language and placement

Use familiar action labels and explain technical notation at first use. Keep labels and captions as accessible as the surrounding explanation; a complex legend is not a substitute for grounding a relationship. When teaching with interaction, explain what to change and observe before the control and interpret the outcome after it. If the host cannot place the visual inline, supply all essential prose in the visible response and reference the actual location. Do not depend on collapsed messages. Review the core contract and [worked examples](examples.md) for sequence; a reference example's text-based visual is a portable fallback, not permission to skip a better supported rendered format.
