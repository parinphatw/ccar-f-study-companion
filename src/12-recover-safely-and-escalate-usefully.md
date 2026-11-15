# 12 Recover safely and escalate usefully

## The decision

Make failures visible. Recover when it is safe to do so. When human help is needed, provide enough information to continue without repeating the investigation.

## Classify before retrying

Different failures need different responses:

- **Temporary connection failure:** A bounded retry with backoff may help.
- **Invalid arguments:** Correct the inputs before trying again.
- **Missing access:** Get a permission decision or use a permitted alternative.
- **Uncertain write:** Check what actually happened before deciding whether to retry.
- **Business-rule rejection:** Find a different authorized outcome. Do not keep retrying to bypass the rule.

The diagram shows two questions to answer before retrying. In particular, a missing response to a write does not tell you whether the write succeeded.

```mermaid
graph TD
    accTitle: Decide whether a failed call is safe to retry
    accDescr: First check whether a write has an uncertain outcome. If so, reconcile the existing state. Otherwise, retry a temporary failure within limits, or correct the problem and seek a permitted next step.
    A[Tool call fails] --> B{Write outcome uncertain?}
    B -->|Yes| C[Check existing state first]
    B -->|No| D{Temporary failure?}
    D -->|Yes| E[Retry within limits]
    D -->|No| F[Correct the problem or seek a permitted next step]
```

Set limits for attempts, elapsed time, and total work. Searching forever is not more reliable than stopping with a precise explanation. Repeated identical failures usually mean the recovery policy needs a stopping condition.

<span id="worked-example"></span>

## Example: Return a useful partial answer

<section class="worked-example" aria-labelledby="example-12-title">

<p class="example-label">Worked example</p>

<h3 id="example-12-title">Separate shipment facts from an unavailable policy check</h3>

**Situation:** Northstar's order lookup succeeds, but the policy service is unavailable.

**What the assistant can report:** The shipment status shown in the order record.

**What remains unknown:** Whether the customer qualifies for a credit under the policy.

**Correct response:** Explain the observed shipment status and say that credit eligibility could not be verified. Do not treat the missing policy response as approval.

**Coordinator check:** Suppose a worker reports “all checks passed,” although one service returned an authentication error. The coordinator should reject that success label and retain the failure. Components must pass failures onward accurately, rather than leaving them only in logs.

<p class="example-takeaway"><strong>Takeaway:</strong> A partial answer is useful when it clearly separates confirmed facts from checks that could not be completed.</p>

</section>

## Resolve multiple concerns coherently

A customer may report both a delayed shipment and a duplicate charge. Treat these as separate concerns that share verified customer and order facts.

- Run independent read operations in parallel where appropriate.
- Wait for required dependencies and authorization before consequential actions.
- Track each concern separately. Resolving the shipment question must not silently close the billing issue.
- Combine the results into one coherent response that addresses both concerns.

[Exam guide, objective 1.4](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf#page=7)

<span id="escalation-packet"></span>

## Prepare a useful handoff

An escalation packet should contain:

- The user's objective.
- The verified identity or record involved.
- Checks already completed and their evidence references.
- The exact unresolved issue.
- The state of any proposed or attempted action.
- The smallest decision needed to continue.

<section class="worked-example" aria-labelledby="example-12-handoff-title">

<p class="example-label">Worked example</p>

<h3 id="example-12-handoff-title">Make the next person's job clear</h3>

**Situation:** The shipment check is complete, but the assistant cannot retrieve the credit policy.

**Handoff:**

> Order N104 is delayed. Shipment status was verified at 14:10 UTC. The credit policy could not be retrieved. No credit has been submitted. Please confirm eligibility under policy version X or restore policy-service access.

**Why this helps:** The recipient knows what is verified, what failed, whether a credit was issued, and what decision or repair is needed.

<p class="example-takeaway"><strong>Takeaway:</strong> Escalate with evidence and a specific next step, not just a general request for help.</p>

</section>

Escalation uses people's time and attention. Define triggers around ambiguity, authority, risk, and repeated failure. Keep routine cases efficient while making exceptional cases visible.

## Honor the actual escalation trigger

An explicit request to speak to a human should be honored without forcing another investigation first.

Frustration alone is different. Acknowledge it and offer a useful resolution if the user has not requested a human. A complex-sounding request does not automatically need escalation, but a silent or contradictory policy does.

If several customer records match, ask for an identifier that distinguishes them. Do not choose the person who seems most plausible. [Exam guide, objective 5.2](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf#page=20)

## Preserve failures in research too

If a research source fails, mark the resulting gap in coverage. Do not report a failed search as though it successfully found no results.

Let workers attempt appropriate local recovery. If the source remains unavailable, have them return:

- The query they attempted.
- The type of failure.
- Any partial evidence they obtained.
- Permitted alternatives.

The coordinator can then continue unaffected work without hiding the failure or abandoning the entire task.

## Security and reliability reinforce each other

Several controls help with both:

- **Least-privilege credentials** limit the consequences of a mistaken tool call.
- **Idempotency** reduces duplicate side effects.
- **Logs with operation identifiers** help determine what actually happened.
- **Source references** make review possible.
- **Tests for adverse conditions** reveal failures before users encounter them.

These controls remain useful as models improve. The surrounding system can still fail.

## Chapter summary

- Classify failures before deciding whether to retry.
- Preserve partial success without hiding missing checks.
- Escalate with evidence and a specific decision, not a vague request for help.

## Recall questions

1. How does an uncertain write differ from a rejected write?
2. What makes a partial answer honest and useful?
3. What information should accompany escalation?
