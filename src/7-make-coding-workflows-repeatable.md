# 7 Make coding workflows repeatable

## The decision

Separate discovery, planning, implementation, and verification. Make useful procedures reusable, but keep permission to act separate from instructions about how to do the work.

[Claude Code skills](https://code.claude.com/docs/en/skills) package reusable guidance in a `SKILL.md` file. A skill can also include supporting files. Its instructions load when the skill is used, rather than taking up project context all the time.

The current documentation combines custom slash commands with skills. Older files in `.claude/commands` remain supported. Users can invoke skills by name. Claude can also select a skill when its configuration allows this.

[Permission modes and tool rules](https://code.claude.com/docs/en/permissions) control execution. Plan mode supports analysis before implementation. Check the current documentation for the behavior of specific tools, hooks, and mode transitions. The word “planning” alone does not guarantee that every possible external side effect is blocked.

<span id="worked-example"></span>

## Example: Plan an authentication change

<section class="worked-example" aria-labelledby="example-7-title">

<p class="example-label">Worked example</p>

<h3 id="example-7-title">Turn a broad request into a bounded change</h3>

**Situation:** A repository assistant receives the request “modernize authentication.” The request does not say which behavior should change or which compatibility requirements must remain.

1. **Inspect the current system.** Read the interfaces, tests, callers, and deployment constraints.
2. **Write a plan.** Identify compatibility risks, the proposed scope, and the checks that will show whether the change works.
3. **Implement the agreed change.** Keep it within that scope.
4. **Verify the result.** Inspect the diff, run tests, and report anything that remains unverified.

**Outcome:** The assistant can explain both what changed and the evidence supporting the change.

<p class="example-takeaway"><strong>Takeaway:</strong> Use planning to resolve ambiguity before a broad change. Use verification to check the result afterward.</p>

</section>

The workflow below shows the distinct jobs of each phase. A plan defines the intended change; verification checks the change that was actually made.

```mermaid
graph TD
    accTitle: Four phases of a coding change
    accDescr: Discovery identifies existing behavior and constraints. Planning defines a bounded change and checks. Implementation makes the change. Verification examines the diff and test results.
    A[Discover behavior and constraints] --> B[Plan the change and checks]
    B --> C[Implement the bounded change]
    C --> D[Verify the diff and test results]
```

Not every edit needs a separate planning phase. A small, well-understood change can go straight to implementation. Adding one missing date check to a single function with a clear failing test is one example. Plan when doing so reduces ambiguity or architectural risk. [Exam guide, objective 3.4](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=14)

A reusable refactoring skill could tell the assistant to:

- Read the repository's guidance.
- Identify the behavior that must stay the same.
- Add a regression test.
- Make the smallest suitable change.
- Report the test results.

Those instructions do not silently authorize deployment, broad dependency upgrades, or work outside the agreed goal.

<span id="skill-configuration-details"></span>

<span id="skill-frontmatter-and-iterative-work"></span>

## Skill configuration

Know where commands and skills live:

- Project commands: `.claude/commands`.
- Personal commands: `~/.claude/commands`.
- Project skills: `.claude/skills/<name>/SKILL.md`.
- Personal skills: `~/.claude/skills`. A personal variant can use a different name.

The guide highlights several fields in `SKILL.md` frontmatter:

- `context: fork` requests isolated execution.
- `allowed-tools` configures tool approval. Do not treat it as a guarantee that all other tools are unavailable. Use actual tool restrictions and runtime policy when you need that guarantee.
- `argument-hint` tells users what arguments to supply. It does not validate required arguments.
- `disable-model-invocation: true` makes a skill manual-only. The user invokes it with `/skill-name`.
- `user-invocable: false` prevents direct user invocation. It does **not** mean the same thing as disabling automatic model invocation.

Keep those last two fields distinct: one stops Claude from selecting the skill automatically; the other stops the user from invoking it directly. [Exam guide, objective 3.2](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=13); [skill documentation](https://code.claude.com/docs/en/skills)

For example, a local Claude Code skill called `/preview-label` takes an order ID. Use `argument-hint: "[order-id]"` to show the expected input in autocomplete. In the skill body, say: “If `$ARGUMENTS` is blank, ask for an order ID and stop before invoking the preview tool.” The application must still reject a blank or malformed ID before it generates a label preview: test missing, invalid, and valid inputs, including a direct tool call that skips the skill.

Keep permission separate from input validation. Listing a tool in `allowed-tools` can pre-approve its use while the skill is active; it cannot prove the order ID is valid or block unlisted tools. To enforce a restriction across callers, use runtime policy and apply the check in the tool or application itself.

## Make each iteration informative

If the assistant misunderstands a prose requirement, show a few inputs and their expected outputs. For an unfamiliar design, ask focused questions before implementation to uncover missing requirements.

Use failing tests as concrete feedback. Include null values and boundary cases. Present related defects together when they may share a cause. Work through independent defects in separate iterations when that makes each fix easier to verify. [Exam guide, objective 3.5](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=15)

## Hooks and enforcement

[Hooks run at lifecycle events](https://code.claude.com/docs/en/hooks). The timing determines what a check can accomplish:

- Use `PreToolUse` when an operation needs checking **before** it happens.
- Use `PostToolUse` for a response **after** a completed tool action.

A check after an action cannot prevent that action. Hook capabilities and blocking behavior also depend on the event and handler type. Test the configuration you actually use.

For a protected directory, a deterministic path-policy check before a write can enforce the boundary. A natural-language reminder is a weaker control. Decide deliberately what should happen if the hook itself fails. A fail-open design allows the operation to continue; a fail-closed design blocks it. Choose based on the risk and the mechanisms the hook supports.

Result handling in the style of `PostToolUse` can also normalize data before the model uses it. It might convert epoch timestamps and ISO dates into a consistent representation, while preserving timezones and meaning. It might map numeric statuses to documented labels.

Preserve distinctions that affect the decision. “Pending” and “confirmed” must not become the same status. The exam guide teaches this interception pattern, but check what the chosen hook event can return in the current SDK. [Exam guide, objective 1.5](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=7)

## Automation and CI

Claude Code supports [non-interactive execution](https://code.claude.com/docs/en/headless) with `claude -p` and [machine-readable output options](https://code.claude.com/docs/en/cli-reference). For unattended runs, use explicit permissions and stable configuration.

Check several forms of evidence separately:

- **Exit status:** Did the process report success?
- **Structured results:** What did the assistant report?
- **Tests:** Did the expected behavior pass independent checks?
- **Artifacts:** What code or other output did the run produce?

A successful process does not prove that its code change is correct.

The guide identifies `--output-format json` and `--json-schema` for structured CI findings. Supply repository standards and existing tests so the assistant does not duplicate cases already covered. On a rerun, include earlier findings and ask for only new or unresolved issues. This avoids repeating the same comments on every commit. Publishing comments remains a separately authorized step. [Exam guide, objective 3.6](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=15)

Treat pull request content as untrusted. Instructions can appear in code or documentation. A CI review assistant should not have unnecessary deployment secrets or unrestricted write access. Run conventional tests independently of the model's assessment.

## Chapter summary

- Plan before broad changes; verify after implementation.
- Skills describe procedures. Hooks and permissions provide different controls.
- CI needs restricted access, structured results, and independent checks.

## Recall questions

1. When is a skill more suitable than expanding `CLAUDE.md`?
2. Which hook phase is relevant to preventing an unsafe tool action?
3. Why is a zero exit code insufficient evidence that a code change is correct?
