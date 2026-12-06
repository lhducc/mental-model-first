# Dynamic and interactive visualization

Use this guidance when temporal change or active exploration contributes to the learning objective. Read this guidance before the first teaching answer when accessible. Choose the form by learning objective; motion and interaction are not required for every answer, but do not use a static snapshot or prose to evade meaningful exploration when an effective supported interaction is available. Both discrete and continuous variables or conditions can be useful.

## Dynamic: reveal change over time

- Identify the initial state, meaningful transitions and resulting state. Show what changes, what remains constant, and why.
- Use motion when sequence, timing, accumulation, transformation or movement is important. Avoid decorative loops, unnecessary effects or motion that obscures labels.
- Maintain consistent scale, units, identity, color semantics and spatial references across states. Use clear labels and sufficient viewing time. Where supported and useful, provide pause, replay or step controls; otherwise use labeled still states in a natural reading order. Provide an accessible text explanation.
- Connect the observation to the mechanism in prose. A correct animation alone does not explain why the result occurs.

## Interactive: support exploration and reasoning

- Give the learner a clear starting situation and a short indication of what they can change and what to observe before the controls. Interpret the observed relationship afterward in accessible language linked to the same example.
- Expose only controls that materially affect the relationship being taught. Use meaningful names, units, valid ranges and sensible defaults.
- Make each control work. Update all dependent outputs consistently and make changes easy to notice without relying on color alone. Show the actual result rather than decorative movement.
- Allow reset, replay or reversing changes where appropriate. Avoid asking the learner to operate a complex interface before they can understand the concept.
- State consequential simplifications. Use coherent calculations and check initial, intermediate and boundary cases, including zero where relevant. Do not present illustrative values as measurements or forecasts.
- If useful, invite the learner to predict a result before changing a parameter. Do not force an exercise or claim that interaction proves understanding.

## Examples

These examples illustrate how to choose meaningful states, parameters and feedback. Adapt the method rather than reusing the topic or interface by default.

### Shadow size (dynamic)

Use a point light source, an opaque object and a screen in a simplified two-dimensional setup. Hold the light and screen fixed and move the object between them along the central axis. Show the rays from the light grazing the object's edges and the resulting shadow on the screen. With fixed object size, moving the object closer to the light increases the projected shadow size. Keep distances and geometry consistent, avoid zero distance, and distinguish this idealized sharp shadow from the penumbra produced by an extended light source.

### Lever balance (interactive)

Use a horizontal ideal lever with a fixed pivot and perpendicular forces on opposite sides. Hold the load force and its distance from the pivot constant. Let the learner vary the effort distance over a positive range and show the effort force required for balance: effort force = load force × load distance / effort distance. Keep distances and force units visible. Explain that a longer effort arm requires less force for the same turning effect, not that a lever creates energy. Ignore friction and lever weight in this illustration.

### Color concentration (interactive)

For a simplified solution, hold the amount of dissolved dye constant and let the learner vary total solution volume over a positive range that can contain that dye. Show concentration = dye amount / solution volume with consistent units. Color intensity may illustrate relative concentration qualitatively, but it is not a calibrated measurement. Explain that adding solvent changes concentration without changing the amount of dissolved dye, assuming no dye is lost.

## Host support and validation

Prefer capabilities the current host actually supports. If animation cannot be rendered, use a compact sequence of still states. If interaction is unavailable, compare a small set of meaningful parameter values in a table or static visual, then explain the relationship. Preserve the learning objective rather than simulating unsupported controls or inventing syntax. Do not impose external software, dependencies or paid tools merely to illustrate a concept.

When possible, verify rendered layout and actual control behavior. If verification is unavailable, do not claim testing occurred. For high-stakes contexts, clearly distinguish teaching models from real-world decisions and follow applicable safety requirements.

For discrete exploration, use valid increments or clearly labeled alternatives; for continuous exploration, choose a usable range and scale. Distinguish dependent outputs from fixed quantities. A static fallback should compare enough meaningful states to reveal the relationship, including an interior state or boundary when useful. Do not mistake a prediction quiz for a working mechanism model. See [examples](examples.md) for a complete portable teaching example; upgrade the representation to a functional control when supported.
