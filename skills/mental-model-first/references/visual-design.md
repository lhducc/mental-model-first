# Visual information design

## Decide what the learner needs to see
Use a visual proactively when relationships, architecture, grouping, a process, comparison or changing state are central to understanding. Do not require a separate request for a diagram. For simple facts or narrow follow-ups, plain prose may be better.

Choose the form by meaning: nested boxes for containment, labeled arrows for dependencies or data flow, grouped modules for capabilities, sequence diagrams for interactions, side-by-side panels for contrasts, trees for hierarchies, and charts for actual quantitative data. Do not mix arrow meanings without labels. Keep the visual focused on one learning objective.

## Visual quality
- Group related items instead of decorating an undifferentiated list. Use a compact grid when categories are parallel.
- Establish hierarchy with a clear component name, short role description, and secondary details.
- Use restrained, consistent semantic colors, accessible contrast and readable labels; never rely on color alone. Use whitespace and alignment to reveal structure.
- When relevant and available, use accurate technology logos or meaningful icons for recognition. Do not invent logos, fetch unrelated photos or imply branding is required.
- Keep explanatory prose close to its visual. Avoid repeating every label in prose.
- Distinguish illustrative architectures from verified implementations. Check direction, boundaries, labels and factual correctness.

## Adapt to the actual host
Prefer a rendered visual that the user can see in their current response, using the host's supported native visual features where available. If an appropriate artifact or SVG/HTML preview is available, use it when it materially improves comprehension. Otherwise use Mermaid if the host renders it, or compact ASCII/Markdown if rendering is unavailable or uncertain. Choose the simplest sufficient format, not the most elaborate one.

Do not output unsupported UI syntax, assume a renderer exists, or claim a diagram was rendered when only source code was produced. Do not install dependencies, invoke paid tools, or create external artifacts solely to decorate an explanation. Keep prose sufficient to understand the concept if rendering fails.

## Example: reusable commerce software
Show WooCommerce as a group of commerce capabilities (products, cart, orders, inventory, payment integration, promotions), with a labeled dependency on WordPress, which supplies platform capabilities. Show the database separately as persistence. Use consistent colors for platform and extension if supported. A logo is optional. Avoid suggesting all payment methods are built in or that the database directly sends the HTTP response.

## Review
Can a learner identify the main components, their roles and the relationship without guessing? Is every visual element useful? Does the visual fit the host and remain understandable without color? Is the explanation still accurate if the diagram is simplified?
