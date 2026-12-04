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

## Narrow follow-up
If the learner already understands the system and asks why one component is necessary, focus on that component. Compare the system with and without it, including alternatives. Do not restart the lesson.

## Visuals
Use arrows for direction, boxes for components, and tables for genuine contrasts. Make clear whether an arrow means data flow, dependency, or sequence. Never imply an unverified architecture.
