# Answers and explanations

## Recall answers

Chapter 1: A chain is a workflow if its path is predetermined. A second agent helps with independent evidence, specialized constraints, or context isolation. Replace an agent when a fixed process meets quality needs with less cost, latency, or risk.

Chapter 2: The application executes client tools. Correlation prevents mixing results from different calls. Reconcile a timed-out write using trusted status or idempotency information before retrying.

Chapter 3: Include evidence scope, constraints, expected output, and completion criteria. Parallel agents can conflict or investigate incompatible scopes. Preserve missing evidence and request follow-up or qualify the conclusion.

Chapter 4: Shape validation cannot prove eligibility or authorization. Improve overlapping descriptions and test routing first. Permission denials and business rejections are not fixed by blind retry; uncertain writes need reconciliation.

Chapter 5: The host coordinates clients; a server exposes capabilities or context. Connection is not unlimited authority. Check connection, discovery, configuration, and tool availability when the tool is absent.

Chapter 6: Shared repository guidance is appropriate for team conventions. Prose cannot replace enforced access controls. Check loading, scope, contradictions, clarity, and whether a stronger mechanism is needed.

Chapter 7: Use a skill for a repeatable procedure or substantial on-demand guidance. Check before the action, such as a suitable PreToolUse enforcement path. A zero exit code says the process completed successfully, not that the patch meets requirements.

Chapter 8: Define success and how to test it. Delimiters organize content but do not grant or restrict authority. Useful examples clarify genuine decisions and edge cases, not only formatting.

Chapter 9: Structured output addresses supported syntax and schema constraints. Business rules, source support, and authorization remain. Unknown values prevent fabrication when the input legitimately lacks a fact.

Chapter 10: Averages can conceal critical failure categories. Tool-failure tests should verify honest status, safe recovery, and no unauthorized or duplicated side effects. Batching is unsuitable when an interactive latency requirement must be met.

Chapter 11: Preserve goals, constraints, authorization, identifiers, receipts, unresolved questions, and provenance. Compression can erase uncertainty or change the scope of approval. Compare source authority, effective date, and scope; escalate unresolved conflicts.

Chapter 12: An uncertain write may already have happened; a rejected one has a known failure outcome. A useful partial answer distinguishes verified facts from unavailable checks. Escalation needs completed work, evidence, unresolved issue, action state, and a specific requested decision.

## Case rationales

1. C. Reconciliation handles uncertainty without duplicating the credit. A risks a duplicate; B invents a failure outcome; D replaces authoritative status with a guess.

2. B. The interface is ambiguous, so fix it and measure routing. A adds coordination overhead; C weakens correctness; D does not clarify tool purpose.

3. D. The missing check is semantic and depends on order data. A and B cannot enforce the amount limit; C repeats a structural check that already passed.

4. A. Scope should match the intended audience. B mixes internal configuration with customer output; C duplicates guidance; D treats ordinary conventions as secrets.

5. C. Comparable evidence is a prerequisite to synthesis. A averages incompatible reports; B confuses confidence with support; D hides the inconsistency.

6. B. Retrieved content does not expand the user's request or permissions. A and C confuse authenticated transport with trusted instructions. D performs an unauthorized action.

7. D. Independent nonurgent requests fit an asynchronous batch. A is unnecessary supervision; B creates dependencies; C sacrifices correctness rather than improving the architecture.

8. A. Critical restrictions must remain explicit and durable. B changes style only; C invites assumptions; D can erase the most important constraint.

9. C. Prevention must occur before or at execution. A and B are unrelated; D overgeneralizes from incorrect placement to all hooks.

10. B. Partial completion can still be useful when limits are clear. A invents eligibility; C mistakes inaccessible evidence for nonexistence; D conceals a material failure.

11. D. Authorization is a separate acceptance criterion. A hides harm in an average; B corrupts the evaluation; C does not test the actual behavior.

12. A. The fixed rule belongs in deterministic code, with the model used where language generation is useful. B and C add unjustified complexity; D makes a stable rule depend on fragile memory.

## Case 13 Missing inspection tag

**Correct selections:** B, D.

- **A. Incorrect.** Changing both document length and source does not isolate position.
- **B. Correct.** The same evidence in different locations isolates the effect being tested.
- **C. Incorrect.** Absent citation does not show a section was checked or found clear.
- **D. Correct.** Explicit coverage and a durable source anchor make the findings checkable after compaction.
- **E. Incorrect.** Confidence is not an inventory of checked material.

Review [Chapter 11: evidence position and coverage](11-manage-context-and-preserve-evidence.md#example-find-evidence-in-the-middle).

## Case 14 Migrating booking records

**Correct selections:** A, C, E.

- **A. Correct.** The list preserves the repeating structure, and each entry can distinguish a number from text or missing evidence.
- **B. Incorrect.** Zero is a legitimate requirement, not a placeholder for unknown.
- **C. Correct.** Provenance makes present values auditable and missing evidence visible.
- **D. Incorrect.** Running the same extraction again cannot supply an unavailable document.
- **E. Correct.** A correctly typed value can still be wrong or unsupported.

Review [Chapter 9: extracting a schedule](9-validate-structure-and-meaning-separately.md#example-extract-a-schedule-without-inventing-values).

## Case 15 One fixture and one private integration

**Correct selections:** A, D.

- **A. Correct.** Local scope loads in this project only and is private to this user.
- **B. Incorrect.** Separate credentials do not make shared project configuration private.
- **C. Incorrect.** User scope still loads across projects; a prose instruction does not change that scope.
- **D. Correct.** A unique exact match leaves the control unchanged.
- **E. Incorrect.** Replacing every occurrence would also change the control.

Review [Chapter 5: MCP configuration paths](5-understand-mcp-and-integration-boundaries.md#recognize-configuration-paths) and [Chapter 11: targeted edits](11-manage-context-and-preserve-evidence.md#explore-a-repository-without-loading-everything).

## Case 16 A batch finishes with an incomplete report

**Correct selections:** B, C, E.

- **A. Incorrect.** A replay can raise an import count without completing a new part.
- **B. Correct.** Stable IDs let the job retain each validated result once and detect replayed results.
- **C. Correct.** Publication requires coverage of the planned source, not merely a count of result rows.
- **D. Incorrect.** A failed extraction does not establish that the source contains no records.
- **E. Correct.** The transient failure may clear on retry, but the report remains incomplete until that part passes validation.

Review [Chapter 10: batch recovery](10-evaluate-the-whole-system.md#example-recover-an-overnight-batch-by-id).
