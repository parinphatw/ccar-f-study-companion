# 9 Validate structure and meaning separately

## The decision

Check output structure, factual support, business rules, and permission separately. Passing one check does not imply that the others will pass.

[Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) constrain responses to a supported schema. Current Messages API documentation uses `output_config.format` for JSON output. Strict tool use provides a related mechanism for tool names and input schemas.

These mechanisms check structure. They do not prove that a value is true or that a proposed action meets business rules. Also handle documented exceptions, such as a refusal or interrupted generation. Do not assume every API response contains a usable business object.

An ordinary `input_schema` alone does not guarantee valid tool inputs. In [current strict tool use](https://platform.claude.com/docs/en/build-with-claude/structured-outputs), enable `strict: true` on the tool definition to obtain the supported schema guarantees. Keep this distinction in mind when turning the guide's shorthand about schema-enforced extraction into code. Strictness still does not establish whether the extracted values are true.

## A layered validation pipeline

Apply checks in order:

1. **Completion:** Did the request finish in a way the application can use?
2. **Structure:** Can the result be parsed, and does it satisfy the expected schema?
3. **Business rules:** Do the values satisfy the application's deterministic checks?
4. **Evidence:** Do the source records support the claims?
5. **Authorization:** May the system take the proposed action?

Each layer answers a different question. A failure at one layer needs to be handled before an action proceeds.

```mermaid
graph TD
    accTitle: Five checks before taking an action
    accDescr: A result passes through completion, structure, business rule, evidence, and authorization checks before action. Each check covers a different kind of correctness.
    A[Request completed appropriately] --> B[Structure matches the schema]
    B --> C[Values satisfy business rules]
    C --> D[Evidence supports the claims]
    D --> E[Action is authorized]
    E --> F[Proceed with the action]
```

For a credit recommendation, the checks might be:

- **Structure:** Require `order_id`, `currency`, `amount_minor`, and `reason`.
- **Business rules:** The amount must be nonnegative, use the order's currency, and stay within the permitted credit amount.
- **Evidence:** The order record must support the stated reason.
- **Authorization:** The system must have permission to issue the credit.

<span id="worked-example"></span>

## Example: Valid JSON, invalid credit

<section class="worked-example" aria-labelledby="example-9-title">

<p class="example-label">Worked example</p>

<h3 id="example-9-title">Catch a credit that exceeds the order total</h3>

**Situation:** Claude returns a correctly structured credit recommendation. Its `amount_minor` is `9000`, but the order total is `6000` minor units.

1. **The schema check passes.** The schema permits any nonnegative integer, so `9000` is valid under that rule.
2. **The business check fails.** The proposed credit exceeds the permitted amount for this order.
3. **The application explains the failure.** A corrective request supplies the order total, the failed recommendation, and the specific rule that was violated.

**Outcome:** The application rejects the recommendation before issuing a credit. A tighter schema can help with fixed bounds, but a limit that depends on the current order still needs trusted application state.

<p class="example-takeaway"><strong>Takeaway:</strong> Schema validity tells you that a value has the expected form. Business validation tells you whether that value is allowed here.</p>

</section>

Keep repair attempts bounded. Explain the specific validation error instead of asking the model to “try harder.” If evidence is missing or policy is ambiguous, return an explicit review state rather than repeatedly demanding a confident answer.

<span id="model-uncertainty-in-the-schema"></span>

## Represent uncertainty in the schema

A required field can encourage the model to invent a value when the input does not contain it. When the task permits uncertainty, provide an explicit `unknown` or `needs_review` state.

Keep these cases distinct:

- Zero and a missing value.
- An empty list and a search that failed.
- No qualifying records and no access to the records.

For document extraction, evidence references can make individual fields easier to audit. Record the source location alongside the extracted value when useful. Check current compatibility documentation before combining output modes and citation features; do not assume every combination is supported.

**Optional** and **nullable** mean different things:

- An optional property may be absent from the object.
- A nullable property may be present with `null` as its value.

Decide whether each property needs either or both, using the supported schema dialect. For categories, an `enum` can include `unclear`, or `other` with a detail field. This gives unusual inputs somewhere accurate to go instead of forcing them into a known category. [Exam guide, objective 4.3](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=17)

## Example: Preserve a disagreement in an invoice

<section class="worked-example" aria-labelledby="example-9-invoice-title">

<p class="example-label">Worked example</p>

<h3 id="example-9-invoice-title">Keep the stated total separate from the calculated total</h3>

**Situation:** An invoice extraction workflow needs to check whether the total printed on the invoice agrees with a calculation performed by trusted code.

1. Store the printed value as `stated_total`.
2. Keep the calculated total separate.
3. Compare the two values and record `conflict_detected` when appropriate.
4. If requesting a correction, provide the original source, the failed extraction, and the specific validation error.

**Missing-source case:** If a required fact appears only in an unavailable attachment, retrieve that attachment when authorized or report the gap. Repeating the extraction cannot recover information the model never received.

<p class="example-takeaway"><strong>Takeaway:</strong> Preserve conflicting values and missing evidence instead of forcing them into an apparently complete result.</p>

</section>

## Example: Extract a schedule without inventing values

Northstar digitizes pickup agreements. A value can be in a table, inline in prose, or in a footnote or attachment. Teach equivalent layouts with the same output: in a table, the row `Mon 09:00 | 0 crates` yields numeric `0` crates. In prose, `Monday at 09:00: zero crates` yields the same normalized value and unit. Keep each original phrase and its own source anchor. In a third version, a `See note 2` cell points to `0 crates` in the footnote; cite the note, not just the referring cell. If the note instead says `subject to depot capacity`, preserve it as a qualitative value, not a guessed count. If the agreement refers to an available attachment for the value, cite that attachment and the exact row you used.

Model the schedule as an array of entries, not fixed columns like `pickup_1` and `pickup_2`. This sketch shows an agreement with a table, a footnote, and a missing attachment:

```json
{
  "pickups": [
    {"slot": "Mon 09:00", "kind": "numeric", "count": 0, "unit": "crates", "raw": "0 crates", "source": "agreement.pdf p. 2 row 1"},
    {"slot": "Wed 11:00", "kind": "qualitative", "count": null, "unit": null, "raw": "subject to depot capacity", "source": "agreement.pdf p. 2 note 2"},
    {"slot": "Fri 16:00", "kind": "missing", "count": null, "unit": null, "raw": null, "source": null}
  ],
  "gaps": [{"slot": "Fri 16:00", "reason": "attachment unavailable", "reference": "agreement.pdf p. 3 refers to Schedule B"}]
}
```

All three slot labels are visible in the agreement; if even the slots are in the missing attachment, record the gap without inventing entries. Use a supported schema with required properties, explicit nullable types, an enum for `kind`, and array items for repeated entries. When using `strict: true` on an extraction tool, the supported schema constrains the tool call's inputs. It does not establish that a number was printed, a source anchor exists, or every pickup was extracted. In application code, require an evidenced nonnegative count and unit for `numeric`, quoted evidence and no count for `qualitative`, and a gap explaining any `missing` value. [Strict tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use); [exam guide, objective 4.3](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=17).

| Failure | Check and recovery |
|---|---|
| `count` is the string `"0"` in an unconstrained output. | **Shape:** the expected type is numeric or null. Validate the schema and output path; do not treat shape repair as fact checking. |
| `count` is the number `5`, but the cited row says `0 crates`. | **Meaning:** reject the extraction. Give one bounded retry the source row, failed output, and exact mismatch; if still wrong, route for review. |
| Schedule B is absent. | **Evidence:** obtain it if authorized, or keep the missing state. Another call with the same input cannot recover the absent value. |

Also verify that source rows are covered without duplicates, and keep source units before any conversion. A complete-looking JSON object can still omit an entire schedule row. [Exam guide, objective 4.4](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=18).

## Chapter summary

- Valid syntax and a matching schema do not establish truth or eligibility.
- Use deterministic checks for business rules that must always hold.
- Provide explicit uncertainty states and limit repair attempts.

## Recall questions

1. Which correctness problems does structured output solve?
2. What validation must remain after schema checking?
3. Why might a required field need a permitted unknown value?
