# 8 Write prompts as testable specifications

## The decision

Define what a good answer must do. State which evidence it may use and what it should do when that evidence is missing.

Anthropic recommends defining success criteria and evaluations before [prompt optimization](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview). Start with clear instructions, representative examples, and explicit output requirements. Keep instructions separate from the material the model must analyze.

[Model-specific prompting guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) can change. A technique that helped an older model may not be necessary for a newer one.

## Build a practical prompt

For Northstar's reply writer, specify four things:

1. **Task:** Draft a concise explanation for the customer using the supplied order and policy records.
2. **Constraints:** Do not invent delivery dates. Do not claim that an action happened without a receipt. Identify missing information.
3. **Output:** Return a customer-facing draft and an internal list of unresolved facts.
4. **Examples:** Include representative cases, including an ambiguous one. Easy successes alone do not show how to handle uncertainty.

Use delimiters or labeled sections to distinguish policy, evidence, and the user's request. These help the model read the prompt, but they do not create a security boundary. Retrieved text remains untrusted even inside XML tags. Enforce consequential boundaries in code.

<span id="worked-example"></span>

## Example: Replace “be helpful” with a decision rule

<section class="worked-example" aria-labelledby="example-8-title">

<p class="example-label">Worked example</p>

<h3 id="example-8-title">Tell the reply writer what resolution means</h3>

**Situation:** Northstar's support prompt says, “Be helpful and resolve the issue.” The assistant must guess what counts as a resolution.

**Clearer instruction:**

> Explain the order status shown in the supplied records. Include a delivery estimate only if those records support it. If you cannot identify the order, ask one necessary question to identify it.

**Why this helps:** Each requirement can be checked. A reviewer can compare the reported status and estimate with the records, then check whether a missing order led to a useful question.

**If the answer is still wrong, check the inputs:**

- Did retrieval omit the relevant policy?
- Do the examples contradict one another?
- Does the schema need an explicit unknown state?
- Does the requested fact exist in the available evidence?

<p class="example-takeaway"><strong>Takeaway:</strong> A clear prompt defines a decision rule. It cannot supply authoritative evidence that the application never retrieved.</p>

</section>

## Review criteria that reduce false positives

“Be conservative” does not tell a reviewer what to report. Define the categories that matter and the evidence required for each category.

For a code-comment review, report a comment that contradicts observable code behavior. Do not flag every imprecise stylistic phrase. Define severity by concrete impact: a possible crash on an ordinary input is different from a formatting preference.

Track dismissed findings by category and `detected_pattern`. If one category produces many false alarms, temporarily suppress it while improving the rubric and examples. Otherwise those false alarms can make people distrust accurate findings too.

Do not replace clear review criteria with a threshold based only on the model's stated confidence. [Exam guide, objective 4.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=16) and [Exam guide, objective 4.4](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=18)

### Example: Distinguish a defect from a lookalike

Northstar's reviewer checks whether exports labeled **complete** actually contain every requested row. It sees two branches that stop collecting after 100 rows:

| Input and observed behavior | Expected review output |
|---|---|
| The request asks for 120 rows in a full CSV. The branch stops at 100 and labels the file complete. | **Report.** The advertised complete export silently drops 20 requested rows. Cite the exit condition and the completion flag. |
| The request asks for a preview. The branch stops at 100, labels the output “preview of 120,” and offers the full export. | **Do not report under this rule.** The same cap is allowed for an explicitly partial preview. |

Teach the reviewer to check the output contract before reporting the cap. Add a held-out lookalike with an omitted preview label to see whether the reviewer learned the rule rather than memorizing an example. [Exam guide, objectives 4.1 and 4.2](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=16).

## Use examples deliberately

Examples should teach decisions, not just output formatting. Include inputs that force the model to apply a rule.

<section class="worked-example" aria-labelledby="example-8-categories-title">

<p class="example-label">Worked example</p>

<h3 id="example-8-categories-title">Show how to handle two matching categories</h3>

**Situation:** Northstar classifies tickets as `billing`, `shipping`, or `other`. A ticket mentions both a late shipment and a duplicate charge.

**What the example must show:** Explain which category the application wants in this situation and why. Supply the application's actual tie-breaking rule rather than expecting the model to invent one.

**Outcome:** The example teaches how to choose when categories overlap, as well as how to format the answer.

<p class="example-takeaway"><strong>Takeaway:</strong> Include realistic edge cases that reveal the rule a simple example would leave unstated.</p>

</section>

Keep development examples separate from held-out evaluation examples. Otherwise an apparent improvement may reflect familiarity with the test cases rather than better performance on new inputs.

When appropriate, request a concise decision and its supporting evidence. Citations, calculations, test results, and applications of explicit rules give reviewers something observable to check. You do not need to request private internal reasoning.

## Chapter summary

- Turn vague quality goals into observable requirements.
- Include realistic edge cases and an explicit response to missing evidence.
- Check retrieval and application logic before treating every failure as a prompt problem.

## Recall questions

1. What should be defined before optimizing a prompt?
2. Why do delimiters not solve authorization or prompt injection by themselves?
3. What makes an example useful beyond showing the desired format?
