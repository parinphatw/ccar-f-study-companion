# 2 Build a correct tool execution loop

## The decision

**A model requests an action. Your runtime decides whether and how to execute it.** A tool call is a request, not proof that anything happened.

Build the execution loop around explicit states and results. Do not rely on the model's wording to decide whether an operation succeeded.

## Follow the message structure

For [client tools in the Messages API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview), Claude returns `tool_use` blocks and a `tool_use` stop reason. The application executes the requested operations. It then [returns `tool_result` blocks matched by `tool_use_id`](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls).

When continuing the conversation:

1. Preserve the assistant's response content.
2. Put the tool results in the subsequent user message.
3. Match each result to its original call using `tool_use_id`.
4. Place the result blocks before any ordinary text in that user message.
5. Use `is_error` when reporting a client-side tool failure.

Client tools run through the application. Server tools execute on Anthropic infrastructure instead.

<span id="reason-about-states"></span>

## Track each stage of execution

A robust loop tracks at least these five stages:

1. Receive the model response.
2. Validate the requested action.
3. Execute or reject the action.
4. Record the result.
5. Request the next model step.

The following diagram shows the normal client-tool cycle. Other stop conditions need their own handling.

```mermaid
flowchart TD
    accTitle: A client-tool execution loop
    accDescr: The runtime requests a model response, checks its stop reason, validates and executes or rejects tool requests, records matching results, and continues. A normal completed turn exits the loop, while other conditions require separate handling.
    A[Request a model response] --> B[Inspect the stop reason]
    B -->|tool_use| C[Validate calls and check authorization]
    C --> D[Execute or reject each action]
    D --> E[Record results with matching call IDs]
    E --> A
    B -->|end_turn| F[Verify completion evidence and stop]
    B -->|Other condition| G[Handle that condition explicitly]
```

Also define terminal states for completion, refusal, an exhausted budget, cancellation, and unrecoverable failure. A truncated response is not a completed answer.

The runtime must check tool names, arguments, and permissions. It must also track what each operation actually did. The sentence “the refund is complete” cannot replace a successful refund receipt. If the refund succeeds but the final explanation fails, keep the receipt. Do not issue another refund just to produce a better final answer.

<span id="worked-example"></span>

## Example: Issue a credit without issuing it twice

<section class="worked-example" aria-labelledby="example-2-title">

<p class="example-label">Worked example</p>

<h3 id="example-2-title">Use the operation record as evidence</h3>

**Situation:** Claude requests `get_order` with `order_id` set to `N104`. After reviewing the result, it requests `issue_credit`.

**Normal path:**

1. The application checks access to the order and retrieves it.
2. It records the order result with the matching call identifier.
3. Before issuing credit, the runtime checks eligibility and authorization.
4. It executes the credit operation once, using a stable idempotency key, and stores the receipt.
5. The final answer can now state that the credit was issued.

**What if the credit service times out?** The request may have succeeded even though no response arrived. Query the operation's status or reconcile it using the idempotency key before retrying.

**Outcome:** A receipt supports a success claim. A timeout leaves the outcome uncertain until the runtime checks it.

<p class="example-takeaway"><strong>Takeaway:</strong> Check an uncertain write before retrying. A timeout does not prove that nothing happened.</p>

</section>

<span id="stop-conditions-are-not-interchangeable"></span>

## Distinguish the stop conditions

For the exam blueprint's core loop:

- Continue tool processing when `stop_reason` is `tool_use`.
- End a normal completed model turn when `stop_reason` is `end_turn`.
- Handle other stop conditions according to their meaning.

Do not search the assistant's text for words such as “done.” A response can contain text and still require tool processing.

An iteration ceiling limits how long the loop may run. It does not define success. If the ceiling is reached before the work finishes, report an incomplete or escalated state. [Exam guide, objective 1.1](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf#page=5)

<span id="pseudocode-to-remember"></span>

## Loop outline to remember

1. Start with an authorized goal and a bounded budget.
2. Request a model response and preserve its content.
3. If tools are requested, validate each call and enforce authorization.
4. Execute each permitted call or return an informative error.
5. Append results matched to their calls, then continue the loop.
6. If the response is final, verify the evidence for any completion claim and stop.
7. For any other stop condition, handle the specific condition rather than guessing from prose.

This is a conceptual outline, not a drop-in SDK implementation. Production code also needs to handle streaming, cancellation, API errors, model-specific content blocks, and persistence.

## Chapter summary

- A tool request is not evidence that the tool ran.
- Preserve call identifiers and the required message structure.
- Bound the loop, and distinguish a known failure from an uncertain outcome.

## Recall questions

1. Which component executes a client tool?
2. Why must a tool result be correlated with its call identifier?
3. What should happen before retrying a timed-out consequential write?
