# 4 Design tools the model can select correctly

## The decision

**Make the right operation easy to identify and hard to misuse.** Tool design affects both which tool the model chooses and how well it supplies the arguments.

A [custom tool definition](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) includes a `name`, `description`, and `input_schema`. The description should explain what the tool does, when to use it, and its limits. The schema should make the parameters clear. Examples can show the intended inputs.

<span id="describe-boundaries-rather-than-marketing"></span>

## Describe what a tool does and where it stops

“Search customer information” is too broad. It does not tell the model which records the tool searches or what it returns.

A clearer description is:

“Find orders by exact order ID or customer email. Returns order IDs and status only. Does not issue refunds or search support messages.”

This helps the model distinguish the tool from nearby alternatives. It also prevents the model from expecting capabilities the tool does not have.

Choose tool boundaries that match meaningful operations and enforceable permissions:

- Separate `read_order` from `issue_credit` because they require different authority.
- Prefer a small set of explicit operations over a generic `execute_action` tool with an arbitrary action string.
- Avoid splitting every tiny step into a separate tool. That can add unnecessary round trips.

A narrower set of well-defined operations is often easier to test and secure.

<span id="worked-example"></span>

## Example: Fix two tools that keep being confused

<section class="worked-example" aria-labelledby="example-4-title">

<p class="example-label">Worked example</p>

<h3 id="example-4-title">Make order lookup and ticket search distinct</h3>

**Situation:** Northstar provides `search_orders` and `search_tickets`. Both descriptions say “find customer records.” Claude repeatedly selects `search_tickets` when given an order number.

**Fix:** Rename or clarify the tools, and give examples of the identifiers each one accepts. Make it clear which tool searches orders and which searches support tickets.

**Expected result:** The model has enough information to choose between the tools. Increasing model size is not the first remedy for an unclear interface.

**Apply the same care to a write tool:** For `issue_credit`, specify:

- The amount, using integer minor currency units or a carefully defined decimal format
- The currency
- The order identifier
- The reason code
- The authorization reference

The backend must check the maximum amount and the customer's eligibility against trusted state. A schema can require an integer amount, but it cannot prove that a customer qualifies for credit.

<p class="example-takeaway"><strong>Takeaway:</strong> Clear descriptions guide selection. Schemas validate argument shape. Backend checks enforce eligibility and authority.</p>

</section>

<span id="control-selection-without-confusing-it-with-authorization"></span>

## Separate tool choice from authorization

The exam guide distinguishes three `tool_choice` options:

- **`auto`:** The model may choose a tool or return only text.
- **`any`:** The model must choose a tool, but the setting does not specify which available tool.
- **A named tool:** A choice with `type` set to `tool` and the tool's `name` forces that selection.

A forced tool choice can be useful when a particular extraction must happen before enrichment. Process the extraction result before allowing the dependent step.

Tool choice directs the model. It does not establish user approval or enforce business prerequisites. Check the current API for model and mode compatibility. [Exam guide, objective 2.3](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=10) and [Exam guide, objective 4.3](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=17)

Give each worker the tools its role needs. For example, a synthesis worker may repeatedly need to verify simple source facts. A narrow `verify_fact` tool can avoid unnecessary trips back to the coordinator, while deeper research stays with the research worker. Add this capability for a demonstrated need rather than giving every agent every tool.

When tool selection goes wrong, inspect the system prompt too. A rule that sends every mention of “document” to one tool can defeat otherwise clear tool descriptions.

<span id="design-useful-errors"></span>

## Return errors that support a safe next step

“Failed” does not tell the model how to recover. Distinguish errors such as:

- Missing information
- Invalid arguments
- Permission denial
- A transient service outage
- An operation whose outcome is uncertain

Include useful details without exposing secrets. For example:

- “Order ID format invalid; expected N followed by digits.”
- “Access denied; additional retries will not help.”

Keep database credentials, stack traces containing tokens, and unrelated customer records out of model-visible errors.

## Chapter summary

- Descriptions should distinguish tools with overlapping names or purposes.
- Schemas constrain argument shape; backend validation checks meaning and authority.
- Useful errors support recovery without encouraging blind retries.

## Recall questions

1. Why does a valid JSON argument not prove an action is safe?
2. What should change first when two tools are regularly confused?
3. Which error types are unsuitable for automatic retry?
