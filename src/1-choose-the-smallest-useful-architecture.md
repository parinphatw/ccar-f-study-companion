# 1 Choose the smallest useful architecture

## The decision

Start by asking: **Who should choose the next step?**

- Use a **single model call** when the request already contains all the evidence needed for an answer.
- Use a **workflow** when the steps are known in advance. Application code controls their order.
- Use an **agent** when the next step depends on what the model discovers. The model chooses tools and adjusts its approach.

Anthropic distinguishes [workflows with predefined paths from agents that dynamically direct their work](https://www.anthropic.com/research/building-effective-agents). Its advice is to start simply and add complexity when it produces a measured benefit. No one pattern is best for every task.

## Understand the alternatives

These three Northstar tasks need different designs:

1. **Categorize a support ticket.** The ticket is supplied, and the possible queues are known. One model call with a constrained output may be enough.
2. **Process a refund request.** Check order eligibility, calculate the refund, and request approval. The steps follow a known workflow, and code performs the calculation.
3. **Investigate missing shipments.** Search orders, compare warehouse events, and decide which explanation to test next. An agent may be useful because the investigation can change direction as evidence arrives.

The diagram gives a starting point for choosing among these designs. Check the choice against the task's risk, cost, and latency requirements.

```mermaid
flowchart TD
    accTitle: Choose a starting architecture
    accDescr: If one call can answer using the supplied evidence, start there. Otherwise use a workflow for known steps and an agent when evidence determines the next step.
    A[Can one call answer from the supplied evidence?] -->|Yes| B[Start with one model call]
    A -->|No| C[Are the steps known in advance?]
    C -->|Yes| D[Use a workflow controlled by code]
    C -->|No| E[Consider an agent that chooses next steps]
```

**The key distinction is who controls the route, not how many prompts you use.** A workflow with ten model calls can still follow a fixed route. An agent might finish in two calls, but choose its second action based on the first result. Giving a model tools does not, by itself, make the system an autonomous agent.

Before adding complexity, ask:

- Is the path known before execution starts?
- Can we check intermediate results easily?
- What happens if the model chooses the wrong action?
- How much extra latency and cost is this task worth?

These questions help you choose a production design rather than simply reproduce an impressive demonstration.

<span id="worked-example"></span>

## Example: One delayed order or a wider investigation?

<section class="worked-example" aria-labelledby="example-1-title">

<p class="example-label">Worked example</p>

<h3 id="example-1-title">Match the design to the evidence needed</h3>

**Situation:** A Northstar customer asks why one order is late. The order API already provides its status, promised date, and latest carrier event.

**Approach:** A workflow fetches the order, applies policy in code, and asks Claude to explain the result. There is one authoritative record to interpret. A discussion among several agents would add little.

**Now change the question:** Why have delay complaints increased across three warehouses?

This requires several kinds of evidence. Separate workers can examine incident reports, shipment metrics, and support tickets. A coordinator can then compare their findings.

**Outcome:** The first task stays a simple workflow. The second can benefit from multiple agents because each investigates different evidence.

<p class="example-takeaway"><strong>Takeaway:</strong> Add agents when they can do useful independent work, rather than asking several agents to judge the same incomplete information.</p>

</section>

## Practical exercise

Draw the steps for an invoice assistant. Label each step as one of the following:

- Deterministic calculation
- Model interpretation
- External read
- Consequential write

Use tested code for arithmetic unless the step genuinely requires interpretation. Add an explicit authorization check before executing any payment instruction.

## Chapter summary

- Choose the architecture based on how predictable the work is.
- More agents and prompts add coordination costs as well as capabilities.
- Put dependable business rules, calculations, and authorization checks in code rather than leaving them to model judgment.

## Recall questions

1. Why is a five-step prompt chain not necessarily an agent?
2. When does a second agent add useful capability?
3. What evidence would justify replacing an agent with a workflow?
