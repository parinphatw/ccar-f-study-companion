# 11 Manage context and preserve evidence

## The decision

Keep the information needed for the next decision available, accurate, and linked to its source. Adding more tokens does not automatically improve context.

The [context window](https://platform.claude.com/docs/en/build-with-claude/context-windows) is the model's budget for working input and generated output. It is not a permanent database. Long histories can make relevant details harder to recall.

[Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction) replaces older conversation material with a summary. Retrieval and external state provide other ways to bring relevant information into the next decision. APIs and Claude Code offer different context-management mechanisms, so check the mechanism available in the product you use.

## Preserve the right things

For a long support investigation, keep:

- The user's goal and explicit constraints.
- Verified customer and order identifiers.
- Confirmed actions and their receipts.
- Unresolved questions.
- References to the evidence.

A short evidence summary with retrievable originals can be more useful than repeated search results or raw debug logs.

Preserve uncertainty in the wording. “The carrier may have lost the parcel” must not become “the carrier lost the parcel.” Keep the source of the claim too.

Preserve restrictions such as “do not issue a credit yet.” Losing a restriction can cause more harm than losing background detail.

## Example: Find evidence in the middle

**Try it:** A long incident packet contains one decisive line: `Order NS-7842: approved credit USD 17.40; not issued` (`incident-12`, §4, row 8). Make three copies with this same section near the beginning, the middle, or the end. Move the whole section, including its source label, past unrelated sections. Keep the other text, input length, model settings, and question fixed: “Which order has an approved but unissued credit? Give the exact amount and source.” Which copy is more likely to be missed?

**What to look for:** [Lost-in-the-middle research](https://aclanthology.org/2024.tacl-1.9/) found that models can use the same evidence less reliably in the middle of a long input than near either end. Compare exact ID, amount, state, and source across the three placements. Repeat with other records before drawing a conclusion about your system. If all three runs miss the credit, inspect retrieval, truncation, and task wording too. Position is a hypothesis, not a diagnosis. [Exam guide, objective 5.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=20)

**Make coverage visible:** Give each section a focused pass with the same question, then synthesize only after checking the section list. Use separate states for each section:

- Intake — checked; no matching record.
- Authorization — checked; matching record at §4, row 8.
- Payment receipts — unavailable; not checked.

The receipt gap limits what you can say about current execution status.

Keep a compact evidence ledger in a project scratchpad or application store outside the chat. After compaction, reload it rather than reconstructing exact facts from the summary:

| Verified ID | Amount | Source anchor | State / next check |
|---|---|---|---|
| `NS-7842` | USD 17.40 | `incident-12` §4, row 8 | Approved; source says not issued at the time of the incident. Current receipt unavailable; reconcile before taking action. |

The chat summary can say “one credit needs reconciliation.” The scratchpad preserves which credit, the exact amount, and how to verify it. Keep it current and protect it like the source records. This is the same scratchpad pattern you can use to retain file paths and verified identifiers during large codebase exploration. [Exam guide, objective 5.4](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=22).

<span id="worked-example"></span>

## Example: A summary changes the scope of approval

<section class="worked-example" aria-labelledby="example-11-title">

<p class="example-label">Worked example</p>

<h3 id="example-11-title">Keep approval to quote separate from approval to ship</h3>

**Situation:** After several rounds of research, Northstar's assistant compacts its history. The summary says “customer approved resolution.”

**What actually happened:** The customer approved only a replacement quote. They did not approve shipment. A later agent reads the summary and dispatches a replacement.

**Why it failed:** The summary compressed two different commitments into one ambiguous phrase.

**Better record:** Keep proposed, approved, submitted, and confirmed actions separate. Record exactly what each approval covers. Link the state to the source message and, where applicable, the receipt. Store critical state in a structured application record rather than reconstructing it only from conversation memory.

<p class="example-takeaway"><strong>Takeaway:</strong> Shorten the history without widening permission or turning a proposed action into a completed one.</p>

</section>

Use a working summary to keep the task understandable. Keep durable action records and source references available alongside it, so the next decision does not depend on a lossy summary alone.

```mermaid
graph TD
    accTitle: Preserve evidence alongside a working summary
    accDescr: Conversation and source records feed both a concise working summary and durable action and evidence records. The next decision uses both, rather than relying on the summary alone.
    A[Conversation and source records] --> B[Concise working summary]
    A --> C[Durable action and evidence records]
    B --> D[Next decision]
    C --> D
```

## Explore a repository without loading everything

Choose a tool that matches the operation:

- `Glob` finds paths by filename pattern.
- `Grep` searches file contents.
- `Read` lets you inspect relevant files and complete definitions.
- `Edit` makes a targeted change when its anchor is unambiguous.
- `Bash` runs commands such as tests.

Do not default to a shell command when a narrow file tool expresses the operation more clearly.

Read the current file before deciding how to replace text. For example, if `timeout_ms: 500` appears in two fixtures:

- **Change one:** Include surrounding lines in `old_string` so it matches only the intended fixture.
- **Change every occurrence:** Set `replace_all: true` only after checking every match and confirming they all need the same change. Review the resulting diff.
- **Use a reviewed fallback:** If a narrow exact replacement is impractical, read the full current file, prepare the smallest whole-file change, check that the file has not changed since the read, then use `Write` only with the same authorization. Inspect the diff and run the relevant checks. A rejected edit does not grant permission to write another way.

[Claude Code Edit behavior](https://code.claude.com/docs/en/tools-reference#edit-tool-behavior); [Exam guide, objective 2.5](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=12)

To trace behavior through a repository:

1. Find an entry point.
2. Inspect its imports and exports.
3. Follow the actual callers.
4. If wrappers re-export the function under other names, search those names too.
5. Save a short map of important modules, relationships, open questions, and evidence paths.

An `Explore` worker can handle verbose discovery and pass compact findings into the next phase. `/compact` can shorten an oversized session. Keep durable facts and a recovery manifest outside the summary so work can resume without relying on everything having survived compaction. [Exam guide, objective 5.4](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=22)

For a long research input, put a concise statement of the key findings and constraints near the beginning. Put detailed evidence in labeled sections. Remove irrelevant tool fields, but preserve exact amounts, dates, identifiers, and user expectations. A promised date should not become “soon.”

## Ground answers in sources

Citations let readers trace claims to evidence. The Claude API supports [document citation features](https://platform.claude.com/docs/en/build-with-claude/citations) for supported document content.

Check that each citation supports the actual claim. A link to a related document is not enough. A citation also does not make an outdated policy current.

When sources disagree, compare:

- **Effective date:** When does each source apply?
- **Authority:** Who issued or approved it?
- **Scope:** Which situations does it cover?
- **Entity:** Does it apply to this account, order, or other subject?

An old general policy may conflict with a current exception approved for one account. Explain which source applies and why. If authority remains unclear, escalate rather than blending the sources into a confident answer.

For each research claim, retain a structured evidence record containing:

- The claim.
- The source URL or document name.
- A supporting excerpt or source location.
- The publication date.
- The data collection date.
- Relevant methodology.

Publication date and collection date answer different questions. A report published this year may describe last year's population.

Keep conflicting values and their sources until the coordinator can justify a resolution. If the conflict remains unresolved, show both values and label the disagreement.

Choose a presentation suited to the information. A table can compare financial figures across periods. Prose can explain a news development. A structured list can present technical findings. A shared evidence schema does not require every final answer to look the same. [Exam guide, objective 5.6](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=23)

## Chapter summary

- Context selection affects correctness as well as token use.
- Preserve restrictions, action state, uncertainty, and sources.
- A citation enables verification. It does not automatically establish freshness or truth.

## Recall questions

1. What should survive compaction in an action-taking assistant?
2. Why is a concise summary sometimes dangerous?
3. How should conflicting sources be reconciled?
