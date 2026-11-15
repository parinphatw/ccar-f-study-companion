# Claude Certified Architect Foundations Study Companion

<p class="study-lead">Learn the design choices behind reliable Claude applications, one clear explanation and worked example at a time.</p>

November 2026

> **Unofficial, independent study companion.** Not affiliated with, endorsed by, or certified by Anthropic. Claude and Anthropic names belong to their respective owners. This guide does not contain real exam questions or guarantee a passing result.

Use the chapter menu to browse, search to find a topic, and the theme menu to change the reading contrast. On a phone, tap the menu button to see the chapter list. Diagrams are stored with the book, so they do not need an external diagram service to load. Select a diagram to open a larger version.

## How to use this book

This book explains five practical questions:

- Who decides what the application does next?
- How does the model choose and use tools?
- Where should instructions and settings live?
- How do you check an answer before relying on it?
- How does the application preserve evidence and recover from failure?

Each chapter explains a design choice, then shows it in a **worked example**. The green example cards separate the scenario from the lesson. Each card ends with a **takeaway**: the rule to apply in a new situation.

Use this study cycle:

1. Read one chapter and its worked example.
2. Close the chapter and answer the recall questions aloud.
3. Try the case exercises before opening the answer section.
4. Record the requirement you missed, the answer that tempted you, and the evidence that should have changed your decision.
5. Revisit those mistakes instead of only rereading material you already know.

The main fictional example is **Northstar Support**, a company building an assistant to research customer orders, draft replies, and prepare actions within a user's authorization. A repository maintenance assistant provides examples for Claude Code. All scenarios and practice questions are original teaching material, not recalled exam items.

Product documentation changes. Check the [official certification guide](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf) for the blueprint that applies to your booked exam. Use current product documentation when implementing a system. **Foundations and Professional are different credentials** with different blueprints.

## The verified exam blueprint

This book follows the official guide **version 1.0, effective July 2026**, for exam code **CCAR-F**. That version describes:

- **60 items in 120 minutes.**
- **Four scenarios**, selected from six scenario areas.
- Questions with either one answer or multiple answers. Follow each question's stated selection count.
- A **scaled passing score of 720**, on a scale from 100 to 1,000. This does not mean that 72 percent correct always passes.

Check the current registration instructions for exam-day policies. [Exam guide, PDF pages 1 to 4](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf#page=1)

The guide gives these domain weights:

- **27%:** Agentic Architecture and Orchestration.
- **18%:** Tool Design and MCP Integration.
- **20%:** Claude Code Configuration and Workflows.
- **20%:** Prompt Engineering and Structured Output.
- **15%:** Context Management and Reliability.

The [coverage map](official-objective-coverage-map.md) connects all 30 task statements to chapters in this book. It shows where an objective is discussed, not a prediction of every question you may receive.

The six scenario areas are support resolution, coding with Claude Code, multi-agent research, developer productivity, CI review, and structured extraction. Practice applying a principle in more than one setting. For example, preserving evidence matters when summarizing customer records and when combining research findings.

## Study route

1. Learn execution and delegation in [Chapters 1 through 3](1-choose-the-smallest-useful-architecture.md).
2. Learn tool contracts and integrations in [Chapters 4 and 5](4-design-tools-the-model-can-select-correctly.md).
3. Learn project configuration and coding workflows in [Chapters 6 and 7](6-put-instructions-and-settings-in-the-right-place.md).
4. Learn prompting, output validation, and evaluation in [Chapters 8 through 10](8-write-prompts-as-testable-specifications.md).
5. Learn context and recovery in [Chapters 11 and 12](11-manage-context-and-preserve-evidence.md).
6. Complete the [case exercises](case-practice.md), explain why you rejected each alternative, and revisit the [review checklist](review-checklist.md).
