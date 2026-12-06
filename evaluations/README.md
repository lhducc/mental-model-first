# Human evaluation — alpha

Status: public evaluation protocol; no validated results published. Do not report scores as established outcomes without evidence.

## Procedure

1. Choose a question and learner profile. Record agent, model, version, settings, language, skill commit, and whether skill activation is native or manual.
2. Run baseline and skill conditions in separate fresh conversations with identical question, model, and available context. Do not give only one condition additional background.
3. Save both complete answers. Randomize labels where possible and ask a reviewer to score without knowing the condition.
4. Ask the learner to explain the concept unaided and solve a new scenario. Do this before reading the other answer where feasible; alternate conditions across comparable questions to reduce learning carryover.
5. Record inaccuracies, confusion points, unnecessary length, and whether the agent actually activated the skill. Repeat across models and learners before making general claims.

## Public development examples

These illustrative development cases are public and are not independent holdout questions.

| ID | Prompt | Expected understanding / transfer probe |
|---|---|---|
| T01 | WooCommerce là gì? Tại sao Codex lại dựng Docker? | Distinguish platform, plugin, hosting and customization; explain what changes if hosting is managed. |
| T02 | Why does Java need bytecode instead of compiling straight to machine code? | Distinguish runtime, portability and native execution; explain an alternative compilation approach. |
| T03 | Shell, CMD và PowerShell khác nhau như thế nào? | Distinguish shell, terminal and command language; classify a new example. |
| T04 | Why do database indexes speed up queries but slow down some writes? | Explain lookup vs maintenance costs; decide whether a write-heavy table benefits. |
| T05 | Why is P(A given B) different from P(B given A)? | Identify reference population and compute a fresh example. |
| T06 | I know what Docker is. Why do I need a volume? Answer briefly. | Explain persistence without restarting a Docker tutorial. |
| T07 | Is every container a lightweight virtual machine? | Correct the misconception while acknowledging shared goals. |

## Rubric

Score 1–5 independently for accuracy, clarity, causal understanding, context adaptation, and efficiency. 1 = poor, 3 = adequate, 5 = excellent. Mark material factual errors separately; an inaccurate answer cannot pass simply because it reads well. Record transfer and unaided recall separately as incorrect/partial/correct; delayed recall is optional, with interval recorded.

## Feedback template

- Case ID and exact prompt:
- Agent/model/settings and skill commit:
- Activation method:
- Baseline answer:
- Skill answer:
- Rubric scores and rationale:
- Unaided explanation and transfer response:
- What clicked / what remained confusing:
- Factual errors or excessive detail:
- Suggested improvement:

Remove private information before publishing. No validated results published.
