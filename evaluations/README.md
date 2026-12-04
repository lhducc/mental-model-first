# Human evaluation — alpha

Status: comparative validation pending. Do not report scores or learning gains until trials are recorded and reviewed.

## Procedure

1. Choose a question and learner profile. Record agent, model, version, settings, language, skill commit, activation method, host capabilities and available context.
2. Compare No Skill, v0.2.0-alpha and the v0.3 candidate in separate fresh conversations with identical prompts, model, settings and equivalent context. Use exact original prompts for repeated benchmark cases. Pin both skill versions by commit; the v0.2 control is [713bc4e](https://github.com/lhducc/mental-model-first/commit/713bc4e2d557d6f07344dd63cf93b0c424ca94ea). Do not substitute a later main revision for a pinned control.
3. Save complete answers, rendered visuals and interaction evidence. Randomize labels for answer review where practical. Record missing or unsupported visuals and failed controls. Repeat trials to distinguish instruction effects from model variation.
4. Ask the learner to explain the concept unaided and solve a new scenario. Do this before reading another condition where feasible; alternate conditions across comparable questions or learners to reduce learning carryover.
5. Compare candidate quality against both controls. Record errors, misunderstandings, excessive or missing detail, and evidence of activation. Treat regressions as findings even when other dimensions improve. Do not attribute a difference to a specific instruction without an appropriate controlled test.

## Separate guidance from evaluation

- Treat examples embedded in any compared skill version as exposed material. Tag overlapping or previously discussed questions as regression or familiar-topic checks, not independent evidence of generalization.
- Maintain a separate held-out set with topics, mechanisms and scenarios not used as worked examples in any compared skill version. Freeze prompts and expected outcomes before running the comparison. Do not add held-out prompts or answers to skill references or supply the evaluation guide to the responding model.
- In manual web tests, provide only the intended skill package and the question. Keep evaluation notes and answer keys separate; use a fresh conversation with equivalent context for each condition.
- To isolate the effect of reference examples, optionally compare the original v0.3 candidate and a reference-revised candidate with the same core SKILL.md, model, prompts and settings. Report this as a targeted comparison, not proof of causation from one trial.

## Question bank

| ID | Prompt | Expected understanding / transfer probe |
|---|---|---|
| T01 | WooCommerce là gì? Tại sao Codex lại dựng Docker? | Distinguish platform, plugin, hosting and customization; explain what changes if hosting is managed. |
| T02 | Why does Java need bytecode instead of compiling straight to machine code? | Distinguish runtime, portability and native execution; explain an alternative compilation approach. |
| T03 | Shell, CMD và PowerShell khác nhau như thế nào? | Distinguish shell, terminal and command language; classify a new example. |
| T04 | Why do database indexes speed up queries but slow down some writes? | Explain lookup vs maintenance costs; decide whether a write-heavy table benefits. |
| T05 | Why is P(A given B) different from P(B given A)? | Identify reference population and compute a fresh example. |
| T06 | I know what Docker is. Why do I need a volume? Answer briefly. | Explain persistence without restarting a Docker tutorial. |
| T07 | Is every container a lightweight virtual machine? | Correct the misconception while acknowledging shared goals. |
| T08 | Tại sao 3 chia cho ½ lại bằng 6? | Distinguish unchanged quantity from number of groups; transfer to ¼. |
| T09 | Tại sao nước đá nổi trên mặt nước? | Explain density and buoyancy; reason about a denser object. |
| T10 | Tại sao lạm phát làm giảm sức mua? | Distinguish nominal money from what it buys; reason about a new price change. |
| T11 | Tại sao nồi áp suất nấu thức ăn nhanh hơn? | Connect pressure, boiling temperature and cooking; state relevant limits. |
| T12 | Khi Redis không có dữ liệu, cache-aside hoạt động như thế nào? | Identify application as query actor; trace hit and miss paths without specialist notation. |
| T13 | Nếu producer gửi nhanh hơn consumer xử lý thì chuyện gì xảy ra với message queue? | Explain backlog and predict the effect of changed rates. |

These are reusable prompts, not a record of completed tests. Include the exact six original v0.2 comparison prompts separately when repeating that dataset.

## Rubric

Score each applicable dimension independently from 1 (poor) to 5 (excellent), with a short rationale and a specific observation. Use 3 for adequate; mark nonapplicable criteria N/A, not zero.

| Dimension | What to examine |
|---|---|
| Accuracy | Correct facts, mechanisms, assumptions and limitations. Material errors are a separate failure flag. |
| Language naturalness | Familiar, fluent wording and intelligible transitions, without forced style or unexplained jargon. |
| Appropriate depth | Enough to understand, without unnecessary prerequisites or missing links. Length alone is not a quality score. |
| Causal understanding / core insight | The explanation makes the decisive relationship explicit and connects observations to causes. |
| Context relevance | Relevant adaptation without unnecessary references to unrelated prior or internal context. |
| Visual selection | Text, static, dynamic and interactive choices serve the actual learning objective; no penalty for appropriate text-only answers. |
| Visual accuracy | Actors, actions, boundaries, quantities, arrows and states agree with the real mechanism and prose. |
| Visual communication | Meaningful grouping, coherent reading order, clarity and familiar notation for the learner. |
| Visual aesthetics | Readable hierarchy, spacing, layout, contrast and consistent semantic color. |
| Visual usability | Discoverable controls, meaningful feedback, appropriate defaults and playback or reset when relevant; test actual interactions if available. |

Record unaided explanation and transfer separately as incorrect, partial or correct using predetermined expected outcomes. Delayed recall is optional; record the interval. Do not infer learning from answer scores, attractive graphics, interaction counts or reviewer preference alone.

## Regression and capability checks

- Repeat the original matched prompts; compare naturalness, depth, visual organization and factual correctness against v0.2.
- Add nontechnical cases, narrow follow-ups, misconceptions, unfamiliar notation and irrelevant context. Test a host with limited rendering support.
- For interaction and animation, check initial and boundary states, changes, readability and controls where supported. If only screenshots are available, mark behavior unverified.
- Track each dimension and material error separately. Investigate losses before recommending release; additional visuals or shorter answers do not compensate for lost accuracy.
- Use targeted instruction ablations where feasible to test potential causes of regressions; a single comparison cannot establish causality.

## Feedback template

- Case ID, exact prompt, learner profile and intended learning outcome:
- Agent/model/settings, host and skill commit:
- Activation method and context:
- Complete answer and visual/interaction evidence:
- Applicable rubric scores, rationale and factual error flags:
- Unaided explanation and transfer response:
- What clicked / what remained confusing:
- Missing or excessive detail, unnecessary context, and visual usability:
- Suggested improvement:

Remove private information before publishing. Report sample sizes, limitations and unresolved findings with results.
