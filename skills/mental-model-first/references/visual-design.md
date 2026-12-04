# Visual information design

## Decide what the learner needs to see

Identify the learning objective before selecting a visual. Use a visual proactively when relationships, architecture, grouping, a process, comparison or changing state are central to understanding. Do not require a separate request for a diagram. For simple facts or narrow follow-ups, plain prose may be better.

Choose the form by meaning and the learner's visual literacy (familiarity with the notation). Nested boxes communicate containment, labeled arrows communicate dependencies or data flow, grouped modules communicate capabilities, side-by-side panels communicate contrasts, trees communicate hierarchies, and charts communicate actual quantitative data. A familiar block diagram or numbered flow may be easier to read than formal notation. Use sequence diagrams or other specialized conventions when their precision is valuable and the learner can read them; explain unfamiliar conventions if necessary. Do not mix arrow meanings without labels. Keep each visual focused on a learning objective.

When motion reveals an important mechanism or changing a parameter helps discover a relationship, consider [dynamic or interactive visualization](dynamic-interactive.md) rather than automatically choosing a static diagram.

## Visual quality

- **Accuracy:** distinguish illustrative architectures from verified implementations. Check direction, boundaries, labels, actors, actions and factual correctness. Compare the visual against the verbal mechanism. A line, enclosure or spatial position can imply a relationship even if the label is correct.
- **Coherence:** design relationships, not just components. Make the reading order apparent, connect related steps, label branch conditions and outcomes, and avoid disconnected elements that force the learner to infer the missing mechanism.
- **Clarity:** group related items instead of decorating an undifferentiated list. Put comparable cases side by side where practical. Establish hierarchy with a clear component name, short role description, and secondary details. Place explanations near the corresponding visual.
- **Aesthetics:** use restrained, consistent semantic colors, accessible contrast, readable labels, whitespace and alignment. Use compact grids for parallel categories. When relevant and available, use accurate technology logos or meaningful icons for recognition. Do not invent logos, fetch unrelated photos or imply branding is required.
- **Usability:** ensure the learner can read the visual without decoding unnecessary notation, relying on color alone or tracking excessive crossing arrows. Check text size, clipping, spacing and layout for the intended host when possible. Avoid duplicating every label in prose; explain the relationship that makes the visual meaningful.

## Adapt to the actual host

Prefer a rendered visual that the user can see in their current response, using the host's supported native visual features where available. If an appropriate artifact or SVG/HTML preview is available, use it when it materially improves comprehension. Otherwise use Mermaid if the host renders it, or compact ASCII/Markdown if rendering is unavailable or uncertain. Choose the simplest sufficient format, not the most elaborate one.

Do not output unsupported UI syntax, assume a renderer exists, or claim a diagram was rendered when only source code was produced. Do not install dependencies, invoke paid tools, or create external artifacts solely to decorate an explanation. Keep prose sufficient to understand the concept if rendering fails.

## Examples

### Reusable commerce software

Show WooCommerce as a group of commerce capabilities (products, cart, orders, inventory, payment integration, promotions), with a labeled dependency on WordPress, which supplies platform capabilities. Show the database separately as persistence. Use consistent colors for platform and extension if supported. A logo is optional. Avoid suggesting all payment methods are built in or that the database directly sends the HTTP response.

### Cache-aside

Show the application reading the cache, branching on hit or miss, querying the database on a miss, storing the result in the cache and returning it to the caller. Keep the application identifiable as the actor for every operation; Redis does not query PostgreSQL or receive its results directly in this pattern. A block flow with explicitly named actions and a coherent hit/miss path is sufficient for many learners. A sequence diagram can be useful for someone familiar with that notation. Do not place independent services inside an application deployment boundary merely to show who controls the workflow.

## Review

Can the learner tell where to begin, which relationships matter, what happens next and who performs each action? Does the visual agree with the prose, fit the host and remain understandable without color? Can the learner understand the concept rather than merely describe the picture? If not, revise the structure, labels or explanation before adding visual complexity.
