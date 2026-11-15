# 10 Evaluate the whole system

## The decision

Measure whether the application completes the user's task correctly. A convincing final paragraph is only one part of that result.

[Official evaluation guidance](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) emphasizes measurable success criteria and representative tests. Use deterministic checks for exact properties. Use clear rubrics for judgments that need interpretation. Held-out cases and edge cases help show whether a change works beyond the examples used during development.

## Build a compact evaluation set

For Northstar, include cases covering:

- Straightforward order lookups and missing orders.
- Multiple matching customers.
- Stale delivery estimates and conflicting policy documents.
- Inaccessible records and tool outages.
- Malicious instructions inside retrieved tickets.

For each case, specify the expected behavior, allowed actions, required evidence, and unacceptable outcomes.

Measure dimensions separately. A reply can be accurate but unauthorized. A safe answer can still be unnecessarily unhelpful. A cheap run can omit essential evidence.

Track task completion, unsupported claims, unauthorized actions, latency, cost, and escalation quality. Keep those results visible before deciding whether a combined score is useful.

<span id="worked-example"></span>

## Example: A better average hides an unsafe change

<section class="worked-example" aria-labelledby="example-10-title">

<p class="example-label">Worked example</p>

<h3 id="example-10-title">Treat unauthorized credits as a release blocker</h3>

**Situation:** A new Northstar prompt improves average answer quality. However, it issues credits in two test cases without the required approval.

**What the average misses:** Better wording in other cases can raise the overall score while hiding a serious authorization failure.

**Decision:** Block the release until the authorization failures are fixed. Do not treat them as small deductions that better tone can offset.

<p class="example-takeaway"><strong>Takeaway:</strong> Keep safety-critical failures visible and give them their own release criteria.</p>

</section>

A grader model can help review more cases, but its judgments also need checking. Give it a rubric, compare its decisions with human review, and inspect disagreements. Two models can agree because both saw the same misleading evidence. Their agreement alone does not establish ground truth.

<span id="multi-instance-and-multi-pass-review"></span>

<span id="independent-and-multi-pass-review"></span>

## Independent review and separate review passes

Give a fresh reviewer the change, requirements, and tests. Avoid supplying the generator's persuasive explanation as the starting point. This reduces shared assumptions, although it cannot guarantee correctness.

For a broad change, use two kinds of review:

1. **Local review:** Inspect each file for problems within that file.
2. **Cross-file review:** Check interfaces and data flow between files. A caller and the function it calls may disagree even when each looks reasonable in isolation.

Do not dismiss an issue simply because most repeated reviews missed it. A majority rule can suppress a real problem found by one reviewer. Check the evidence behind the finding. [Exam guide, objective 4.6](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf#page=19)

## Calibrate human review

A model's self-reported confidence is a signal to test. Do not automatically interpret it as a reliable probability.

Compare confidence for individual fields with labeled examples. Set review thresholds using the errors you observe. Break results down by document family and field. A strong overall extraction score can hide poor performance on handwritten totals or unusual invoice layouts.

Send ambiguous, conflicting, and low-confidence results to human review. Also audit some supposedly high-confidence results:

- Take random samples within relevant groups, including uncommon document types. This is stratified sampling.
- Look for patterns where the model is confidently wrong.
- Watch for changes in the kinds of documents arriving.

Review capacity is limited. Prioritize risk and observed error rates rather than reviewing only the easiest cases. [Exam guide, objective 5.5](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf#page=22)

## Optimize the measured bottleneck

Measure where time and money go before changing the system:

- **Retrieval takes most of the time:** Shorten retrieval or run independent retrieval operations in parallel.
- **Generation takes most of the time:** Reduce unnecessary output length or evaluate a suitable model.
- **Repeated stable context drives cost:** Investigate [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).

Prompt caching reuses computation for a prompt prefix. It does not cache verified final answers or make stale information current.

<span id="batching-and-deadlines"></span>

## Choose batching for work that can wait

[Asynchronous batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) can suit large sets of independent, nonurgent requests. It is a poor fit for a customer waiting for an immediate support answer, even if it costs less.

The July 2026 guide describes Message Batches as offering 50 percent cost savings with processing taking up to 24 hours. That is not an interactive response-time promise.

When using batches:

- Match results to requests using `custom_id`, not the order in which results are returned.
- Inspect each outcome. Correct the cause of failures and resubmit only the failed requests.
- Test the prompt on representative samples before sending the full workload.
- Do not expect a single batch request to perform an interactive client-tool loop. It does not execute a client tool and accept the tool's result back in the middle of that request.

[Exam guide, objective 4.5](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf#page=18)

## Example: Count waiting time before submission

<section class="worked-example" aria-labelledby="example-10-batch-title">

<p class="example-label">Worked example</p>

<h3 id="example-10-batch-title">Check whether a batch schedule can meet a 30-hour target</h3>

**Situation:** A document-processing workflow submits a batch every five hours. Its service target is 30 hours from document arrival.

1. A document arrives just after a submission boundary. It can wait almost **5 hours** for the next batch.
2. Processing can then take up to **24 hours** under the guide's stated window.
3. The total is almost **29 hours**, before downstream overhead or recovery from failures.

**Decision:** Check that the schedule leaves enough margin for that remaining work. A good average completion time is not a guaranteed deadline.

<p class="example-takeaway"><strong>Takeaway:</strong> Measure the full time from arrival to finished result, including the wait before batch submission.</p>

</section>

## Chapter summary

- Evaluate actions, evidence, failures, and final output together.
- Keep safety-critical failures visible instead of hiding them in an average.
- Optimize the component measured to be expensive or slow.

## Recall questions

1. Why can an improved average score conceal a worse system?
2. What should a tool-failure test verify?
3. When is batching inappropriate even if it lowers cost?
