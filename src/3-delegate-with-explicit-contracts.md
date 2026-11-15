# 3 Delegate with explicit contracts

## The decision

Delegate when work benefits from a separate context, specialized instructions, or independent investigation. **The coordinator still owns the final answer.**

[Claude Code subagents](https://code.claude.com/docs/en/sub-agents) have their own context. They can also have their own prompts, tools, and permissions. A worker's description helps determine when it is selected.

Separate contexts keep large searches and logs out of the main conversation. They also create a handoff requirement: do not assume a worker automatically knows every relevant fact from the parent.

<span id="build-a-useful-assignment"></span>

## Give each worker a clear assignment

A useful handoff specifies:

- **Question:** What should the worker find out?
- **Evidence:** Which sources or records should it inspect?
- **Constraints:** What may it change, and what must it leave alone?
- **Output:** What should its report contain?
- **Completion condition:** What counts as finished?

“Investigate the failure” leaves too much open. A clearer assignment is:

“Compare failed order exports from the last deployment with the preceding release. Return the affected versions, reproducible steps, evidence paths, and unresolved assumptions. Do not modify records.”

Define the research goal and quality criteria without prescribing every investigative step. This lets the worker adapt while staying within scope.

Divide work so that workers can make progress independently. One worker can inspect logs while another reviews a code change. Asking both to edit the same function creates avoidable conflicts. Assign one owner to integrate changes and run the combined checks.

<span id="worked-example"></span>

## Example: Three reports that cannot yet be combined

<section class="worked-example" aria-labelledby="example-3-title">

<p class="example-label">Worked example</p>

<h3 id="example-3-title">Make the time range part of the handoff</h3>

**Situation:** Northstar is investigating a spike in complaints. The coordinator assigns three workers:

1. A shipment worker investigates carrier delays.
2. A support worker groups the complaints by category.
3. A policy worker checks whether a recent eligibility change affected support responses.

Each worker returns source identifiers and the time range it examined. The coordinator notices a mismatch: the shipment report covers the previous month, while the other two cover the current week.

**Response:** The coordinator requests evidence for comparable time ranges before combining the findings.

**Outcome:** The mismatch is caught before it becomes a misleading conclusion. The problem was an incomplete assignment, not a lack of detail in the reports.

<p class="example-takeaway"><strong>Takeaway:</strong> Specify shared assumptions, such as the time range, so that independent findings can be compared.</p>

</section>

<span id="blueprint-terminology-and-current-implementations"></span>

## Keep exam terminology separate from runtime configuration

The July 2026 exam guide uses the following terms:

- `Task` is the spawning mechanism, and the coordinator's `allowedTools` must include `Task`.
- `AgentDefinition` specifies a worker's `description`, `prompt`, and tool restrictions.

Learn those names so you can interpret the guide's examples. Current Claude Code documentation uses `Agent` for subagent invocation. It also distinguishes whether a tool is available from whether its use is automatically approved.

Do not copy an older configuration into a newer SDK without checking it. Do not assume `allowedTools` alone provides a security boundary. Check the [current SDK types and permission documentation](https://code.claude.com/docs/en/permissions) for the runtime you are using. [Exam guide, objective 1.3](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf#page=6); [subagent documentation](https://code.claude.com/docs/en/sub-agents); [permission documentation](https://code.claude.com/docs/en/permissions)

In the blueprint's coordinator pattern:

- Route communication and recovery through the coordinator.
- Pass relevant earlier results and source metadata explicitly. An isolated worker may not know the earlier conversation.
- Start independent workers together rather than waiting for each one to finish.
- After reviewing the combined findings, delegate a specific gap instead of rerunning all the work.
- Check that every essential part of a broad question has an owner.

<span id="sessions-and-recovery"></span>

## Resume, fork, or start fresh

Choose a session strategy based on how useful the earlier context remains:

- **Resume** when the previous evidence is still relevant. The guide uses `--resume` with a named session.
- **Fork** when comparing independent approaches from a shared starting point. The guide calls this `fork_session`. Each branch can develop without mixing its assumptions with the other.
- **Start fresh with a structured summary** when many old tool results are stale.

If files have changed, identify the changed paths and require the worker to reread them. [Exam guide, objective 1.7](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf#page=8)

For example, a weekend change to Northstar's order model may invalidate field names from Friday's analysis. Give Monday's resumed agent the new commit and changed paths rather than assuming its old context is still correct.

For crash recovery, save a compact manifest containing worker IDs, task states, evidence paths, and identifiers for completed operations. The coordinator can reload it, check the current state, and resume only unfinished work.

<span id="preserve-uncertainty"></span>

## Preserve uncertainty and dependencies

Ask workers to distinguish four outcomes:

- **Found:** The source supports the finding.
- **Not found:** The worker checked but did not find the evidence.
- **Not checked:** The worker did not inspect that source or question.
- **Failed to retrieve:** The source could not be accessed.

If the policy source was unavailable, “No policy exceptions” is not a supported conclusion. Preserve the missing-evidence warning in the final answer.

Parallel work helps only when the tasks are independent. If task B needs the identity resolved by task A, run A first. Parallelize independent reads. Run dependent decisions and conflicting writes in the required order.

## Chapter summary

- Delegate a bounded question with evidence and a completion condition.
- Separate worker contexts reduce noise but require explicit handoffs.
- The coordinator owns consistency checks, integration, and the user-facing result.

## Recall questions

1. What belongs in a worker handoff besides the task name?
2. Why can parallel agents make a result worse?
3. How should a parent handle a worker's missing evidence?
