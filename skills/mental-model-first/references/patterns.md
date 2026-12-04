# Explanation patterns

Choose a pattern based on the learner's question, not a fixed template.

## Technology exists to solve a problem

Example: WooCommerce.
A developer needs products, carts, orders and inventory. Rewriting those common capabilities is costly. WordPress provides a content management platform and plugin mechanism; WooCommerce adds commerce. A self-hosted installation may run in Docker with a database. A custom theme or plugin adds project-specific functionality. Do not assume a particular deployment without evidence.

## Distinguish layers and artifacts

Example: Java bytecode and JVM.
Separate source code, compiled bytecode, runtime and native instructions. Explain the role of each and why an intermediate representation is useful. Distinguish interpretation and JIT compilation; CPU instruction sets and OS interfaces are separate portability constraints.

## Repair a misconception

Example: “Is Docker a virtual machine?”
Acknowledge the shared purpose of isolation without treating the mechanisms as equivalent. Explain kernel sharing and the boundary between a container and a VM; mention that Docker Desktop may use a VM.

## Explain an abstract concept

Example: conditional probability.
Use a small population and concrete counts before notation. Distinguish P(A|B) from P(B|A). Check the denominator and show why reversing the condition changes the question.

## Make the core relationship explicit

Example: why dividing three by one-half gives six.
Use a familiar quantity of water and smaller glasses. The amount of water stays the same; more glasses are needed because each holds less. Connect the observation to division as counting how many groups of a given size fit into a quantity. The insight belongs where it helps understanding, not necessarily at the end. If useful, ask how the number of glassfuls would change for quarter-liter glasses.

## Separate roles in everyday systems

Example: a bank deposit.
Distinguish the customer's account balance (a claim on the bank) from the bank's assets and available liquid funds. Use a small illustrative balance sheet if helpful; do not imply a deposit is a separately stored bundle of notes or present a simplified reserve model as a complete account of banking.

## Explain an everyday mechanism

Example: ice floats.
Compare equal volumes of liquid water and ice. Ice is less dense because of its more open molecular structure; explain why a floating object displaces enough water to balance its weight. Use a simple drawing if it helps connect density with buoyancy, not just an image of an ice cube.

## Narrow follow-up

If the learner already understands the system and asks why one component is necessary, focus on that component. Compare the system with and without it, including alternatives. Do not restart the lesson.

## Visuals

Use arrows for direction, boxes for components, and tables for genuine contrasts. Make clear whether an arrow means data flow, dependency, or sequence. Never imply an unverified architecture. Choose notation the learner can read. See [visual design](visual-design.md) and [dynamic and interactive visualization](dynamic-interactive.md) for optional guidance.
