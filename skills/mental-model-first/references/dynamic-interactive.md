# Dynamic and interactive visualization

Use this guidance when temporal change or active exploration contributes to the learning objective. These are optional teaching forms, not requirements for every answer.

## Dynamic: reveal change over time

- Identify the initial state, meaningful transitions and resulting state. Show what changes, what remains constant, and why.
- Use motion when sequence, timing, accumulation, transformation or movement is important. Avoid decorative loops, unnecessary effects or motion that obscures labels.
- Maintain consistent scale, units, identity, color semantics and spatial references across states. Use clear labels and sufficient viewing time. Where supported and useful, provide pause, replay or step controls; otherwise use labeled still states in a natural reading order. Provide an accessible text explanation.
- Connect the observation to the mechanism in prose. A correct animation alone does not explain why the result occurs.

## Interactive: support exploration and reasoning

- Give the learner a clear starting situation and a short indication of what they can change and what to observe.
- Expose only controls that materially affect the relationship being taught. Use meaningful names, units, valid ranges and sensible defaults.
- Make each control work. Update all dependent outputs consistently and make changes easy to notice without relying on color alone. Show the actual result rather than decorative movement.
- Allow reset, replay or reversing changes where appropriate. Avoid asking the learner to operate a complex interface before they can understand the concept.
- State consequential simplifications. Use coherent calculations and check initial, intermediate and boundary cases, including zero where relevant. Do not present illustrative values as measurements or forecasts.
- If useful, invite the learner to predict a result before changing a parameter. Do not force an exercise or claim that interaction proves understanding.

## Examples

### Fraction division (dynamic or interactive)

Start with three liters of water in three one-liter glasses. Pour the same amount into half-liter glasses, ending with six full glasses. If interactive, let the learner choose a positive glass capacity and handle partial glasses correctly or limit choices to exact divisors. Show the unchanged total volume and changed number of glassfuls. The key relationship: the amount of water has not increased; smaller glasses require more glassfuls.

### Queue accumulation (dynamic or interactive)

For an initially empty queue with constant arrival and service rates and a simplified fluid model, show arrivals, processing and backlog over elapsed time. Backlog is max(0, (arrival rate - service capacity) × elapsed time). If interactive, allow the learner to vary rates or time and show processed work as min(arrival rate, service capacity) × elapsed time. If modeling live rate changes instead, update from the current backlog rather than retroactively changing its history. The queue retains work; it does not increase processing capacity. State that finite capacity, failures, latency and delivery semantics are omitted unless relevant.

### Cache hits (interactive)

For 100 read requests, assume each miss generates one database read and each hit avoids that read. Let the learner change the hit rate from 0% to 100%. Show cache hits and database reads as a consistent split of the requests, with the application responsible for querying the database. Explain that cache hits avoid database work, not that each database query becomes faster. Label the simplified assumptions.

## Host support and validation

Prefer capabilities the current host actually supports. If animation cannot be rendered, use a compact sequence of still states. If interaction is unavailable, compare a small set of meaningful parameter values in a table or static visual, then explain the relationship. Preserve the learning objective rather than simulating unsupported controls or inventing syntax. Do not impose external software, dependencies or paid tools merely to illustrate a concept.

When possible, verify rendered layout and actual control behavior. If verification is unavailable, do not claim testing occurred. For high-stakes contexts, clearly distinguish teaching models from real-world decisions and follow applicable safety requirements.
